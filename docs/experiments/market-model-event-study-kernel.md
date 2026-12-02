# Market-model event study kernel

## Model
Estimate the market model on a pre-event estimation window:
R_i,t = alpha_i + beta_i * R_m,t + epsilon_i,t

Abnormal return:
AR_i,t = R_i,t - (alpha_i + beta_i * R_m,t)

Cumulative abnormal return:
CAR_i[a,b] = sum(AR_i,t) over the frozen event window.

The baseline variance formula accounts for OLS estimation uncertainty under standard assumptions. A normal p-value is approximate. Event-induced variance, autocorrelation, overlapping events, non-synchronous trading, and cross-sectional dependence need separate treatment.

## Data and protocol gates
- Freeze first-public event timestamp, instruments, direction hypothesis, estimation window, event window and controls before outcome inspection.
- Use a split-adjusted and consistently timestamped price series with documented venue/feed and corporate-action policy.
- Post-close events require extended-hours data; clustered macro/issuer events require intraday bars.
- Do not replace controls after observing returns.
- Report spreads, commissions, slippage, borrow and financing separately.
- Short trades require verified borrow, hard stop-loss and explicit maximum loss. This research kernel does not enable leverage or live execution.

## Implementation
The project's dependency-free OLS kernel requires at least 60 ordered estimation observations, a pre-event gap, and rejects declared confounders in the event window. Unit tests use synthetic data only. No real equity alpha is claimed.

## External implementations reviewed
- LemaireJean-Baptiste/eventstudy is GPL-3.0; methodology reviewed, code not incorporated: https://github.com/LemaireJean-Baptiste/eventstudy
- Alpaca's official Python SDK is Apache-2.0; compatible licensing does not grant SIP/IEX data entitlements: https://github.com/alpacahq/alpaca-py
- Brown & Warner (1985): https://doi.org/10.1016/0304-405X(85)90042-X
- MacKinlay (1997): https://www.bu.edu/econ/files/2011/01/MacKinlay-1996-Event-Studies-in-Economics-and-Finance.pdf

No package was added to the production dependency graph in this research iteration.
