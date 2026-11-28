# Project Change Log

## Current local refresh — 29 November 2026

- Included CPCB city AQI values as supplied for all years, including 2021; no 2021-specific mask, reconstruction, or winter exclusion remains in the current pipeline.
- Restarted and ran Notebooks 01, 02, and 03. The saved outputs show no cell errors. The pipeline regenerated the merged hourly data, EDA plots, daily 4 PM labels, onset list, model results, model artifacts, and dashboard replay data.
- Refreshed the current paper figures from the latest saved data and Notebook 03 outputs with `python src/build_paper_figures.py`.
- Corrected dashboard replay to use expanding-window predictions: every scored winter uses earlier winters only. Winter 2018 has no replay score because no earlier winter is available.
- Removed the relative-value plot's same-sample optimized cutoff curve. The plot now compares the existing fixed model cutoffs with the project AQI >=250 rule.
- Retained the existing logistic-regression setting `C=0.1` and alert cutoffs 0.3/0.4 without retuning. The notebooks do not search for the best C value. The 2025–26 results are retrospective because they had been viewed before this refresh.
- Started the Streamlit app locally and confirmed it returned HTTP 200. This verifies startup and response only; the interface was not visually reviewed at every screen size.
- Updated the README and project audit. Kept the two different Word drafts locally because neither has been identified as the authoritative manuscript. They are excluded from Git through `.gitignore` until selected.
- Removed the old `tmp/` render snapshots and scripts. Kept raw/source data and generated project outputs.

No commit or GitHub push has been made. Ask the author before any push.
