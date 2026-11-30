# CPCB and CAQM AQI source review

**Reviewed:** 8 November 2026
**Purpose:** Source notes for the Delhi AQI forecasting manuscript. This checks CPCB's National AQI technical report, the public CCR portal and selected CPCB daily bulletins. It is not a row-by-row audit of every hourly observation in the project files.

> **Data update (30 November 2026):** The author replaced the 2021 January–December city-level workbooks and verified the January–September 2026 workbooks. Both are included in the current analysis. This source review has not independently checked every updated 2021 or 2026 hourly value against bulletins; verification status for 2026 is based on the author's confirmation.

## Main finding

The supplied `FINAL-REPORT_AQI_.pdf` is CPCB's 2014–15 technical report establishing the National Air Quality Index (NAQI). It is an official and useful source for the national AQI design and pollutant breakpoints. It is not a current GRAP order and it does not, by itself, prove how every historical hourly value in the CCR repository was produced.

The paper should keep three things distinct:

1. **National AQI rules:** the CPCB technical method and its six public categories.
2. **The particular CCR series used as the project target:** the repository's Delhi AQI value at a timestamp.
3. **GRAP actions:** CAQM's current stage schedule and separate orders that activate or revoke actions.

## What CPCB's National AQI technical report says

The 58-page report (Control of Urban Pollution Series CUPS/82/2014–15) describes an AQI made from pollutant sub-indices. Each available pollutant is converted to an index using CPCB's piecewise linear breakpoint method; the highest pollutant sub-index determines the overall AQI. The report's example formula also says to subtract one from the lower AQI breakpoint when that lower index is above 50. This is why the calculation is not simply a direct rescaling of a pollutant concentration.

The report's minimum data rules are important for understanding missing values:

- Overall AQI requires at least three pollutant sub-indices, including PM2.5 or PM10.
- At least 16 hours of valid observations are required for a pollutant sub-index.
- The national framework uses 24-hour averaging for PM10, PM2.5, NO2, SO2, NH3 and Pb, and 8-hour averaging for CO and O3.
- The AQI is the maximum valid pollutant sub-index; a missing pollutant does not automatically make the overall AQI unavailable if the minimum requirements are met.

The 2014–15 report gives the following concentration breakpoints. Units are µg/m³ except CO, which is mg/m³. Values are the CPCB report's band endpoints; the asterisk is CPCB's footnote.

The CPCB pages located for this review continue to show these six AQI bands, and the current AQI interface links to the same 2014–15 technical report. I did not find a later CPCB notification revising the national AQI breakpoint table. The report says CPCB *may consider* reviewing breakpoints every three years; that sentence is a recommendation, not evidence that a review occurred or that the values automatically expire after three years. Cite the report as the technical basis and state the review date, rather than calling the 2014 report a newly issued guideline.

| AQI category | AQI | PM10 24 h | PM2.5 24 h | NO2 24 h | O3 8 h | CO 8 h | SO2 24 h | NH3 24 h | Pb 24 h |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Good | 0–50 | 0–50 | 0–30 | 0–40 | 0–50 | 0–1.0 | 0–40 | 0–200 | 0–0.5 |
| Satisfactory | 51–100 | 51–100 | 31–60 | 41–80 | 51–100 | 1.1–2.0 | 41–80 | 201–400 | **0.6–1.0** |
| Moderate | 101–200 | 101–250 | 61–90 | 81–180 | 101–168 | 2.1–10 | 81–380 | 401–800 | 1.1–2.0 |
| Poor | 201–300 | 251–350 | 91–120 | 181–280 | 169–208 | 10.1–17 | 381–800 | 801–1200 | 2.1–3.0 |
| Very Poor | 301–400 | 351–430 | 121–250 | 281–400 | 209–748* | 17.1–34 | 801–1600 | 1201–1800 | 3.1–3.5 |
| Severe | 401–500 | 430+ | 250+ | 400+ | 748+* | 34+ | 1600+ | 1800+ | 3.5+ |

**Correction to the pasted table:** CPCB's Table 3.11 gives Pb in the Satisfactory band as **0.6–1.0 µg/m³**, not 0.5–1.0. CPCB's separate threshold table lists the corresponding Pb breakpoints as 0.5 for Good and 1.0 for Satisfactory; Table 3.11 makes the rounded band interval explicit. Also preserve the decimal breakpoints printed by CPCB (for example, CO 10.1 and 17.1; NH3 1201; Pb 3.1). The AQI category names should match the specific source being quoted; CPCB's 2014–15 report uses “Moderate,” while later pages may render “Moderately polluted.”

The report's health descriptions are qualitative. For Very Poor (301–400), CPCB says prolonged exposure may cause respiratory illness, with stronger effects for people with lung or heart disease. Severe (401–500) has a distinct and more serious health description. Do not turn these statements into a medical risk estimate for individual readers.

## What CPCB's public pages add

The current CPCB Central Control Room (CCR) page states that the portal's data come from different contributing agencies and asks users to acknowledge them. It also says that the Delhi-NCR city value is an average across multiple monitoring locations, adopted for simplicity, and explicitly warns that averaging is not scientifically sound because conditions vary by location. That warning should be acknowledged when the paper uses a city-level value.

The CPCB portal exposes different AQI views. Its current Delhi-NCR AQI page labels one view as based on PM10 and PM2.5. This differs in scope from the eight-pollutant national AQI method in the 2014–15 report. The paper therefore must name the exact historical repository endpoint/export used, describe what that series represents, and avoid claiming that every historical CCR hourly row is an eight-pollutant national AQI unless the file documentation confirms it. The forecasting target remains the recorded CCR value; no AQI should be recomputed from the six-station predictors and presented as the official target.

## CPCB bulletin checks relevant to this study

### 20 December 2024: a direct 4 PM reference point

CPCB's Delhi-NCR bulletin for 20 December 2024 labels its AQI as the **average of the past 24 hours at 4 PM**. It reports Delhi AQI **429 (Severe)** and says data were available for **36 Delhi stations** that day. The same bulletin compares 2023 (AQI 285) and 2022 (AQI 366), with 36 and 37 Delhi stations respectively. This supports using the 301 threshold and documents the bulletin's timestamp convention.

That bulletin also gives a separate “Daily Average of Particulates” for **06:00 on 19 December to 06:00 on 20 December**: PM2.5 **337 µg/m³** and PM10 **489 µg/m³**. This is a different time window from the AQI value labelled at 4 PM. Do not compare 429 with those pollutant concentrations as if they were calculated from the same exact 24-hour interval. The bulletin also lists a next-three-day IITM category forecast (Very Poor, Severe, Very Poor); one bulletin is an example, not a performance evaluation.

### November 2021: official daily values and changing coverage

Selected CPCB Delhi-NCR bulletins report:

| Bulletin date | Delhi AQI | Category | Delhi stations reported |
|---|---:|---|---:|
| 1 Nov 2021 | 281 | Poor | 37 |
| 10 Nov 2021 | 372 | Very Poor | 35 |
| 11 Nov 2021 | 411 | Severe | 36 |
| 12 Nov 2021 | 471 | Severe | 36 |

These bulletins confirm that CPCB's published values cross category thresholds and that station availability can vary day to day. They did not validate the January–September values in the pre-correction 2021 workbook. The author has since replaced the 2021 workbook set, but this review has not checked each updated hourly value against bulletins. I did not verify the specific 20 August 2021 bulletin/value cited in older project notes from an accessible CPCB bulletin during this review. Do not repeat that date/value as externally confirmed until the exact CPCB PDF is located and checked.

## Current GRAP context as checked on 8 November 2026

CAQM's website lists a revised NCR GRAP schedule dated September 2026. The current stage bands continue to distinguish the response levels as follows:

| Stage | AQI band | Category label |
|---|---:|---|
| I | 201–300 | Poor |
| II | 301–400 | Very Poor |
| III | 401–450 | Severe |
| IV | above 450 | Severe+ |

The paper's target AQI ≥301 spans Stage II and the more severe categories. A threshold prediction is not a direct prediction of whether CAQM will invoke a stage: CAQM reviews conditions and issues orders to invoke or revoke actions. The 2026 revision changed the actions and implementation details, so the paper should cite the current schedule and date, not describe the December 2024 version as the current one.

## Consequences for the research paper

1. Describe 301 as **“Very Poor or worse”**; AQI ≥301 includes AQI values in the Severe category too.
2. Use the refreshed local counts only with their correct labels: 114/357 (31.9%) known exact +48-hour forecasts starting below 301 are positive; 140/338 (41.4%) known any-hour forecasts are positive. In the state table, 359/473 (75.9%) high +48-hour endpoints were already high at 4 PM. These are forecast-day counts, not unique events.
3. Say the 4 PM target is a **time-stamped CCR AQI record**. CPCB bulletins call their daily AQI an average over the previous 24 hours at 4 PM; do not call it an instantaneous reading.
4. Explain the city-average and source-agency caveats from the CCR portal. Do not claim the six-monitor average independently reproduces the official city AQI.
5. The current project includes corrected 2021 data in winter 2020–21 and uses CPCB city AQI values as supplied. The earlier six-station PM proxy comparison is not an independent validation and is not used to reconstruct the official target. Inclusion does not mean each hourly CPCB value was independently checked against a bulletin.
6. The refreshed notebooks use 962 4 PM winter origins in winter-start years 2018–2025, with 385 known exact +48-hour forecasts starting below 301 (133 positive), 366 known any-hour +48-hour forecasts (163 positive), and 79 distinct threshold onsets. These are local notebook results, not counts independently verified by this source review. The post-hoc clearance task uses its own eligible-row denominator. The author-verified 2026 workbooks are included in the 2025–26 held-out winter evaluation; the results were examined in earlier project analysis and should not be called unseen or prospective.
7. A complete validation of all years would require matching each project date to the correct CPCB bulletin and accounting for station availability, timestamp, city aggregation and missing-data rules. This review spot-checks selected official bulletins; it does not claim that full audit is complete.

## Primary sources

- CPCB, *National Air Quality Index* (2014–15 technical report): https://cpcb.nic.in/displaypdf.php?id=bmF0aW9uYWwtYWlyLXF1YWxpdHktaW5kZXgvRklOQUwtUkVQT1JUX0FRSV8ucGRm
- CPCB, *AQI Bulletin September 2016*, calculation and running-average rules: https://cpcb.nic.in/displaypdf.php?id=bWFudWFsLW1vbml0b3JpbmcvQVFJX05BTVBfUmVwX1NlcHRlbWJlcjIwMTYucGRm
- CPCB, Central Control Room for Air Quality Management (portal, data/aggregation notices): https://airquality.cpcb.gov.in/ccr/
- CPCB, current Delhi-NCR AQI view: https://airquality.cpcb.gov.in/AQI_NCR/
- CPCB, *Air Quality Status for Delhi & NCR*, 20 December 2024: https://cpcb.nic.in/uploads/AQM/AQ-NCR-20122024.pdf
- CPCB, *Air Quality Status for Delhi & NCR*, 1 November 2021: https://cpcb.nic.in/uploads/AQM/AQ-NCR-01112021.pdf
- CPCB, *Air Quality Status for Delhi & NCR*, 10 November 2021: https://cpcb.nic.in/uploads/AQM/AQ-NCR-10112021.pdf
- CPCB, *Air Quality Status for Delhi & NCR*, 11 November 2021: https://cpcb.nic.in/uploads/AQM/AQ-NCR-11112021.pdf
- CPCB, *Air Quality Status for Delhi & NCR*, 12 November 2021: https://cpcb.nic.in/uploads/AQM/AQ-NCR-12112021.pdf
- CAQM, current GRAP schedule and orders (site lists September 2026 revised schedule): https://caqm.nic.in/landingpage/pages/home
- CAQM, order invoking Stage II on 19 October 2025, explicitly identifying AQI 301–400: https://caqm.nic.in/WriteReadData/LINKS/Invocation%20of%20GRAP%20order-%20Stage-%20II%20191020257fe54de8-42f2-456b-b1b7-75ec39e2bb14.pdf
- CAQM, order revoking Stage II on 18 February 2026: https://caqm.nic.in/WriteReadData/LINKS/GRAP%20Order%20dated%2018022026692f79de-066f-4e14-9336-11690157a560.pdf
