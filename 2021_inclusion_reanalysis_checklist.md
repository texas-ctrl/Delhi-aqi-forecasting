# 2021 Inclusion and Full Re-run Checklist

**Completed:** 29 November 2026
**Scope:** Include the CPCB city-level AQI values as supplied, remove year-based 2021 exclusions, rerun the notebooks and refresh the findings. No GitHub push was made.

## Notebook and data changes

- [x] Notebook 01 no longer creates the 2021 review-status field. It retains the CPCB city AQI values as supplied; no station-PM proxy replaces or edits the target.
- [x] Notebook 02 no longer masks 2021 AQI values or drops winter 2020–21. Its winter-start list is 2018–2025.
- [x] Notebook 03 includes winter-start years 2018–2023 in development/training, including winter 2020–21; it uses 2024–25 for validation and 2025–26 for retrospective evaluation.
- [x] Checked notebook source for year-based 2021 filters/exclusions. The training lists include winter-start year 2020; no 2021 review mask or exclusion remains.
- [x] The original CPCB target source files were not edited to make the inclusion change.

## Execution and regenerated artifacts

- [x] Ran Notebook 01, then Notebook 02, then Notebook 03 in fresh kernels from the `notebooks/` working directory.
- [x] Confirmed all non-empty code cells ran and the saved notebooks contain zero error outputs:
  - Notebook 01: 6 code cells run; 0 errors.
  - Notebook 02: 25 code cells run; 0 errors.
  - Notebook 03: 23 non-empty code cells run; 0 errors.
- [x] Regenerated the merged and cleaned hourly CSVs, daily forecast labels, onset list, EDA plots, evaluation outputs, frozen model artifacts, and dashboard replay CSVs.
- [x] Confirmed the merged hourly file has 76,680 rows and no `AQI_review_status` column.
- [x] Confirmed the daily winter table has 962 rows for winter-start years 2018–2025; both winter-start years 2020 and 2021 are present with 120 rows each.
- [x] Confirmed 81 onset timestamps, 382 known exact +48 h onset outcomes, 363 known any-hour +48 h outcomes, 962 daily dashboard rows, and 37,152 hourly dashboard rows.

## Refreshed evaluation findings

- [x] Updated the saved evaluations with winter 2020–21 included. In leave-one-winter-out evaluation across 2018–2024, compact logistic regression scored exact +48 h AP/AUC/Brier **0.69/0.81/0.162** and any-hour +48 h **0.75/0.78/0.188**.
- [x] Recomputed the 2025–26 retrospective evaluation using the unchanged model specification and alert cutoffs. Exact +48 h: **19/28** positive days, AP **0.75**, AUC **0.60**, Brier **0.280**; at cutoff 0.3, **14/19** positives caught and **6** false alarms. AQI ≥250 caught **13/19** with **6** false alarms.
- [x] Any-hour +48 h: **23/28** positive days, AP **0.92**, AUC **0.67**, Brier **0.232**; at cutoff 0.4, **16/23** positives caught and **4** false alarms. AQI ≥250 caught **15/23** with **4** false alarms.
- [x] Kept the existing 0.3 and 0.4 cutoffs fixed; they were not retuned using the refreshed 2025–26 evaluation.
- [x] Described 2025–26 as a **retrospective evaluation**, because its results had already been seen in prior work. The frozen model file is refit on all available winters, including 2025–26, and must not be used to reproduce holdout metrics.

## Findings and final consistency checks

- [x] Updated the README, the 2021 source-use note, CPCB source-review consequences, and the project handoff report with the current source-use decision and recomputed results.
- [x] Corrected stale handoff-report numbers for onset counts, cross-winter scores, and holdout alert comparisons.
- [x] Corrected Notebook 03’s outdated “sealed test” heading to “retrospective evaluation.”
- [x] Checked saved notebook execution records, regenerated CSV row counts, and searched the notebooks for 2021 masking/exclusion logic.
- [x] Confirmed nothing was pushed to GitHub.

## Interpretation note

The analysis now consistently treats the CPCB city AQI series as supplied, includes 2021 in the relevant winter samples, and does not label 2021 records faulty. The earlier station-PM comparison is not an independent row-by-row validation of the CPCB target. The 2025–26 figures are retrospective and small-sample; they do not establish an operational warning service.

The Word manuscript copies were not edited in this task. Update their tables and text from these refreshed outputs before treating either copy as final.

## Follow-up leakage audit

- [x] Replaced dashboard replay scoring with expanding-window predictions trained only on winters before the selected winter; the first winter is left without a score.
- [x] Removed the REV line that selected its best cutoff on the same evaluation predictions. The chart and table now show only the fixed model cutoff and AQI ≥250 rule.
- [x] Clarified that leave-one-winter-out comparisons are transfer diagnostics, while expanding-window scores better represent a forward-in-time simulation.
- [x] Reran Notebook 03; checked saved cell errors, the replay-score counts, and the REV table columns.
- [x] Verified the rainfall cell currently has 958 usable rows and corrected its stale markdown count.
- [x] Kept `C=0.1` and alert cutoffs 0.3/0.4 unchanged; their selection rationale remains a later documentation question.

## Final repository readiness pass — 29 November 2026

- [x] Removed the stale historical appendices from the README that contradicted the current 2021-inclusion analysis and newer results.
- [x] Replaced the change log with a concise statement of the current local refresh; detailed audit notes remain in `PROJECT_FULL_STATUS_AND_AUDIT.md`.
- [x] Added ignore rules for temporary render files, local manuscript drafts, the Office autocorrect file, and Word lock files. The two distinct manuscript drafts remain preserved locally and will not be part of a push unless explicitly selected.
- [x] Removed the old `tmp/` folder after checking it contained only render snapshots, preview PDFs/images, and one-off inspection scripts. Removed empty output subfolders and a stale Word lock file if present.
- [x] Regenerated and visually checked the three paper figures against the current saved outputs.
- [x] No GitHub push or commit was made.

The notebooks and dashboard were run in this refresh, but the dashboard has only received an HTTP startup check; a responsive visual review is still open. The manuscript drafts also remain unreviewed and differ from each other.
