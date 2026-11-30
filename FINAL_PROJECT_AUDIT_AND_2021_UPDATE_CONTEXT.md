# Final Project Audit and 2021 Data Update Context

**Audit completed:** 1 December 2026  
**Repository:** `C:\Users\Deepak\Desktop\aqi-forecasting`  
**GitHub:** published to `main` on 1 December 2026 (commit `6de60fb`).

## What the project currently contains

The project combines CPCB city-level hourly AQI with hourly pollutant and weather readings averaged across six Delhi monitoring stations. The corrected 2021 workbooks and the project author's verified 2026 workbooks are included. The local AQI source coverage currently ends on **30 September 2026**; the October 2026 workbook is not yet in this repository, although the author said it is available from the CPCB portal. The complete 2025–26 winter used in the forecast evaluation runs from November 2025 through February 2026, so the missing October 2026 file does not affect that evaluation.

The main prediction question is whether, at 4 PM, AQI will be at least 301 exactly 48 hours later, for starts below 301. A secondary label asks whether any hourly AQI record reaches 301 during the next 48 hours. The separate clearance label starts at AQI ≥301 and asks whether AQI is below 301 exactly 48 hours later.

## What changed after replacing the 2021 workbooks

I compared the refreshed processed hourly file with the version committed before the replacement. The timestamp grid is unchanged; the AQI values and missingness for 2021 changed.

| 2021 target-series check | Previous processed version | Refreshed version |
|---|---:|---:|
| Non-missing hourly AQI values | 8,438 | 8,749 |
| Mean of non-missing hourly AQI values | 248.24 | 207.07 |
| Common timestamps with AQI in both versions | 8,430 | 8,430 |
| Different AQI values among those common timestamps | — | 6,193 |

This is a comparison of the project's old and updated local CPCB workbook outputs. It does not claim an independent, row-by-row bulletin audit of CPCB's website.

## Outcome changes

The previous column below is the committed analysis before the new 2021 workbooks were processed. The refreshed column is the current rerun. The 2025–26 AQI target was unchanged; the 2021 data changed the development data and therefore the fitted model scores.

| Result | Before replacement | Current rerun |
|---|---:|---:|
| Total winter onsets, winter-start years 2018–2025 | 81 | 79 |
| Onsets in winter 2020–21 | 13 | 11 |
| Known exact +48 h high outcomes | 564 | 562 |
| High outcomes already ≥301 at origin | 428/564 (75.9%) | 429/562 (76.3%) |
| Exact +48 h positives from starts below 301 | 136/382 (35.6%) | 133/385 (34.5%) |
| Known any-hour +48 h positives from starts below 301 | 165/363 (45.5%) | 163/366 (44.5%) |

Onset counts for winter-start years 2018–2025 changed from **13, 10, 13, 10, 11, 5, 7, 12** to **13, 10, 11, 10, 11, 5, 7, 12**. The onset reduction is confined to winter 2020–21.

### Chronological development evaluation

Each winter is scored using earlier winters only; these metrics run through 2024–25 in both versions.

| Outcome | Version | Eligible days / positives | AP | ROC AUC | Brier |
|---|---|---:|---:|---:|---:|
| Exact +48 h | Before | 310 / 97 | 0.670 | 0.797 | 0.165 |
| Exact +48 h | Current | 313 / 94 | 0.706 | 0.834 | 0.151 |
| Any hour within +48 h | Before | 291 / 118 | 0.727 | 0.769 | 0.193 |
| Any hour within +48 h | Current | 294 / 116 | 0.735 | 0.784 | 0.186 |

These are changes in this particular historical evaluation, not proof that correcting one year will improve future performance.

### Held-out winter 2025–26

The positive-day counts stayed the same because the target winter was unchanged. The model was refit from development data containing the updated 2021 values.

| Outcome | Before: AP / AUC / Brier | Current: AP / AUC / Brier | Current fixed-cutoff comparison |
|---|---|---|---|
| Exact +48 h (19/28 positive) | 0.75 / 0.60 / 0.280 | 0.75 / 0.61 / 0.287 | Model and AQI ≥250 rule each caught 13/19; 6 false alarms each |
| Any hour within +48 h (23/28 positive) | 0.92 / 0.67 / 0.232 | 0.92 / 0.67 / 0.238 | Model caught 16/23 with 2 false alarms; rule caught 15/23 with 4 |

The exact-label model's catch count changed from 14 to 13, with the same six false alarms as the comparison rule. For the any-hour label, the model still caught 16 positive days and its false alarms changed from four to two. The test sample is only 28 days per label, and its results were examined in earlier project analysis; do not describe it as unseen or prospective.

### Clearance task

The development clearance set changed from 486 known rows / 128 clearances to 485 / 126. Compact leave-one-winter-out AP/AUC/Brier changed from **0.53/0.74/0.164** to **0.52/0.73/0.165**. The 2025–26 clearance result changed from AUC/AP/Brier **0.81/0.58/0.133** to **0.79/0.55/0.138** (90 known rows, 20 clearances in both versions).

## Fresh rerun and output checks

The three notebooks were executed in fresh kernels, in order, on 1 December 2026:

| Notebook | Code cells | Errors |
|---|---:|---:|
| `01_explore_data.ipynb` | 6 | 0 |
| `02_eda_data.ipynb` | 25 | 0 |
| `03_baselines_and_models.ipynb` | 23 | 0 |

Notebook 03 originally exposed a stale input path in the rain/replay cell. It now reads `delhi_6station_avg_2018_2026_cleaned.csv`, so its rainfall diagnostic and hourly replay use the full cleaned series rather than stopping at 2025. After the path correction, Notebook 03 was run again from a fresh kernel and completed with no cell errors.

Refreshed outputs checked:

- 76,680 hourly timestamp rows from 2018-01-01 00:00 to 2026-09-30 23:00; 76,101 non-missing AQI values.
- 962 daily 4 PM winter origins, 79 onsets, and 28 known 2025–26 rows for each primary +48-hour label.
- Full-series rainfall diagnostic: 960 usable origins; 2025–26 contributes 118 usable rows because some rainfall windows do not meet the 40-of-48 observed-hour rule. Realized future rain is an exploratory/oracle diagnostic and is not in the frozen model features.
- Dashboard replay exports: 962 daily rows and 37,152 hourly rows, with hourly replay coverage through 31 March 2026 (the app keeps October–March months for its winter charts).
- Frozen models: trained on winter-start years 2018–2025; features `AQI`, `season_day`, temperature, relative humidity, and wind speed; cutoffs remain 0.3 and 0.4.
- The figure builder ran successfully. The transition matrix reports 252 low→low, 133 low→high, 146 high→low, and 429 high→high forecast-day transitions. Held-out alert counts match Notebook 03.

## Leakage and interpretation review

No future-target leakage was found in the onset model's feature list. It includes only origin-time AQI, past AQI lags (`AQI_24h`, `AQI_48h`, `AQI_72h`), origin-time pollutant/weather values, and `season_day`; target columns, future-AQI columns, future changes, and bookkeeping columns are excluded. The past lags are shifted backward in time. Median imputation and scaling are inside the model pipeline, so they are fitted on each training fold.

Whole winters define the development (2018–2023), validation (2024–25), and held-out (2025–26) splits. The chronological evaluation uses only earlier winters. Leave-one-winter-out results are transfer diagnostics because other folds can include later winters. The frozen model is refit through 2025 for manual what-if use; it must not be used to reproduce the held-out score.

Important limits remain: daily forecast rows overlap in their future windows; day-resampling does not represent uncertainty across winters; test prevalence is high; live availability and reporting delay have not been validated; and the dashboard is not connected to a live feed. The any-hour label includes intermediate hourly AQI values; if those values use rolling 24-hour windows, some early window values may overlap pre-origin observations. Keep the exact +48-hour endpoint as the primary outcome and describe the any-hour result as a separate alert-style target.

The AQI ≥250 comparator is a project baseline, not an official CPCB/CAQM action rule. The project predicts event risk, not a numeric AQI value, and does not evaluate the complete GRAP decision process. `C=0.1` is fixed, not tuned by grid search.

## File cleanup and remaining work

Removed only redundant derived outputs with no active references: the obsolete 2018–2025 aggregate CSV pair, the unused `anand_vihar_2025_merged.csv`, the duplicate figure, and empty intermediate render folders. Source workbooks, raw station data, the 2021 reconstruction/proxy archive, paper drafts, and paper assets were retained.

The manuscript drafts in `output/` remain unreconciled; several versions exist and none was selected as authoritative. This audit does not claim that the paper is publication-ready or that every AQI value has been independently validated against bulletins. The author confirmed the 2026 workbooks; no row-by-row external audit was performed. The audited project changes were pushed to GitHub `main` in commit `6de60fb`.
