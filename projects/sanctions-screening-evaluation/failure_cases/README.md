# Failure cases to evaluate

- Common-name collisions can create false positives.
- Transliteration and non-Latin scripts are not supported.
- Aliases and alternate spellings are not modelled.
- Person and company names are treated identically.
- Short strings can produce misleading similarity.
- Token overlap is not evidence of shared identity.

A strong evaluation should test these limitations and must not treat a similarity score as identity confirmation.
