# A2 – Abortion Data Zine

This repository contains our group’s work for **CSC316 Assignment 2: Critical Data Zine**, using the **Guttmacher Institute abortion dataset** (`NationalAndStatePregnancy_PublicUse.csv`). We designed two opposing visualizations around a single proposition and packaged them into a zine.

## Proposition

> **"Abortion in the United States has become much less common since its peak in the early 1980s."**

- **Visualization A (FOR)** argues that this statement is true, emphasizing a long-term national decline in abortion rates.
- **Visualization B (AGAINST)** contests the comfort of that story by reframing around access, state-level divergence, and a recent reversal.

## Files

- `NationalAndStatePregnancy_PublicUse.csv` – Public-use Guttmacher dataset with national and state-level pregnancy, birth, and abortion indicators.
- `viz_a_for.html` – D3-based visualization arguing **for** the proposition (national abortion rate over time, editorial/newspaper style).
- `viz_b_against.html` – D3-based visualization arguing **against** the proposition (state-level lines, dark urgent look, highlighting restrictions and reversal).
- `zine_copy_axis_captions_annotations.md` – Exact text for zine spreads: headlines, axis titles, captions, annotations, and one-line descriptions.
- `NEXT_STEPS.md` – Internal checklist describing what’s implemented and how it maps to assignment requirements.
- `design_rationale_reflection.docx` – Write-up containing our design decisions (with earnest/deceptive scores) and final reflection on ethical visualization.

## How to view the visualizations

1. From this folder, open **`viz_a_for.html`** in a modern browser (Chrome, Firefox, Safari).  
   - This shows the national abortion rate line chart (3-year smoothed), political administration shading, and the headline/annotation used in the FOR spread.
2. Open **`viz_b_against.html`** in a browser.  
   - This shows state-level abortion rate lines (TX/MS/OH vs IL/CA/NY) plus a national reference line and callouts used in the AGAINST spread.

You can take high-resolution screenshots or print-to-PDF from the browser to drop these visuals into the Canva zine template.

## How this supports the assignment

- Both visualizations are derived from the **same underlying dataset/topic** (U.S. abortion data) but use different **data slices, time windows, and visual framings** to argue opposite sides of the proposition.
- For each visualization, we identify 3–5 key design choices, score them on the **-2 (deceptive) to +2 (earnest)** scale, and justify how they shape the reader’s interpretation.
- The **zine** assembles: the proposition, both visualizations, the scored design decisions, and a 2–3 paragraph reflection on ethical analysis and visualization.

## Reproducibility / tooling

- No special build steps are required. Open the HTML files directly in a browser to view the visualizations.
- All data needed for the assignment is contained in `NationalAndStatePregnancy_PublicUse.csv`; the HTML files embed the small derived series they use.

