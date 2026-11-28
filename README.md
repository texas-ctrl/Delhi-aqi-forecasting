# Delhi AQI Forecasting

This project studies the CPCB Delhi city-level hourly AQI series together with hourly pollutant and weather readings aggregated from six monitoring stations. The current analysis covers 2018 through September 2026. It uses the CPCB target values as supplied for every included year, including 2021; the analysis does not mask or replace the 2021 values. All winter-start years 2018–2025 are included.

## Research question

At a 4 PM forecast origin, can a compact model estimate whether Delhi AQI will reach 301 exactly 48 hours later, when the current AQI is below 301? This exact endpoint is the primary research outcome. A secondary alert-style label asks whether AQI reaches 301 at any hour in the following 48 hours. Exact-endpoint and any-hour 24- and 72-hour targets are exploratory. A separate post-hoc analysis asks whether AQI that starts at 301 or higher is below 301 exactly 48 hours later.

## Data and preparation

- **Target:** CPCB city-level hourly AQI workbooks. Local source coverage runs from 2018 through September 2026; unavailable months are skipped. The original CPCB city values are used as supplied, with no station-derived AQI substituted.
- **Predictors:** hourly pollutant and weather readings from Anand Vihar, Rohini, RK Puram, Punjabi Bagh, ITO, and Okhla. The main compact model uses AQI, winter day, temperature, relative humidity, and wind speed.
- **2021 handling:** there is no year-based review flag, AQI mask, or winter exclusion in the current notebooks. The earlier station-PM proxy comparison is not used to change the CPCB target values. It was not an independent validation of every CPCB record.
- **Preparation order:** run Notebook 01 to build the merged hourly file, Notebook 02 to create EDA plots and the daily label table, then Notebook 03 to evaluate models. Start Jupyter in `notebooks/` so the relative paths resolve.
- **Coverage:** the annual chart omits 2026 because it is partial. The 2021 annual AQI is included.

## Forecast splits and model

The 4 PM winter data has 962 daily rows across winter-start years 2018–2025. The development/training set is winters 2018–2023, validation is winter 2024–25, and the final retrospective evaluation is winter 2025–26. Winter 2020–21 is included in training/development.

The compact model is logistic regression (`C=0.1`) with five inputs: AQI, `season_day`, temperature, relative humidity, and wind speed. `C` controls regularization strength: a smaller value shrinks coefficients more; the current notebook fixes it at 0.1 and does not run a grid search. Five candidate model families were compared: AQI-only logistic regression, AQI plus winter timing logistic regression, all-feature logistic regression, Random Forest, and Histogram Gradient Boosting. The compact model was retained for parsimony and easier interpretation; it did not numerically outperform every larger candidate. No paired uncertainty test establishes that their scores are equivalent.

The project keeps the existing probability cutoffs at 0.3 for exact +48 h and 0.4 for any-hour +48 h. This run does not retune them or reproduce their original selection. Because 2025–26 results had already been inspected in earlier work, the refreshed figures are a retrospective evaluation, not a newly sealed test.

## Results after including every winter

### Descriptive event counts

- The notebooks identify **81 threshold onsets** after at least 24 complete observed hours below AQI 301: 13, 10, 13, 10, 11, 5, 7, and 12 in winter-start years 2018 through 2025 respectively.
- In the known exact +48h table, **428 of 564 high outcomes (76%)** were already at or above 301 at the 4 PM origin. Among rows starting below 301, **136 of 382 (36%)** were high exactly 48 hours later. These are forecast-day counts, not independent events.
- The model split has 722 daily rows in development winters, 120 in validation, and 120 in the 2025–26 evaluation winter. For the onset labels, the known +48h rows are 295 development exact outcomes, 59 validation, and 28 evaluation; the any-hour label has 278, 57, and 28 respectively.

### Cross-winter and chronological evaluation

In leave-one-winter-out evaluation across winter-start years 2018–2024, the compact model scored:

| Outcome | Eligible held-out days | Positive days | AP | ROC AUC | Brier | Worst-winter AUC |
|---|---:|---:|---:|---:|---:|---:|
| Exact +48h | 354 | 117 | 0.69 | 0.81 | 0.162 | 0.57 |
| Any hour within +48h | 335 | 142 | 0.75 | 0.78 | 0.188 | 0.57 |

The all-feature logistic model scored 0.68/0.82/0.158 (AP/AUC/Brier) for exact +48h and 0.76/0.79/0.181 for any-hour +48h. This supports describing the compact model as a parsimonious choice, not as the best model on every metric.

The strictly chronological expanding-window check (each winter predicted only from earlier winters, through 2024–25) gave exact +48h AP/AUC/Brier **0.670/0.797/0.165** on 310 days with 97 positives, and any-hour +48h **0.727/0.769/0.193** on 291 days with 118 positives. Seven-day block ranges were broad: exact AP 0.570–0.766, AUC 0.738–0.855, Brier 0.143–0.189; any-hour AP 0.630–0.806, AUC 0.711–0.828, Brier 0.172–0.216. These ranges describe the observed winters and are not a guarantee about future winters.

### 2025–26 retrospective reanalysis

Only 28 onset-eligible forecast days were available for each +48h outcome. The winter was unusually high-risk: 19/28 were exact-endpoint positives and 23/28 were any-hour positives.

| Outcome | Positives | AP (prevalence reference) | ROC AUC (day-resampling range) | Brier (training-prevalence reference) |
|---|---:|---:|---:|---:|
| Exact +48h | 19/28 | 0.75 (0.68) | 0.60 (0.34–0.82) | 0.280 (0.339) |
| Any hour +48h | 23/28 | 0.92 (0.82) | 0.67 (0.40–0.89) | 0.232 (0.305) |

At the fixed cutoffs, the exact model caught 14/19 positive forecast days with 6 false alarms; the AQI ≥250 comparison rule caught 13/19 with 6 false alarms. The any-hour model caught 16/23 with 4 false alarms; the simple rule caught 15/23 with 4 false alarms. The differences are small. Of 11 unique onsets with a usable forecast window in this winter, the any-hour cutoff warned before 9. Day-resampling is only a rough uncertainty check because adjacent days are dependent.

## Interpretation and limitations

- The exact +48h endpoint remains the primary outcome; the any-hour label is secondary and the other horizons are exploratory.
- The test winter is small and unusually polluted. Its AP values should be read against the high prevalence; AUC ranges are wide. These results do not demonstrate a reliable operational alert system.
- Inputs are observed values at 4 PM. Their real-world reporting delay and availability at that issue time have not been verified. The app is not a live CPCB ingestion service and does not forecast a numeric AQI.
- Leave-one-winter-out folds can train on later winters. The expanding-window evaluation is the closer simulation of forecasting a future winter.
- The AQI ≥250 comparison is a project baseline, not an official CPCB or CAQM rule. The model is not an evaluation of the full GRAP decision process.
- The CPCB city-level target and station predictors have different aggregation. Six station readings do not independently reproduce the city AQI.
- The earlier 2021 PM-proxy comparison did not establish that official CPCB values were wrong or validate every historical row. The current analysis uses CPCB’s values as supplied and does not make a row-by-row bulletin audit claim.
- Rainfall and clearance analyses are exploratory. The rainfall diagnostic uses observed future rainfall, so it is not an operational forecast feature.

## Secondary analyses

The post-hoc clearance task had 486 known development days starting at AQI ≥301, with 128 clearances. The compact model’s leave-one-winter-out AP/AUC/Brier was 0.53/0.74/0.164; all columns gave 0.51/0.74/0.169. In the 2025–26 exploratory check, 90 days included 20 clearances; AUC was 0.81 (day-resampling range 0.70–0.91), AP 0.58 (prevalence 0.22), and Brier 0.133. This task was formulated after the onset analysis.

The descriptive rainfall table has 958 usable rows across the included winters. Rain was nonzero on 151/958 days (15.8%) and at least 1 mm on 42/958 (4.4%). High-start clearance shares ranged from 21% with no rain (493 days) to 80% above 5 mm (5 days). Rainier groups are small; these are associations, not causal results. An oracle using realized next-48-hour rain did not improve onset scores and is not a real forecast experiment.

## Interactive demo

The optional Streamlit interface is a local historical replay and manual what-if prototype. Each replay score is generated by an expanding-window model trained only on winters earlier than the selected winter; the earliest winter has no score because no earlier training data is available. The replay shows those scores beside the AQI that later occurred. It also lets a user enter values for the frozen model. It does not retrieve live readings, provide a numeric AQI forecast, or issue an official warning.

From the repository root:

```text
pip install -r requirements.txt
streamlit run app.py
```

Leave-one-winter-out comparisons elsewhere in the notebook may train on winters later than the one being scored; they are transfer diagnostics, not historical real-time forecasts. The expanding-window evaluation and dashboard replay use earlier winters only.

`models/frozen_models.joblib` and `models/frozen_models.json` contain a later refit trained on all winter-start years 2018–2025. Do not use that all-years refit to reproduce any retrospective evaluation metric.

## Repository layout

- `notebooks/` — data preparation, EDA, labels, and model evaluation.
- `raw_data/`, `aqi_target/`, `processed_data/` — station inputs, CPCB AQI inputs, and generated data.
- `eda_plots/`, `results/` — generated plots and result tables.
- `models/` — serialized models and metadata.
- `app.py`, `app_data/` — Streamlit prototype and small replay files.
- `paper_figures/` — current paper figures and placement notes; regenerate after Notebook 03 with `python src/build_paper_figures.py`.
- `docs/` — source review and project notes.

## Publication positioning

Delhi AQI and PM2.5 forecasting studies already exist. Treat the cited examples as a starting point, not an exhaustive or systematic literature review: [Pande et al. (2024)](https://www.sciencedirect.com/science/article/pii/S0269749124007541), [Yadav et al. (2025)](https://agupubs.onlinelibrary.wiley.com/doi/10.1029/2025JD043719). Position this work around its specific 4 PM threshold-crossing question, compact inputs, and winter-based evaluation. Do not claim that it is the first Delhi AQI model or that it outperforms the official forecast system.

For evaluation design and probability quality, see [Roberts et al. (2017)](https://www.wsl.ch/lud/biodiversity_events/papers/Roberts_et_al-2017-Ecography.pdf) and [Gneiting and Raftery (2007)](https://sites.stat.washington.edu/people/raftery/Research/PDF/Gneiting2007jasa.pdf). Verify the full references and expand the literature search before submission.
