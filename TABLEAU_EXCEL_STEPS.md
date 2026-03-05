# Tableau / Excel steps (Spread A — FOR the proposition)

Use the CSV produced by `build_abortion_series.py`: **us_abortion_rate_for_chart.csv** (columns: `year`, `abortion_rate_3yr_avg`).

## Excel

1. **Open** `us_abortion_rate_for_chart.csv` in Excel.
2. **Select** the two columns (year and abortion_rate_3yr_avg).
3. **Insert → Charts → Line chart** (line with markers or smooth line).
4. **Chart title:** Abortion Has Become Far Less Common in the U.S.
5. **Axis titles:** Horizontal: Year | Vertical: Abortion rate (per 1,000 women 15–44)
6. **Y-axis:** Right-click vertical axis → Format Axis → set **Minimum** = 0, **Maximum** = 30 (or 35). Set **Major unit** = 5.
7. **Add annotation:** Insert → Text box; place near the right side of the line and type e.g. "~51% decline since early 1980s peak" (use the exact % from the Python script output).
8. **Optional:** Add a footnote: "Source: Guttmacher Institute, National and State Pregnancy Data (public use)."

## Tableau

1. **Connect** to `us_abortion_rate_for_chart.csv` (or `us_abortion_rate_series.csv` if you want raw + smoothed).
2. **Columns:** drag `year` (as continuous for a continuous line).
3. **Rows:** drag `abortion_rate_3yr_avg`; ensure it's a continuous measure.
4. **Mark type:** Line.
5. **Axis titles:** Double-click axis labels — horizontal: "Year"; vertical: "Abortion rate (per 1,000 women 15–44)".
6. **Y-axis scale:** Right-click vertical axis → Edit Axis → set **Fixed** range 0 to 30 (or 35), tick marks every 5.
7. **Caption / annotation:** Add a text object: "~51% decline since early 1980s peak" and "Source: Guttmacher Institute…"
8. **Export** the view as image or PDF for the zine.

## Building the 3-year average in Excel (no Python)

1. Open **NationalAndStatePregnancy_PublicUse.csv**.
2. **Filter** the `state` column to **US** only.
3. **Sort** by `year` ascending.
4. **New column** for 3-year average (assuming `year` in A, `abortionratetotal` in the column for that field):
   - Row 2 (first year): `=(C2+C3)/2`
   - Middle rows: `=AVERAGE(C1:C3)` and fill down (adjust column letter for your abortion rate column).
   - Last row: average of last two years.
   - Or use `=AVERAGE(OFFSET(C2,-1,0,3,1))` for row 2 and handle first/last rows manually.
5. Chart **year** vs the new 3-year average column for the FOR visualization.
