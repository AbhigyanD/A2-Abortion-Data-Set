# Zine Copy: Axis Titles, Captions, and Annotations

Use this text verbatim or adapt for your Canva zine layout. Page numbers refer to the 8-page folded zine structure (visualizations each span 2 pages = one spread).

---

## SPREAD A — FOR THE PROPOSITION  
*“Abortion in the United States has become much less common since its peak in the early 1980s.”*

### Main chart (line chart of U.S. abortion rate, 1973–2020)

| Element | Exact text |
|--------|------------|
| **Spread headline** | Abortion Has Become Far Less Common in the U.S. |
| **Subhead / deck** | National abortion rate per 1,000 women aged 15–44 (3-year average). |
| **X-axis title** | Year |
| **Y-axis title** | Abortion rate (per 1,000 women 15–44) |
| **Y-axis range** | 0 to 30 (or 0 to 35 if you want headroom). Tick marks: 0, 5, 10, 15, 20, 25, 30. |
| **Primary annotation (in chart body)** | **~51% decline** since early 1980s peak *(use exact % from `build_abortion_series.py` output)* |
| **Source line (below chart)** | Source: Guttmacher Institute, National and State Pregnancy Data (public use). |

### Optional callout / sidebar (if space)

- *“Rates have fallen steadily for decades, reflecting fewer unintended pregnancies and broader access to contraception.”*

---

## SPREAD B — AGAINST THE PROPOSITION  
*Same proposition, but framed as an access crisis.*

### Main chart (provider rate or access metric by state group, 2010–2020)

| Element | Exact text |
|--------|------------|
| **Spread headline** | Fewer Places to Get Care — Access Is Shrinking |
| **Subhead / deck** | Abortion providers per 100,000 women 15–44 in states with heavy TRAP laws vs. others. |
| **X-axis title** | Year |
| **Y-axis title** | Providers per 100,000 women 15–44 |
| **Time band label** | TRAP law surge (2011–2016) — use a light red/maroon shaded band behind the lines. |
| **Primary annotation (in chart)** | **58% fewer providers** in high-restriction states since 2010 |
| **Secondary annotation** | Out-of-state travel **+21%** in same period |
| **Source line** | Source: Guttmacher Institute (provider data); state policy coding from [your group’s source]. |

### Optional callout

- *“Rates fell in part because clinics closed. The same laws that cut the number of providers also pushed more patients across state lines.”*

---

## BACK PAGE — Design rationale headings (for your bullet list)

Use these as section headers above your 3–5 design decisions per visualization:

- **Visualization A (FOR):** “Design decisions — arguing the proposition is true”
- **Visualization B (AGAINST):** “Design decisions — arguing the proposition is not the full story”

Then paste your scored bullets (decision → score -2 to +2 → rationale) under each.

---

## One-line captions for the zine index / contents (if needed)

- **Spread A:** “U.S. abortion rate, 1973–2020 (smoothed). A long-term decline supports the view that abortion has become much less common.”
- **Spread B:** “Provider density and out-of-state travel, 2010–2020. Shrinking access in restrictive states tells a different story than rate alone.

**Tableau / Excel steps** for building the FOR chart (series + rolling average) are in **TABLEAU_EXCEL_STEPS.md**. Run `python build_abortion_series.py` to generate `us_abortion_rate_for_chart.csv`.”
