# Data refresh and full rerun checklist

**Refresh date:** 1 December 2026
**Published:** GitHub `main`, commit `6de60fb` (1 December 2026).

## Source and processed data

- [x] Rebuilt the CPCB city-level AQI series using the updated January–December 2021 workbooks.
- [x] Included January–September 2026 AQI workbooks, which the project author has verified.
- [x] Confirmed merged hourly coverage from 2018-01-01 00:00 to 2026-09-30 23:00: 76,680 timestamps, 76,101 non-missing AQI values.
- [x] Confirmed corrected 2021 has 8,749 known hourly AQI values; their mean is 207.07.

## Notebook rerun

- [x] Notebook 01: 6/6 code cells completed, no cell errors.
- [x] Notebook 02: 25/25 code cells completed, no cell errors.
- [x] Notebook 03: 23/23 code cells completed, no cell errors.
- [x] Corrected Notebook 03's cleaned-data input path to the full 2018–September 2026 series, then reran it in a fresh kernel.
- [x] Rebuilt EDA, daily forecast rows and labels, onsets, model comparisons, chronological predictions, frozen model artifacts, and dashboard replay data.
- [x] Updated frozen-model metadata to training winters 2018–2025 with existing cutoffs 0.3 and 0.4.
- [x] Current winter table has 962 origins across winter-start years 2018–2025 and 79 onsets.

## Current results checked

- [x] 562 known exact +48-hour outcomes were ≥301; 429 (76%) were already ≥301 at the 4 PM origin.
- [x] Starting below 301: 133/385 exact +48-hour outcomes were positive; 163/366 any-hour +48-hour outcomes were positive.
- [x] Chronological expanding-window exact +48-hour: 313 days, 94 positives, AP 0.706, AUC 0.834, Brier 0.151.
- [x] Chronological expanding-window any-hour +48-hour: 294 days, 116 positives, AP 0.735, AUC 0.784, Brier 0.186.
- [x] Held-out 2025–26: exact +48 h 19/28 positives, AP 0.75, AUC 0.61, Brier 0.287; any-hour +48 h 23/28, AP 0.92, AUC 0.67, Brier 0.238.
- [x] Existing cutoffs were not changed. At those cutoffs exact model and AQI ≥250 rule each caught 13/19 positive days (six false alarms); any-hour model caught 16/23 (two false alarms), rule 15/23 (four false alarms).
- [x] The 2025–26 outcomes were examined in earlier project analysis. The split is held out in the evaluation design, but it is not an unseen or prospective evaluation.
- [x] Rain diagnostic now has 960 usable origins; hourly replay has 37,152 rows through 31 March 2026.
- [x] Final figure-generation script ran successfully and produced the transition, alert-comparison, and decision-value figures.

## Still needed

- [ ] Reconcile the Word manuscript's tables, figures, and claims with the refreshed outputs; manuscript files were not modified.
- [ ] A source-level CPCB bulletin audit of every hourly observation was not performed. The 2026 source status here reflects the author's verification.
- [x] Published the audited changes to GitHub `main` as commit `6de60fb`.
