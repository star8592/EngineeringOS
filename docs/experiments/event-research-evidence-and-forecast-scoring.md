# Event research: evidence integrity and forecast scoring

## Reusable method

- Preserve event definitions, original source bytes, retrieval timestamps and SHA-256 hashes. A content hash is not proof of publication time. Separate a scheduled event, observed release and subsequently reviewed outcome.
- Freeze research protocols before outcomes. Never substitute historical controls after viewing their returns. Track independent events separately from correlated assets, repeated observations and multiple horizons.
- Distinguish seasonally adjusted monthly CPI, unadjusted annual CPI, and later revisions. A contract's alternative settlement rule (for example, an earlier reference period if the release is delayed) must not silently become a label for the intended economic event.
- Validate mutually exclusive, exhaustive outcome brackets, unique identifiers, rule versions, and finite bid/ask bounds. Keep open-ended tails explicit. Do not infer a point expectation by assigning arbitrary values to tails. Quote midpoints are not established calibrated probabilities.
- For a multiclass forecast p and observed one-hot outcome y, report Brier score sum((p_i-y_i)^2) and logarithmic loss -log(p_observed). Uniform forecast reference scores are 1-1/K and log(K) for K mutually exclusive categories. Normalize only under a documented valid protocol and preserve the original probability mass. Compare forecasts on the same events and horizons; a uniform baseline is weak, not proof of skill or profit.
- Report incomplete data, confounders, execution cost, and uncertainty. Historical selected examples and overlapping horizons cannot establish independent prospective performance.

## Validation and release

Use small regression fixtures for missing categories, changed contract semantics, crossed quotes, duplicate observations and time leakage; validate against raw archived public evidence. Use bounded polling, preserve failed receipts and provide rollback. Keep research results separate from permissions to execute financial transactions.

## References

- BLS CPI concepts: https://www.bls.gov/opub/hom/cpi/concepts.htm
- BLS seasonal adjustment: https://www.bls.gov/cpi/seasonal-adjustment/
- Gneiting and Raftery (2007), Strictly Proper Scoring Rules, Prediction, and Estimation: https://doi.org/10.1198/016214506000001437

This document records a reusable research method, not a trading strategy, forecast, or claim of profitability. No account data, private credentials, source archives or private operational details are included.
