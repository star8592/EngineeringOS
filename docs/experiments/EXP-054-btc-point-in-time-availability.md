# EXP-054: Point-in-time availability for market and event data

Date: 2026-12-05  
Status: Minimal temporal fixture passed; project integration and Z890 verification pending.  
Origin project: [CryptoOpportunityLab BTCIS P0](https://github.com/star8592/CryptoOpportunityLab/pull/10)  
Reusable scope: any project that makes decisions from external events, market data, macro releases, filings, news or revised datasets.

## Problem and customer value

A data point's observation date is not necessarily the time when a market participant could know it. Backtests that use today's revised history or treat an event's effective date as its publication time can introduce look-ahead bias and materially overstate strategy performance.

The customer impact is direct: a model may appear to anticipate a market event only because the backtest accidentally used information that had not yet been released.

## Problem localization

The BTC market research workflow exposed three common temporal ambiguities:

1. Event/economic time: when the underlying event happened or the measured period ended.
2. Public availability: when the source actually released the information.
3. System availability: when the collector ingested, validated and made the record available to the model.

Examples from official source documentation:

- CFTC COT reports normally describe Tuesday positions and are generally published Friday at 3:30 p.m. Eastern. A Tuesday observation date must not make the report available to a Wednesday strategy decision.
- ALFRED preserves historical data vintages so researchers can retrieve the values that were available on a past date. Today's FRED value is not automatically the value known to a historical decision.
- SEC EDGAR company submissions and XBRL data can update throughout the day; source publication/filing availability must be retained separately from the fiscal period described by the filing.

The CFTC announced on 2026-10-27 a plan to increase publication frequency for agricultural-market COT data. This announcement must not be assumed to change the BTC-related Traders in Financial Futures schedule; the actual dataset and official release calendar remain authoritative.

## External research and design comparison

| Approach | Finding | Decision |
|---|---|---|
| Filter only by event_time | Leaks data released later and revised values into earlier decisions | Reject |
| Public-information replay using source_published_at | Reconstructs what was publicly available by a cutoff | Adopt where reliable publication time exists |
| System-operational replay using validated_at | Reconstructs what this particular pipeline had actually made usable | Adopt for operational replay |
| Infer missing publication time from event_time | Produces false certainty and can introduce look-ahead | Reject; mark unavailable/unknown |
| Use current revised macro history for every historical date | Ignores vintage revisions | Reject; use ALFRED/vintage history or preserve source revisions |

Canonical temporal fields:

- event_time / observation_period
- source_published_at
- first_seen_at
- ingested_at
- validated_at
- knowledge_cutoff
- revision_id / revision_parent

All timestamps must be timezone-aware, normalized to UTC while retaining source timezone and precision. The pipeline must not make a record usable before it has been ingested and validated.

## Minimal experiment

The originating BTCIS experiment is stored in:

- [Experiment record](https://github.com/star8592/CryptoOpportunityLab/blob/feat/btc-intelligence-p0-research/research/experiments/btc-pit-001.md)
- [Regression fixture](https://github.com/star8592/CryptoOpportunityLab/blob/feat/btc-intelligence-p0-research/research/experiments/test_btc_pit_001.py)
- [BTCIS design proposal](https://github.com/star8592/CryptoOpportunityLab/blob/feat/btc-intelligence-p0-research/docs/23-BTC-MARKET-INTELLIGENCE-SYSTEM.md)

The Python standard-library fixture covers:

1. CFTC Tuesday-as-of / Friday-publication timing.
2. A later macro-data revision not appearing in an earlier snapshot.
3. Public historical availability versus late system backfill.
4. Missing publication timestamps excluded from strict public replay.
5. Timezone offset normalization.
6. Naive timestamps rejected.
7. Validation cannot precede ingestion.

Result: 9/9 tests passed in an isolated Python 3.13 execution environment. The first run exposed an invalid fixture ordering (validated_at earlier than ingested_at); the fixture was corrected and the complete suite passed.

## Decision

Adopt the two replay modes:

- Public-information replay: a record is eligible only at or after its reliable source_published_at.
- System-operational replay: a record is eligible only at or after validated_at, with the original ingested_at and first_seen_at retained for audit.

A missing release timestamp is not a zero-latency timestamp. It is an explicit unknown and must not be silently inferred from event_time.

For every historical model decision, persist a knowledge_cutoff and immutable data snapshot identity. Revisions must be versioned; later revisions may affect later snapshots but must not rewrite earlier decision inputs.

## Reuse guidance

Apply this contract to:

- financial and market data;
- macroeconomic series and release calendars;
- CFTC/COT and other delayed position reports;
- SEC and non-US company filings;
- ETF flow aggregators and issuer disclosures;
- news/event intelligence;
- chain analytics where event time, block time, observation time and indexer availability differ.

The same semantics should be implemented once as a shared schema and test pattern, not copied as separate incompatible timestamp logic into every project.

## Limitations

- Synthetic fixtures only; no live CFTC, FRED, SEC, ETF or exchange collector was exercised.
- No Z890 or production service run was performed.
- No database integration, throughput benchmark, strategy PnL or forecast-accuracy claim is made.
- The originating CryptoOpportunityLab PR #10 is a draft and has not been merged.

## Sources

- CFTC COT reports and publication timing: https://www.cftc.gov/MarketReports/CommitmentsofTraders/index.htm
- CFTC release schedule: https://www.cftc.gov/MarketReports/CommitmentsofTraders/ReleaseSchedule/index.htm
- CFTC 2026-10-27 agricultural-market semiweekly plan: https://www.cftc.gov/PressRoom/PressReleases/9316-26
- ALFRED vintage dates and historical data: https://alfred.stlouisfed.org/help/downloaddata
- FRED versus ALFRED: https://fred.stlouisfed.org/docs/api/fred/fred_vs_alfred.html
- SEC EDGAR API: https://www.sec.gov/search-filings/edgar-application-programming-interfaces
