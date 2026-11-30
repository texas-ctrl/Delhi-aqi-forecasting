# Delhi AQI Forecasting — Status and Audit

**Updated:** 1 December 2026
**Local project:** `C:\Users\Deepak\Desktop\aqi-forecasting`
**GitHub:** Published to `main` on 1 December 2026 (commit `6de60fb`).

## Scope and source status

The project uses CPCB city-level hourly AQI as its target and averages hourly pollutant and weather observations across six Delhi stations for predictors. Updated 2021 AQI workbooks and the author-verified January–September 2026 workbooks are included. The 2026 records are treated as verified by the project author; this audit did not independently compare every row to CPCB bulletins.

The merged hourly target file spans 2018-01-01 00:00 through 2026-09-30 23:00: it has 76,680 timestamp rows and 76,101 non-missing AQI values. Corrected 2021 contains 8,749 non-missing hourly AQI values; their mean is 207.07. These are summaries of the project's local CPCB workbooks, not separate official annual statistics.

## Pipeline and rerun

The notebooks were rerun in order with fresh kernels on 1 December 2026:

| Notebook | Code cells completed | Errors |
|---|---:|---:|
| `01_explore_data.ipynb` | 6/6 | 0 |
| `02_eda_data.ipynb` | 25/25 | 0 |
| `03_baselines_and_models.ipynb` | 23/23 | 0 |

Notebook 01 creates the hourly station/AQI merge. Notebook 02 produces EDA, daily 4 PM rows, forecast labels, and onset dates. Notebook 03 compares model families, generates chronological evaluation, saves the frozen models, and writes dashboard replay data. Its rainfall/replay cell reads the full cleaned 2018–September 2026 series. The run includes complete winter-start years 2018–2025 (2018–19 through 2025–26), 962 daily forecast origins, and 79 onsets.

## Split and main findings

- Development: winters 2018–2023; validation: 2024–25; held-out winter: 2025–26. The held-out winter results were examined during earlier project work, so they are not an unseen or prospective evaluation.
- The onset rule requires at least 24 consecutive observed hours below 301 before a crossing. Onsets by winter-start year 2018–2025: 13, 10, 11, 10, 11, 5, 7, 12.
- There were 562 known +48-hour outcomes at AQI ≥301; 429 (76%) were already ≥301 at 4 PM.
- Among origins below 301, exact +48-hour label: 133/385 positive (35%). Any-hour +48-hour label: 163/366 positive (45%). These are day-level rates, not event counts.

The compact model is logistic regression with fixed `C=0.1` and inputs AQI, winter day, temperature, relative humidity, and wind speed. Five model families were compared; the compact model was retained for parsimony, not because it wins every metric. `C` was not grid-searched.

Chronological expanding-window results through winter 2024–25:

| Label | Eligible forecast days | Positives | AP | AUC | Brier |
|---|---:|---:|---:|---:|---:|
| Exact +48 h | 313 | 94 | 0.706 | 0.834 | 0.151 |
| Any hour within +48 h | 294 | 116 | 0.735 | 0.784 | 0.186 |

Held-out winter 2025–26, 28 known days for each +48 h label:

| Label | Positives | AP (prevalence) | AUC (day-resampling range) | Brier |
|---|---:|---:|---:|---:|
| Exact +48 h | 19/28 | 0.75 (0.68) | 0.61 (0.35–0.83) | 0.287 |
| Any hour within +48 h | 23/28 | 0.92 (0.82) | 0.67 (0.40–0.89) | 0.238 |

The high positive rates raise AP baselines; report prevalence alongside AP. With the existing cutoffs (0.3 exact and 0.4 any-hour), the exact model and the AQI ≥250 comparison rule each caught 13/19 positive days with six false alarms. For any-hour, the model caught 16/23 with two false alarms; the comparison rule caught 15/23 with four false alarms. These cutoffs were not tuned in this refresh. The AQI ≥250 rule is a project baseline, not an official decision rule.

The separate clearance analysis has 485 development rows starting ≥301 with known +48 h outcomes; 126 cleared. Compact leave-one-winter-out AP/AUC/Brier: 0.52/0.73/0.165; all-feature logistic: 0.56/0.74/0.162. In 2025–26, clearance had 90 known rows, 20 clearances, AUC 0.79 (0.68–0.90 day-resampling range), AP 0.55, Brier 0.138, mean predicted risk 0.23 versus observed 0.22.

## Leakage and interpretation checks

- Future target columns and bookkeeping fields are excluded from features. Permitted model inputs are origin-time AQI, past AQI lags, origin-time pollutant/weather measurements, and winter day. The compact model uses AQI, winter day, temperature, humidity, and wind speed.
- Onset forecasts are restricted to origins below 301; clearance forecasts start at or above 301.
- Winter-based split masks are used, and chronological scores train on earlier winters only.
- Leave-one-winter-out results are transfer diagnostics; some folds may train on later winters.
- Daily origins overlap in their future windows. Block ranges reflect variability across observed blocks and do not establish performance across future winters.
- Observed weather at 4 PM is used; live availability and reporting delay have not been validated.
- The model estimates threshold-event risk, not a numeric future AQI value. The dashboard is historical replay/manual input, not live ingestion or an official warning service.
- The secondary any-hour label uses intermediate hourly values from +1 to +48 h. If the hourly AQI records use overlapping rolling 24-hour windows, some early target values can partly reflect pre-origin observations; this is an interpretation limit, not a model-feature leak.

## Refreshed outputs

The rerun refreshed the processed hourly files, daily labels, onset dates, EDA plots, model artifacts and metadata, result tables/plots, and dashboard replay CSVs. Rainfall diagnostic: 960 usable forecast origins. Replay export: 962 daily rows and 37,152 hourly rows through 31 March 2026. The figure-generation script completed and verified the notebook's transition and alert counts. The 2026 workbook is included as author-verified. Manuscript drafts in `output/` were not updated; their tables, figures, and prose must be reconciled with these current results before submission. The audited project changes were pushed to GitHub `main` in commit `6de60fb`.

## Author details supplied

Tejas Gautam; second-year student, Department of Computer Science, SRM Institute of Science and Technology; Delhi NCR, India; `tejasgautam2007@gmail.com`; ORCID `0009-0008-1747-9392`. Confirm the institutional campus/address and journal format before submission.
