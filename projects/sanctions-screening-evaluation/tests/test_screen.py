import pytest
from sanctions_eval.screen import ScreeningConfig, WatchlistRecord, normalize_name, screen_name

WATCHLIST = [WatchlistRecord("WL-001", "Northstar Trading Ltd"), WatchlistRecord("WL-002", "Amina Rahman"), WatchlistRecord("WL-003", "Eastern Harbor Finance")]

def test_normalization():
    assert normalize_name(" NORTHSTAR-Trading, Ltd. ") == "northstar trading ltd"

def test_exact_match():
    result = screen_name("northstar trading ltd", WATCHLIST)
    assert result[0]["record_id"] == "WL-001" and result[0]["score"] == 1.0

def test_sorted_deterministically():
    result = screen_name("Amina Rahman", WATCHLIST)
    assert result[0]["record_id"] == "WL-002"
    assert result == sorted(result, key=lambda x: (-x["score"], x["record_id"]))

def test_blank_query_rejected():
    with pytest.raises(ValueError): screen_name("  ", WATCHLIST)

def test_duplicate_ids_rejected():
    with pytest.raises(ValueError, match="duplicate"):
        screen_name("Alpha", [WatchlistRecord("X", "Alpha"), WatchlistRecord("X", "Beta")])

def test_invalid_thresholds_rejected():
    with pytest.raises(ValueError): ScreeningConfig(0.8, 0.7)

def test_non_candidate_not_returned():
    assert screen_name("Completely Different Person", WATCHLIST) == []

def test_human_review_disclaimer():
    assert "human review is required" in screen_name("Northstar Trading Ltd", WATCHLIST)[0]["disclaimer"]
