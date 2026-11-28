# Delhi AQI Forecasting Project — Full Handoff and Audit Notes

**Status note date:** 29 November 2026
**Repository:** `texas-ctrl/Delhi-aqi-forecasting`
**Local project folder:** `C:\Users\Deepak\Desktop\aqi-forecasting`

This document records the project as it appears in the local repository and in the project discussions. It separates findings supported by notebook outputs or checked primary sources from checks that have not been independently repeated. On 28 November 2026, Notebooks 01–03 were run in sequence from fresh kernels after the 2021 inclusion changes; all code cells completed without errors. This confirms the local run, but is not a clean-clone reproduction.

## 1. Project in one paragraph

This is a retrospective study of Delhi's hourly city-level AQI and hourly pollutant/weather readings from six monitoring stations. The research question is whether measurements available at a 4 PM forecast origin can help estimate a high-AQI threshold outcome over the following days. The current paper design makes **AQI at least 301 exactly 48 hours later, among origins starting below 301**, the primary endpoint. A second label asks whether AQI reaches 301 at **any hour** in the next 48 hours. Separate exploratory targets cover 24 and 72 hours. A post-hoc model studies clearance from an AQI of 301 or above. The work is retrospective: the dashboard does not ingest live CPCB data, issue an official warning, or predict a numeric AQI value.

## 2. Author and project context

- **Author supplied:** Tejas Gautam, second-year B.Tech student, Department of Computer Science, SRM Institute of Science and Technology (SRMIST), India.
- **ORCID shown by the author:** `0009-0008-1747-9392`.
- **Email supplied for the paper:** `tejasgautam2007@gmail.com`.
- **Location supplied:** Delhi NCR, India. Confirm the exact institutional campus and postal affiliation before submission; a location and an institutional address are not necessarily the same.
- No co-author list has been confirmed in the project record. Add a supervisor or other contributor only if they meet the target journal's authorship requirements and agree to the final paper.
- The author is learning ML through this portfolio/research project and has asked for explanations in plain language and in small steps.

## 3. Data and files

### 3.1 AQI target series

- Source files are CPCB city-level hourly AQI workbooks under `aqi_target/`.
- The analysis target starts in **2018**. There is no 2017 city-target year in the current analysis; the earlier 2017 mention was corrected by the author.
- Notebook 01 currently describes coverage through September 2026. The CPCB repository screenshot shared on 22 November 2026 showed that an October 2026 monthly AQI file was available online. That screenshot does **not** mean October has already been merged into this local processed dataset: the repository README and notebook describe the local build as ending in September 2026.
- The project keeps the downloaded city AQI values as the target. It does not replace them with an AQI recalculated from station-level PM readings.

### 3.2 Station measurements

Notebook 01 lists six stations and merges their hourly readings with the city AQI series:

| Station | CPCB site ID used in filenames/project | Project folder |
|---|---:|---|
| Anand Vihar | 301 | `raw_data/anand_vihar/` |
| ITO | 117 | `raw_data/ito/` |
| Okhla | 1428 | `raw_data/okhla/` |
| Punjabi Bagh | 125 | `raw_data/punjabi_bagh/` |
| R. K. Puram | 124 | `raw_data/rk_puram/` |
| Rohini | 1430 | `raw_data/rohini/` |

The author accepts responsibility for the Okhla site identification. This handoff records that project decision; it does not claim a fresh independent portal audit of every station ID.

The project uses six stations for pollutant/weather aggregation, but **not every variable is available at every station**. In particular, ITO has no temperature, relative-humidity, or wind readings in the station data discussed in this project. The weather average therefore uses available stations and can vary in station coverage by hour. The final compact model uses AQI, season day, temperature, humidity, and wind speed; it does not use ITO-specific weather.

The README says the 2026 station files cover 1 January–30 September and had been matched against fresh CPCB downloads. This is a specific check of those station files, not a row-by-row re-download and verification of the full 2018–2026 archive.

### 3.3 Data pipeline artifacts

- `notebooks/01_explore_data.ipynb` rebuilds the hourly city AQI and station series. Its current code uses CPCB AQI values as supplied and no longer creates a 2021 review-status column.
- `processed_data/delhi_6station_avg_2018_2026.csv` and the cleaned counterpart are the merged hourly data. The latest run reports **76,680 timestamps**.
- `notebooks/02_eda_data.ipynb` explores the full AQI series and builds **962** daily 4 PM winter rows covering winter-start years 2018–2025.
- `processed_data/daily_4pm_winter_labels.csv` contains the updated labels and features. The 48-hour onset labels have 382 known exact outcomes and 363 known any-hour outcomes.
- `processed_data/winter_onsets.csv` contains **81** onset timestamps across winter-start years 2018–2025.
- `app_data/daily_winter.csv` contains 962 historical rows; `app_data/hourly_small.csv` contains 37,152 hourly rows. Replay probabilities use expanding-window training on earlier winters only; the first winter has no saved score.
- The notebooks also regenerated EDA plots, result tables, frozen model artifacts, and app data. Notebook run status is summarized in the reanalysis checklist.
- The project source and data files intended for version control are tracked; `.gitignore` excludes local drafts, temporary renders, and specified non-project files. This local refresh has not been pushed to GitHub.

### 3.4 AQI method and interpretation

The CPCB National AQI technical report describes pollutant sub-indices for eight pollutants, using the worst valid sub-index as overall AQI. Its minimum-data rules include at least three pollutant sub-indices, including PM2.5 or PM10, and at least 16 valid hours for a pollutant sub-index. PM10, PM2.5, NO2, SO2, NH3 and Pb use 24-hour averaging; CO and O3 use 8-hour averaging.

The paper should describe the target as the **time-stamped CPCB CCR city-level AQI record used in this project**. CPCB bulletins describe their Delhi daily AQI as an average of the preceding 24 hours at 4 PM, so calling the 4 PM value an instantaneous measurement would be misleading. The CCR page also describes city-level aggregation across monitoring locations and warns that averaging obscures spatial differences. The project does not independently reconstruct the official city value from six station readings.

The threshold 301 is the start of the “Very Poor” AQI band in the CPCB categories. AQI ≥301 spans Very Poor and higher AQI values. It is a threshold outcome in this study, not a prediction that CAQM will invoke a particular GRAP stage.

## 4. Research question, labels, and splits

### 4.1 Forecast origin and outcomes

Each forecast row is sampled at **4 PM** on a winter day. The onset task includes only rows where AQI at issue time is below 301.

1. **Primary paper endpoint — exact +48 h:** AQI at the exact 48-hour endpoint is at least 301.
2. **Secondary 48 h alert label — any hour:** at least one hourly AQI from +1 through +48 hours is at least 301.
3. **Exploratory horizons:** exact-endpoint and any-hour targets at +24 h and +72 h.
4. **Post-hoc clearance task:** when AQI starts at 301 or above, predict whether the exact +48 h AQI is below 301.
5. **Descriptive by-day-2 label:** a separate summary label checks whether either the exact +24 h or +48 h endpoint is high.

For any-hour labels, the code treats a row as positive if a recorded future hour reaches 301. It treats a row as negative only if the complete future window is available and no hour reaches 301. If no crossing is observed but the window has missing hours, the outcome stays unknown. Exact-endpoint labels also remain unknown when the endpoint is missing. This avoids silently converting missing future outcomes into negatives.

**Important distinction:** the paper's current pre-specified primary label is exact +48 h. The dashboard's main visual is designed around the any-hour +48 h crossing, because that is more directly understandable as an alert-style replay. Keep this paper/dashboard distinction explicit.

### 4.2 Whole-winter partitions

The current analysis includes winter-start years 2018–2025. Winter 2020–21 is included with its CPCB values as supplied; Notebook 01 no longer adds a year-specific review flag, and Notebook 02 no longer masks those values.

| Role | Winter-start years | Meaning |
|---|---|---|
| Development/train | 2018–2023 | Six winters used for model development and training. |
| Validation | 2024 (winter 2024–25) | Validation winter. |
| Retrospective evaluation | 2025 (winter 2025–26) | Previously inspected and now rescored under the updated source-use choice; not a newly sealed test. |

Notebook 02 reports 962 winter rows. Notebook 03's raw row masks contain 722 development, 120 validation, and 120 retrospective-evaluation rows. For exact +48 h, known onset-label counts by split are 295 (104 positive), 59 (13 positive), and 28 (19 positive). For any-hour +48 h, they are 278 (126 positive), 57 (16 positive), and 28 (23 positive). Label eligibility is smaller than the raw split size because onset forecasts require a starting AQI below 301 and a known future outcome.

Leave-one-winter-out scores can train on later winters than the held-out winter; they are transfer diagnostics, not historical forecasts. The chronological expanding-window check trains only on earlier winters and better matches a forward-in-time simulation. The dashboard replay now uses this earlier-winters-only approach, with no score for the first winter. Neither turns the already inspected 2025–26 results into a prospective evaluation.

## 5. Models and baselines

### 5.1 Compact final specification

The final compact classifier is logistic regression with regularization `C=0.1`, median imputation, and standardization. `C` controls the strength of the coefficient penalty; the current notebook fixes it at 0.1 and does not search across C values. Do not describe C as tuned. Its five inputs are:

- AQI at 4 PM
- day number within the winter (`season_day`)
- temperature (`AT (°C)`)
- relative humidity (`RH (%)`)
- wind speed (`WS (m/s)`)

The model estimates a probability of a threshold outcome. It does **not** estimate the numeric AQI two days later. In the onset case, it estimates a chance of crossing; the separate clearance model estimates a chance of falling below 301 at +48 h.

The current probability thresholds are 0.3 for exact +48 h and 0.4 for any-hour +48 h. The refreshed notebook preserves them and does not retune them on 2025–26; it also does not reproduce their original selection procedure. Any manuscript explanation of that procedure should be checked against project records. The notebook fixes `C=0.1` and includes no grid search over C.

### 5.2 Candidate comparisons

The current modeling notebook compares five candidates on the same cross-winter folds:

1. Logistic regression with AQI only.
2. Logistic regression with AQI and winter timing.
3. Logistic regression with all available columns.
4. Random Forest.
5. Histogram Gradient Boosting.

It also compares feature groups: AQI+season timing, the compact five-feature model, all weather fields, and all columns. In refreshed leave-one-winter-out evaluation, the compact model had AP/AUC/Brier **0.69/0.81/0.162** for exact +48 h and **0.75/0.78/0.188** for any-hour +48 h. The all-column logistic model had **0.68/0.82/0.158** and **0.76/0.79/0.181**, respectively. The compact model was retained for parsimony and simpler inputs, not because it numerically beat every candidate. No paired uncertainty test establishes equivalence to the all-column model.

The comparison is useful, but care is needed when describing it: in some folds and targets, Random Forest or Gradient Boosting perform close to or above a simpler logistic candidate. The conclusion is that the compact model is a pragmatic low-input choice for the project, not that it is universally the best model.

### 5.3 Baselines and metric meanings

- **AQI-only risk baseline:** ranks risk using current AQI only.
- **AQI + winter timing baseline:** adds the day within the winter.
- **Simple threshold rule:** alert when AQI at issue is at least 250. This is a project comparison rule, not an official CPCB/CAQM rule.
- **Literal persistence:** saying the future AQI/category will simply remain what it is now is not the same as the AQI-only risk model. Since onset rows start below 301, a literal “still below 301” prediction has no onset hits; it is a floor reference, not a meaningful competing onset alert.

Metrics used in the notebook:

- **Average precision (AP):** how well high-outcome forecast days are ranked near the top; its no-skill reference is the positive share in that scored set.
- **ROC AUC:** ranking discrimination; 0.5 is chance ranking.
- **Brier score:** average squared probability error; lower is better. It assesses probability quality as well as ranking.
- **Alert counts:** numbers of positive forecast days caught and false alarms at a locked threshold.
- **Event-level hit counts:** whether a unique onset had a warning before it. Do not confuse these with the number/share of positive forecast days caught.
- **Relative economic value (REV):** scenario analysis under assumed action cost/loss ratios. It is not a measured health, money, or policy impact.

## 6. Current quantitative findings after the inclusion reanalysis

### 6.1 Onsets and persistence

The full set of winter-start years has **81 threshold onsets**, defined as a first AQI ≥301 after at least 24 complete observed hours below 301:

| Winter-start year | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | Total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Onsets | 13 | 10 | 13 | 10 | 11 | 5 | 7 | 12 | **81** |

Across rows with known exact +48-hour outcomes, 428 of 564 high endpoints (76%) were already AQI ≥301 at the 4 PM origin. Among 382 known forecasts that started below 301, 136 (36%) were high exactly 48 hours later. These are forecast-day counts, not independent events.

### 6.2 Development checks

The compact model is logistic regression (`C=0.1`) with AQI, winter day, temperature, relative humidity, and wind speed. In leave-one-winter-out evaluation across 2018–2024, it scored:

| Outcome | Held-out days | Positive days | AP | ROC AUC | Brier | Worst-winter AUC |
|---|---:|---:|---:|---:|---:|---:|
| Exact +48 h | 354 | 117 | 0.69 | 0.81 | 0.162 | 0.57 |
| Any hour within +48 h | 335 | 142 | 0.75 | 0.78 | 0.188 | 0.57 |

For exact +48 h, the all-column logistic model scored 0.68/0.82/0.158 (AP/AUC/Brier), compared with the compact model's 0.69/0.81/0.162. For any-hour +48 h, all columns scored 0.76/0.79/0.181 versus compact 0.75/0.78/0.188. Thus the compact model is a low-input, interpretable choice; it is not uniformly the highest-scoring model. No paired uncertainty test establishes equivalence.

In chronological expanding-window evaluation through 2024–25, exact +48 h scored AP/AUC/Brier **0.670/0.797/0.165** on 310 forecasts with 97 positive days (Brier skill 0.263). Any-hour +48 h scored **0.727/0.769/0.193** on 291 forecasts with 118 positive days (Brier skill 0.237). Seven-day block ranges were exact AP 0.570–0.766, AUC 0.738–0.855, Brier 0.143–0.189; any-hour AP 0.630–0.806, AUC 0.711–0.828, Brier 0.172–0.216. These ranges are conditional on the observed winters.

### 6.3 2025–26 retrospective reanalysis

The winter has 118 4 PM rows overall, but only 28 eligible onset days for each +48-hour outcome. It was high-risk: 19/28 were positive for exact +48 h and 23/28 for any-hour +48 h.

| Outcome | Eligible days | Positive days | AP (prevalence reference) | AUC (day-resampling range) | Brier (training-prevalence reference) |
|---|---:|---:|---:|---:|---:|
| Exact +48 h | 28 | 19 | 0.75 (0.68) | 0.60 (0.34–0.82) | 0.280 (0.339) |
| Any hour +48 h | 28 | 23 | 0.92 (0.82) | 0.67 (0.40–0.89) | 0.232 (0.305) |

At the unchanged probability cutoffs, exact +48 h caught 14/19 positive days with 6 false alarms; AQI ≥250 caught 13/19 with 6 false alarms. Any-hour +48 h caught 16/23 with 4 false alarms; AQI ≥250 caught 15/23 with 4 false alarms. Eleven unique onsets had usable forecast windows; the any-hour rule warned before 9. These small differences do not establish reliable warning performance. Because this winter had already been inspected, call the numbers a retrospective reanalysis, not an untouched or prospective test.

### 6.4 Clearance, rain, and decision-value diagnostics

- The post-hoc clearance development task has 486 eligible high-start days and 128 clearances. Compact-model leave-one-winter-out AP/AUC/Brier is 0.53/0.74/0.164; all columns are 0.51/0.74/0.169. In the 2025–26 exploratory check: 90 days, 20 clearances, AUC 0.81 (range 0.70–0.91), AP 0.58 (prevalence 0.22), Brier 0.133, mean predicted risk 0.24 versus observed rate 0.22.
- The rainfall diagnostic has 958 usable days; rain is nonzero in 151/958 (15.8%) and at least 1 mm in 42/958 (4.4%). Among high-start days, clearance shares are 21% with no rain (493 days), 46% with under 1 mm (61), 65% with 1–5 mm (17), and 80% above 5 mm (5). This is descriptive, with very small rainy groups. The rain-oracle uses realized future rainfall and is not a deployable forecast feature.
- Relative economic value is sensitive to assumed cost/loss ratios. At alpha 0.2 and 0.3, the fixed exact cutoff has REV 0.19 and 0.34 versus 0.16 and 0.38 for AQI ≥250. For the any-hour task, fixed-cutoff REV is -0.09 and 0.17 versus -0.18 and 0.18. These scenario values are not measured health or financial impact.

## 7. 2021 source-use decision

The current pipeline keeps all CPCB city-level AQI values, including every 2021 month, unchanged. It does not mark January–September as faulty or mask those values, and it includes winter 2020–21 in model development.

Earlier work compared a six-station PM-derived proxy with the city series. That comparison prompted an earlier review/exclusion, but the proxy is not the CPCB target and does not independently validate every historical hour. It is not a basis for changing or excluding the official source values. The current analysis makes a clear source-use choice—use the CPCB series as supplied—without claiming that a row-by-row bulletin audit has been completed.

## 8. External checks and source-validation record

### Checks recorded as completed or supported by accessible sources

- **CPCB National AQI technical report:** checked for pollutant list, averaging windows, breakpoint logic, minimum-data rules, and categories. One correction to the pasted breakpoint table: Pb “Satisfactory” is 0.6–1.0 µg/m³; preserve CPCB decimal breakpoints for CO/NH3/Pb.
- **CPCB CCR portal:** checked for source-agency acknowledgment and city-level aggregation caveat. The target should remain the exact portal series used; don't assert every historical hourly CCR value was generated by all eight-pollutant rules unless the endpoint documentation proves this.
- **CPCB 20 Dec 2024 bulletin:** reports Delhi AQI 429 (Severe), 36 reporting stations, and describes the AQI as an average of the previous 24 hours at 4 PM. The project series' 16:00 value was reported to match 429. The bulletin's separate particulate daily-average period is 06:00-to-06:00 and must not be treated as the same interval as the 4 PM AQI.
- **Selected CPCB November 2021 bulletins:** checked values include 1 Nov (281, 37 stations), 10 Nov (372, 35), 11 Nov (411, 36), and 12 Nov (471, 36). These demonstrate bulletin values and varying station coverage; they do not verify Jan–Sep 2021.
- **CAQM/PIB annual comparison:** earlier project checks found the local 2024 annual mean about 208 vs the published 209; Jan and Dec 2024 were within one point; 2018–2020, 2022–2023 were reported within roughly 2–4 points; 2025 within about 3 points. Hourly-derived annual means need not equal CAQM's daily method exactly. These are spot comparisons, not a day-by-day audit.
- **2024 file integrity checks:** a previously incorrect 2024 copy was removed/replaced; later checks found February 2024 had 29 days and no year folder was a duplicate. Keep only the current source file and verify the notebook still selects it over similarly named duplicate downloads.
- **Fresh 2026 station downloads:** README records that current local 2026 station files were compared with fresh CPCB downloads. This does not verify every historical year or the later 2026 October AQI workbook.
- **GRAP:** CAQM's revised September 2026 schedule was checked. The manuscript should mention only the relevance of the 301 threshold and must not claim to evaluate CAQM's activation/revocation decisions or the complete GRAP process.

### Checks still incomplete, disputed, or needing a final manuscript audit

- The specific 20 August 2021 CPCB bulletin/value cited in the project notes was not independently confirmed in the CPCB source-review document.
- The full historical AQI archive has not been matched row-by-row against official CPCB bulletins. A few daily bulletins cannot validate all years/hours.
- The 2021 monthly CAQM comparison numbers discussed in editing (including a May value that appeared as 144 vs 146 in different notes) need a clearly named and opened CAQM release before they are stated as confirmed. Bulletin/yearly “Good-to-Satisfactory day” counts depend on the publication edition and reporting window; cite the exact edition and period.
- Literature-source verification was requested for several papers/reports (Lakshmi, Sreenivasulu, Logothetis, Zoqi, Yadav, CAG, PIB, CEEW). The record does not prove that every full text was opened and every paper summary checked. Do not claim a complete literature audit yet.
- The CPCB download process happened over weeks, not on one exact day. State the actual download period if known; do not invent a single retrieval date.
- Verify precise source titles/links and the current revised Direction 104/GRAP schedule if the paper refers to it. Do not cite a folder when an exact order or bulletin PDF is required.
- Reconcile the target definition, cutoff-origin wording, and the paper's tables/text against the final notebook outputs one last time.

## 9. Strengths of the project

1. **Clearer forecasting question:** separates new onsets from already-high AQI persistence and treats clearance separately.
2. **Honest benchmark:** reports the simple AQI ≥250 project comparison alongside the model. On the retrospective winter, the model caught one more positive forecast day for each 48-hour label with the same false-alarm count; this small difference is not proof of general superiority.
3. **Time-aware evaluation:** uses whole winters, a chronological rolling analysis, validation, and a later winter holdout rather than randomly splitting adjacent hours.
4. **Missing-label care:** unknown future windows are not automatically made negative; positive forecast days, unknown rows, and unique events are distinguished.
5. **Compact model:** five inputs make the final model easy to explain and give a practical manual what-if demonstration.
6. **Source transparency:** original CPCB target values are preserved; the 2021 concern is labelled unresolved, not silently “fixed” with a proxy.
7. **Reproducibility effort:** notebooks, processed files, model metadata, small demo datasets, result tables and figure files exist in the repository.
8. **Negative/limited findings are visible:** the paper can state where the model fails to beat the simple threshold and where test uncertainty is wide.

## 10. Limitations and risks

- One city and a short winter sample, with 81 identified onsets across included winters. Counts are descriptive and depend on the onset definition.
- The 2025–26 retrospective evaluation has only 28 eligible onset days and is unusually high-risk (19/28 exact positives and 23/28 any-hour positives). Estimates and alert counts are unstable.
- At the unchanged cutoffs, the exact model caught 14/19 positive forecast days with 6 false alarms; AQI≥250 caught 13/19 with 6 false alarms. The any-hour model caught 16/23 with 4 false alarms; AQI≥250 caught 15/23 with 4 false alarms. These are small differences in a small sample, not evidence of reliable warning performance.
- Probabilities shift with test prevalence. Brier scores are worse than a constant predictor using the test prevalence, though better than the development-prevalence reference. Do not call the model reliably calibrated.
- Day-level bootstrap samples do not fully handle serial dependence; only a few winters are available, so uncertainty over future winters remains unknown.
- Model input reporting latency at 4 PM has not been validated. Historical availability does not prove the feature would be available in real time.
- Current models forecast threshold probabilities, not AQI numbers, pollutant concentrations, health outcomes, or GRAP actions.
- The city-level average hides neighborhood differences; station means have variable station/parameter coverage.
- The earlier 2021 target/proxy discrepancy remains unresolved. The current analysis uses CPCB values as supplied and includes winter 2020–21; it does not claim row-by-row independent verification or assert that the CPCB series is faulty.
- AQEWS/IITM/IMD already provide operational forecasts. This project must not claim it is the first, better, or an alternative warning service without comparable archived forecasts.
- Rain diagnostics are small-sample and post-hoc; oracle rain is future information unavailable at issue time.
- Cutoff values depend on a chosen 80%-capture rule and forecast-day counts, not independent events; do not call the 76% persistence share a robust event-capture rate.
- A frozen full-period model artifact was refit using winters through 2025–26. It must not be used to reproduce the 2025–26 test metrics. The app's retrospective replay uses expanding-window scores trained on earlier winters only; the manual what-if tab uses the later full-refit model.
- No live CPCB ingestion, automated monthly update, prediction archive, or continuous learning/retraining system is implemented.

## 11. Dashboard status

The Streamlit dashboard is in `app.py` and runs from the project root with `streamlit run app.py` when dependencies are installed. On 28 November 2026, it was launched locally with Python 3.10.11 and returned HTTP 200 on `127.0.0.1:8765`. This checked that the server starts and serves the app; it was not a visual browser review. It currently has:

- **Replay a winter day:** picks a historical 4 PM origin, shows the stored historical score where available, AQI before/after, the 301 threshold, forecast-window outcome, and weather snapshot.
- **Try sample inputs:** applies the frozen full-refit model to values manually entered by a user; this is a what-if calculation, not live CPCB data.
- **How to read this:** explains that the tool is experimental and not an official warning.

The beige/burgundy styling has subtle translucent/liquid surfaces. The chart shows observed post-origin AQI; it is not a forecast trajectory. A “no crossing” outcome is displayed only if all 48 future hours are present. The server launch check does not verify the layout at every screen size or the manually entered scenario results.

## 12. Research-paper and publication status

### Editorial decisions already discussed

- Abstract was rewritten to flow as one argument, state the question/results, and avoid overclaiming; the author said to lock it.
- Introduction plan: seasonal context → existing forecasting work → specific gap → research question; preserve citations and keep GRAP to one brief contextual sentence.
- The paper should sound confident but factual, keep the 2021 caveat brief, and avoid repetitive defensive disclaimers.
- Rainfall results were moved to a supplement in the editing plan; verify that this is implemented in the final manuscript/supplement.
- The paper should report model comparison and justify the compact logistic specification, explain baselines, and retain the weak/uncertain test results.
- Author details and ORCID were supplied for a manuscript title page.
- The user asked for India-based publication venues. **MAUSAM** (India Meteorological Department) was suggested as the first journal to examine; **VayuMandal** (Indian Meteorological Society) as another possibility. These are not yet a final venue decision or an acceptance guarantee. Check the current author instructions, indexing, fees, scope, and supervisor advice before submission.

### Paper files and finalization risk

The local `output/` folder contains two similar filenames:

- `Delhi_AQI_research_paper_final.docx`
- `Delhi_AQI_research_paper_final (1).docx`

There are also `output/pdf/` and `output/render_review/` folders. The current canonical manuscript has not been designated in this handoff, and both Word copies need to be compared before submission. Earlier review comments included restoring tables and headings, fixing reference placeholders and links, aligning text with values, and removing author notes; the exact present state of the latest DOCX was not inspected as part of this project-status audit.

Before submission, do one clean manuscript audit: figures/tables present and cited in order; text agrees with the saved final model results; every key data/source claim has a traceable primary reference; paper/supplement match; no draft notes remain; author affiliation/contact and declarations are correct; target journal formatting is applied. A live dashboard is not required to submit a retrospective paper.

## 13. Repository and current local state

At the 29 November 2026 final cleanup, Git shows local changes across the README, change log, dashboard, data notes, EDA plots, model artifacts, notebooks, processed data, paper figures, and result files. The two Word drafts in `output/` differ and have not been designated as the authoritative manuscript; keep them out of a GitHub update until the author chooses one. The root `MSO2057.acl` appears to be Office-generated personal data and is excluded from Git. Temporary render pages and PDFs under `tmp/` were removed. **Nothing was pushed to GitHub.** The author instructed that GitHub must not be updated without explicit permission.

`git diff --check` was rerun after the final documentation and notebook cleanup. Notebook JSON was parsed and saved outputs contain no error cells; the one empty trailing code cell was removed. The app had a local HTTP startup check. The app was not visually reviewed at multiple screen sizes.

## 14. Next steps in sensible order

1. Choose the one authoritative Word manuscript and make a matching final PDF.
2. Ask the supervisor/appropriate atmospheric-science mentor to review the scientific contribution, authorship, and target journal.
3. Close the primary-source and bibliography checks listed in Section 8; resolve or carefully caveat the 2021 August/monthly comparisons.
4. Keep `C=0.1` described as fixed and untuned; its rationale is not documented as a hyperparameter search.
5. Reconcile every table/figure/text statistic with the latest saved notebook outputs. Do not use the full-refit model to recreate holdout scores.
6. Reproduce the analysis from a clean clone or document any required files/steps that cannot be shared. Confirm whether any CPCB AQI data after September 2026 is available before updating the stated coverage end date.
7. Review the Streamlit interface in a browser at desktop and mobile widths before sharing it. Keep manual inputs visibly distinct from live forecasts; live data ingestion and continuous retraining are not built.
8. Only after review, select a journal and format the paper to that journal's current rules. Submit to one journal at a time.
9. Do not push code/data or paper files to GitHub unless the author explicitly asks.

## 15. Primary links recorded in the project

- CPCB National AQI technical report: https://cpcb.nic.in/displaypdf.php?id=bmF0aW9uYWwtYWlyLXF1YWxpdHktaW5kZXgvRklOQUwtUkVQT1JUX0FRSV8ucGRm
- CPCB Central Control Room portal: https://airquality.cpcb.gov.in/ccr/
- CPCB 20 Dec 2024 Delhi-NCR bulletin: https://cpcb.nic.in/uploads/AQM/AQ-NCR-20122024.pdf
- CPCB 20 Dec 2021 bulletin: https://cpcb.nic.in/displaypdf.php?id=RG93bmxvYWRzL0FRSV9CdWxsZXRpbl8yMDIxMTIyMC5wZGY%3D
- CPCB/CAQM annual comparison referenced in project notes: https://www.pib.gov.in/PressReleasePage.aspx?PRID=1991970&lang=2&reg=3
- CAQM current schedule/orders landing page: https://caqm.nic.in/landingpage/pages/home
- Project source-review note: `docs/CPCB_AQI_source_review.md`
- 2021 project note: `aqi_target/2021/README.md`
