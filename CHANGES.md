# Project Change Log

## 2021 correction and 2026-inclusive rerun — 1 December 2026

- Rebuilt the city-level CPCB hourly AQI target from the updated January–December 2021 workbooks and included the January–September 2026 workbooks verified by the project author.
- Processed hourly file now covers 2018-01-01 00:00 through 2026-09-30 23:00 (76,680 timestamps, 76,101 known AQI values). Corrected 2021 has 8,749 known hourly AQI values; their mean is 207.07.
- Reran Notebook 01 (6/6 code cells), Notebook 02 (25/25), and Notebook 03 (23/23) in fresh kernels. No cell errors were reported.
- Rebuilt EDA plots, winter labels and onsets, model comparisons, chronological results, frozen model and metadata, decision-value outputs, and dashboard replay files.
- Fixed Notebook 03's stale cleaned-data path so its rainfall diagnostic and hourly replay read the full 2018–September 2026 series. Re-ran Notebook 03 after the fix; all 23 code cells completed without errors.
- The refreshed rainfall diagnostic has 960 usable forecast origins. Dashboard replay export has 962 daily origins and 37,152 hourly rows through 31 March 2026.
- Removed three unreferenced derived CSVs (old 2018–2025 aggregates and an old Anand Vihar merge), a duplicate figure, and empty intermediate render directories. Retained raw sources, proxy/reconstruction materials, paper drafts, and paper assets.
- Current analysis includes winter-start years 2018–2025, 962 forecast origins, and 79 onsets. The existing model cutoffs were kept at 0.3 and 0.4.
- Updated the README, status audit, refresh checklist, source review, and figure-generation guidance to reflect the full current data scope and the 2025–26 held-out winter metrics.
- The 2025–26 outcomes were examined in earlier project analysis. Reports should not present this split as unseen or prospective.
- Manuscript drafts in `output/` were not changed; reconcile them with the current notebook outputs before submission.
- No Git commit or GitHub push was made.
