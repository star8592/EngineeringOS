# CPI vintage and compound event timing controls

## CPI source and vintage integrity
The BLS Public Data API v1 supports unauthenticated queries, with documented limits of 25 queries per day, 25 series per query and up to 10 years per request. For CPI-U all items, use:
- CUSR0000SA0: seasonally adjusted index
- CUUR0000SA0: not seasonally adjusted index

Do not infer a monthly change across a missing month. Compute month-over-month changes only from adjacent available months; compute year-over-year changes only when the exact month 12 months earlier exists. Preserve raw responses, retrieval timestamps and SHA-256 hashes. Latest revised historical values are not point-in-time vintages.

Official API: https://www.bls.gov/developers/api_signature_v2.htm

## 2025 shutdown data gap
BLS reports that October 2025 CPI data were not collected because of the lapse in appropriations. November 2025 indexes used carry-forward imputation for the missing October base. BLS also did not publish October 2026 twelve-month changes where the October 2025 base was missing. Therefore:
- Never interpolate October 2025.
- Flag November 2025 as a shutdown-affected comparison.
- Exclude the missing October 2025 base from October 2026 year-over-year calculations.
- Show sensitivity both including and excluding the affected November 2025 observation.

Official FAQ: https://www.bls.gov/cpi/additional-resources/2025-federal-government-shutdown-impact-cpi-faq.htm

## Seasonally adjusted versus unadjusted contracts
A monthly SA CPI contract and an annual NSA CPI contract are related through the seasonal adjustment process and the year-ago index. They are not independent confirmations. A cross-contract check can algebraically infer the NSA monthly index change implied by an annual bracket, then compare the implied NSA-minus-SA difference with historical November differences. This is a consistency diagnostic only, not a probability calibration or trading signal. Open-ended tail brackets must remain open-ended; do not assign arbitrary values to calculate an expected mean.

## Compound event timing
Record separately:
- First-public issuer earnings release timestamp
- Earnings call time
- FOMC calendar/statement time and press conference time
- BLS statistical release time
- SEC filing acceptance timestamp

For December 9, 2026, the Federal Reserve calendar lists the FOMC meeting at 2:00 p.m. ET and press conference at 2:30 p.m. ET. Broadcom scheduled its FY2026 results after the U.S. market close and a 2:00 p.m. PT / 5:00 p.m. ET call. November CPI is scheduled for December 10 at 8:30 a.m. ET. The AVGO after-close reaction and next-morning CPI fall inside the same close-to-close interval; daily returns cannot isolate their effects. Intraday and extended-hours data plus the first-public release timestamp are required.

Sources:
- https://www.federalreserve.gov/newsevents/2026-december.htm
- https://investors.broadcom.com/news-releases/news-release-details/broadcom-inc-announce-fourth-quarter-and-fiscal-year-2026
- https://www.bls.gov/schedule/news_release/cpi.htm

No event signal is admitted from this timing analysis.
