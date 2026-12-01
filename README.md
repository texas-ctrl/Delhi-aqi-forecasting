# Delhi AQI Forecasting

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24722796.svg)](https://doi.org/10.5281/zenodo.24722796)

This project studies CPCB city-level hourly AQI in Delhi alongside hourly pollutant and weather readings averaged across six monitoring stations. It asks whether information available at 4 PM can indicate a high-AQI outcome in the coming hours. The source series runs through September 2026. The project is a research prototype, not an official warning service.

## Research publication

**Beyond Persistence: Understanding and Forecasting High-AQI Transitions in Delhi**

Tejas Gautam · 2026 · Preprint published on Zenodo

[Read the paper and download the PDF on Zenodo](https://doi.org/10.5281/zenodo.24722796) · [DOI: 10.5281/zenodo.24722796](https://doi.org/10.5281/zenodo.24722796)

### Abstract

Delhi’s winter air pollution often remains high for several days, but anticipating further deterioration poses a different forecasting challenge. This study examines eight winters of hourly Air Quality Index (AQI) data to investigate whether AQI can be predicted to reach 301 or above exactly 48 hours after starting below this threshold. Of 562 high-AQI outcomes, 76% were already high 48 hours earlier. A compact machine learning model using current AQI, seasonal timing, temperature, humidity and wind speed achieved a ROC AUC of 0.834 when evaluated on successive historical winters. In winter 2025–26, its exact 48-hour alerts matched a simple AQI-based rule. These findings highlight the importance of evaluating new high-AQI transitions separately when developing and assessing air-quality forecasting systems.

### Recommended citation

Gautam, T. (2026). *Beyond Persistence: Understanding and Forecasting High-AQI Transitions in Delhi* [Preprint]. Zenodo. https://doi.org/10.5281/zenodo.24722796

**Published research snapshot:** [`7e5ae91545709ef6a2de7f72b4eb0702d96c064c`](https://github.com/texas-ctrl/Delhi-aqi-forecasting/tree/7e5ae91545709ef6a2de7f72b4eb0702d96c064c). Subsequent documentation and dashboard presentation changes do not revise the published results.

## Research question

At a 4 PM forecast origin, can a compact model estimate whether AQI will be at or above 301 exactly 48 hours later, when it starts below 301? The primary label uses that exact endpoint. A secondary label asks whether AQI reaches 301 or above at any hour during the next 48 hours. The 24- and 72-hour labels are exploratory. A separate analysis studies whether AQI starting at 301 or above is below 301 exactly 48 hours later.

## Data and preparation

- **Target:** CPCB hourly city-level AQI workbooks from 2018 through September 2026. The processed hourly file contains 76,680 timestamps and 76,101 non-missing AQI values.
- **2021:** Updated January–December city-level workbooks are included. The processed 2021 series has 8,749 non-missing hourly AQI values and a mean of 207.07 over those values. The project uses CPCB AQI as supplied; station-derived estimates do not replace it.
- **2026:** The author has verified the January–September 2026 workbooks, which are included as 2026 observations. The October workbook, which the author says is available from CPCB, has not yet been added to this repository. The hourly archive has not been independently reconciled with all published CPCB daily bulletins.
- **Predictors:** hourly pollutant and weather readings averaged across Anand Vihar, Rohini, RK Puram, Punjabi Bagh, ITO, and Okhla. The compact model uses AQI, day of winter, temperature, relative humidity, and wind speed.
- **Preparation:** run notebooks in order from the `notebooks/` directory. Notebook 01 builds the hourly merge, Notebook 02 creates EDA outputs and daily labels, and Notebook 03 compares models and saves model/replay files. Notebook 03's rainfall diagnostic and replay charts read the full cleaned 2018–2026 series.

## Winter split

The analysis covers winter-start years 2018–2025: winters 2018–19 through 2025–26. It includes the corrected 2021 source data and 2025–26 as the held-out winter split. There are 962 daily 4 PM forecast origins: 722 development dates (winters 2018–2023), 120 validation dates (2024–25), and 120 held-out dates (2025–26). Unknown outcomes are excluded from label-specific metrics rather than counted as negative.

The 2025–26 outcomes were examined in earlier project analysis. It is therefore a held-out split in the evaluation design, but not an unseen or prospective evaluation. Results from it should be presented with that qualification.

## Descriptive findings

- The onset rule requires at least 24 consecutive observed hours below AQI 301 before a crossing. It identifies **79 winter onsets**, by winter-start year 2018–2025: 13, 10, 11, 10, 11, 5, 7, and 12.
- There are **562** known exact +48-hour high outcomes (AQI ≥301); **429 (76%)** were already high at the 4 PM origin.
- Among starts below 301, **133/385 (35%)** known exact +48-hour outcomes reached 301. This is a forecast-day rate, not an onset/event rate.
- For the secondary any-hour +48-hour label, **163/366 (45%)** known forecasts starting below 301 were positive.

## Model and evaluation

Six model configurations were compared. The compact model is logistic regression with fixed `C=0.1`, using AQI, day of winter, temperature, relative humidity, and wind speed. `C` is fixed in the notebook rather than selected through a grid search. It was retained for parsimony; it does not win every metric.

Chronological expanding-window evaluation through winter 2024–25 trains only on earlier winters. Seven-day block ranges describe variation across observed forecast blocks, not guarantees for future winters.

| Outcome | Eligible days | Positive days | AP | ROC AUC | Brier |
|---|---:|---:|---:|---:|---:|
| Exact +48 h | 313 | 94 | 0.706 | 0.834 | 0.151 |
| Any hour within +48 h | 294 | 116 | 0.735 | 0.784 | 0.186 |

For 2025–26, exact +48-hour AP/AUC/Brier were **0.75/0.61/0.287** (28 known days, 19 positive); any-hour values were **0.92/0.67/0.238** (28 known days, 23 positive). The corresponding positive rates were 0.68 and 0.82, so AP must be read against those high prevalence baselines. Day-resampling AUC ranges were 0.35–0.83 (exact) and 0.40–0.89 (any-hour), reflecting the small sample.

At the existing probability cutoffs (0.3 exact; 0.4 any-hour), the exact-label model and the AQI ≥250 comparison rule each caught 13/19 positive days, with six false alarms each. For any-hour, the model caught 16/23 with two false alarms; the comparison rule caught 15/23 with four false alarms. These cutoffs were not retuned in this refresh. The AQI ≥250 rule is a project baseline, not an official CPCB or CAQM decision rule. The study does not evaluate the full GRAP process.

Leave-one-winter-out results are transfer diagnostics: other folds can train on later winters. For the compact model, exact +48-hour AP/AUC/Brier were 0.71/0.84/0.148; any-hour scores were 0.76/0.80/0.179. The all-feature logistic model scored 0.70/0.84/0.146 and 0.75/0.79/0.179, respectively. The compact model is simpler, not uniformly superior.

The separate clearance task has 485 development forecast origins starting at AQI ≥301 with known +48-hour outcomes; 126 cleared below 301. Compact-model leave-one-winter-out AP/AUC/Brier was 0.52/0.73/0.165. The 2025–26 clearance split has 90 known days, 20 clearances, AUC 0.79 (day-resampling range 0.68–0.90), AP 0.55, Brier 0.138, mean predicted risk 0.23, and observed rate 0.22.

## Limitations

- The held-out 2025–26 subset has only 28 known rows for each main +48-hour label; its results were examined earlier in project work.
- Neighboring daily forecast origins have overlapping future windows, so day-level rows are dependent.
- The any-hour label includes AQI records from +1 hour onward. If the hourly AQI values use overlapping rolling 24-hour calculations, some early values in that window can partly reflect pre-origin measurements. Treat it as a separate alert-style outcome, with exact +48 h as the primary label.
- Six-station averages do not independently reproduce the city AQI target, and live reporting latency has not been assessed.
- Leave-one-winter-out results are not chronological forecasts, and feature selection was not nested within evaluation folds.
- Some hourly archive values differ from published daily AQI bulletins; the differences remain unresolved. See [source review](docs/CPCB_AQI_source_review.md).
- The original probability cutoff selection was not independently reproduced.
- The dashboard is a historical replay/manual-input prototype, not connected to a live CPCB feed and not an operational warning service.

## Run notebooks and dashboard

For historical reproducibility, start from the published research snapshot and use Python 3.10.11 with scikit-learn 1.7.2. The pinned `requirements-research.txt` records selected package versions; it is not a complete environment lock. For notebook execution, install the broader dependencies first, then apply the recorded pins:

```text
python -m pip install -r requirements.txt -r requirements-research.txt
```

The combined environment has not been independently tested from a clean installation. For a general development installation (which may resolve different versions), from the repository root:

```text
pip install -r requirements.txt
```

Open Jupyter with `notebooks/` as the working directory and run `01_explore_data.ipynb`, `02_eda_data.ipynb`, and `03_baselines_and_models.ipynb` in order. Launch the local dashboard from the repository root:

```text
streamlit run app.py
```

The frozen model is trained on winter-start years 2018–2025. The dashboard replay files include the available series through winter 2025–26.

## Repository map

- `notebooks/` — data preparation, EDA, labels, and model comparisons.
- `raw_data/`, `aqi_target/` — station and CPCB source files.
- `processed_data/` — regenerated hourly merge, cleaned analysis file, daily labels, and onset timestamps.
- `eda_plots/`, `results/`, `paper_figures/` — regenerated EDA and analysis figures.
- `models/` — frozen model and training metadata.
- `app.py`, `app_data/` — Streamlit historical replay prototype and its input data.

The published manuscript is available from Zenodo using the DOI above. The cited commit is the immutable reference for the research results. Historical audit and change logs document earlier development stages.

## Publication positioning

Delhi AQI and PM2.5 forecasting studies already exist. The literature search in this repository is a starting point, not an exhaustive or systematic review. The contribution is the 4 PM threshold-transition question, compact inputs, and winter-based evaluation. The study does not establish novelty through an exhaustive search or directly compare performance with official forecasts.

## Rights and reuse

The published paper is available under CC BY 4.0 on Zenodo. Original project code is licensed under the [MIT License](LICENSE). Third-party datasets, publications, reference documents and other non-code research artifacts are outside the MIT license scope. See [rights and attribution notes](docs/RIGHTS.md).
