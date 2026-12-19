"""Explainable screening against a synthetic watchlist."""
from dataclasses import dataclass
from difflib import SequenceMatcher
import re
from typing import Iterable

@dataclass(frozen=True)
class WatchlistRecord:
    record_id: str
    listed_name: str

@dataclass(frozen=True)
class ScreeningConfig:
    review_threshold: float = 0.60
    high_confidence_threshold: float = 0.88

    def __post_init__(self):
        if not 0 <= self.review_threshold <= 1:
            raise ValueError("review_threshold must be between 0 and 1")
        if not 0 <= self.high_confidence_threshold <= 1:
            raise ValueError("high_confidence_threshold must be between 0 and 1")
        if self.high_confidence_threshold < self.review_threshold:
            raise ValueError("high_confidence_threshold must be >= review_threshold")

def normalize_name(value: str) -> str:
    if not isinstance(value, str):
        raise ValueError("name must be a string")
    return " ".join(re.sub(r"[^a-z0-9 ]+", " ", value.casefold()).split())

def _score(a: str, b: str) -> float:
    if a == b:
        return 1.0
    seq = SequenceMatcher(None, a, b).ratio()
    at, bt = set(a.split()), set(b.split())
    union = at | bt
    token = len(at & bt) / len(union) if union else 0.0
    return round(max(seq, token), 4)

def screen_name(query_name: str, watchlist: Iterable[WatchlistRecord], config: ScreeningConfig | None = None) -> list[dict]:
    config = config or ScreeningConfig()
    query = normalize_name(query_name)
    if not query:
        raise ValueError("query_name must contain letters or numbers")
    records = list(watchlist)
    seen = set()
    results = []
    for record in records:
        if not isinstance(record, WatchlistRecord):
            raise ValueError("watchlist entries must be WatchlistRecord instances")
        if not isinstance(record.record_id, str) or not isinstance(record.listed_name, str) or not record.record_id.strip() or not normalize_name(record.listed_name):
            raise ValueError("record_id and listed_name must be non-empty strings")
        if record.record_id in seen:
            raise ValueError(f"duplicate record_id: {record.record_id}")
        seen.add(record.record_id)
        listed = normalize_name(record.listed_name)
        score = _score(query, listed)
        if score < config.review_threshold:
            continue
        results.append({"record_id": record.record_id, "listed_name": record.listed_name, "score": score, "band": "higher_similarity" if score >= config.high_confidence_threshold else "possible_similarity", "reason": "Normalized names are identical." if score == 1.0 else "Name similarity exceeded the configured review threshold.", "disclaimer": "Potential screening result only; human review is required."})
    return sorted(results, key=lambda x: (-x["score"], x["record_id"]))
