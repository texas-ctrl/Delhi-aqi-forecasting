# 2021 CPCB AQI source note

## Current analysis choice

The notebooks use the CPCB city-level hourly AQI values as supplied for every included year, including January–December 2021. There is no 2021 review-status field, no EDA mask, and no exclusion of winter 2020–21. The winter-start year 2020 belongs to the main development/training set. No values are reconstructed from station PM readings.

An earlier exploratory comparison used a six-station PM-derived AQI proxy and found different patterns across portions of 2021. That comparison is not an independent validation of the city-level CPCB series and does not demonstrate that the CPCB file is wrong. It is not used to alter, flag, or exclude any target row. The CPCB city series remains the target because that is the source selected for the project.

The project has not conducted a row-by-row audit of every 2021 hour against CPCB bulletins. The specific August value below was not independently confirmed in the source review. Do not describe the full 2021 series as externally verified; equally, do not describe it as faulty based on the PM proxy.

## Bulletin links retained for provenance

- CPCB, 20 August 2021: https://cpcb.nic.in/displaypdf.php?id=RG93bmxvYWRzL0FRSV9CdWxsZXRpbl8yMDIxMDgyMC5wZGY%3D
- CPCB, 20 December 2021: https://cpcb.nic.in/displaypdf.php?id=RG93bmxvYWRzL0FRSV9CdWxsZXRpbl8yMDIxMTIyMC5wZGY%3D
- CAQM annual/monthly comparison: https://www.pib.gov.in/PressReleasePage.aspx?PRID=1991970&lang=2&reg=3

These links provide source context, not a complete 2021 validation.
