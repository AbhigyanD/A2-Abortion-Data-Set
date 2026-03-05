# Assignment 2 — What’s Done & What’s Next

## What you have now

| Item | Location |
|------|----------|
| **Viz A (FOR)** | `viz_a_for.html` — open in a browser to view |
| **Viz B (AGAINST)** | `viz_b_against.html` — open in a browser to view |
| **Proposition** | Implicit: *“America’s abortion rate has fallen by more than half since its peak”* (Viz A argues yes; Viz B argues the decline reversed and restrictions explain it) |
| **Copy / axis text** | `zine_copy_axis_captions_annotations.md` |
| **Data / charts** | `build_abortion_series.py`, `us_abortion_rate_for_chart.csv`, `us_abortion_rate_series.csv` |
| **Tableau/Excel** | `TABLEAU_EXCEL_STEPS.md` |

---

## What you still need to do (for the assignment)

### 1. State the proposition explicitly
- Add one clear sentence at the top of the zine (or on the first spread):  
  **“Abortion in the United States has become much less common since its peak in the early 1980s.”**  
  (Or use the Viz A headline as the proposition if you prefer.)

### 2. Write design rationale (3–5 decisions per viz, with scores)
For **each** visualization, list 3–5 design decisions. For each:
- **Score** from -2 (deceptive) to +2 (earnest). Use 0.5 steps if needed.
- **Explain** in a couple of sentences: what you did, why it helps that side, alternatives you considered.

**Viz A (FOR) — example bullets**
- 3-year rolling average → smooths plateaus; makes “steady decline” dominant (e.g. **-1**).
- Y-axis 0–32 → full scale, no truncation (**+2**).
- Presidential admin bands (blue/red) → “decline under both parties” (**+0.5** or **-0.5** depending on how you frame it).
- End at 2017 → avoids showing 2017–2020 uptick (**-1.5**).
- Green palette + “historic low” callout → calm, progress framing (**+0.5**).

**Viz B (AGAINST) — example bullets**
- Focus on 2008–2020 and state-level lines → reframes from “national decline” to “reversal + access” (**-1.5**).
- Y-axis ~6–38 → zoomed to state variation, not full 0–30 scale (**-1**).
- 2017 vertical “Rates reverse” + stat callouts (+7.4%, +17%, −31%) → emphasizes recent rise (**-0.5**).
- HB2 / TX marker → ties drop to policy (**+1**).
- Dark theme + red accent → urgency (**-1**).

(Adjust wording and scores to match what you actually did and how you want to defend it.)

### 3. Final reflection (2–3 paragraphs)
- Put this on the **back page** of the zine (per assignment).
- Topics: what was easy/hard, what surprised you, how you define “ethical analysis and visualization,” and where you draw the line between acceptable persuasion vs misleading.

You can adapt the reflection draft in the first conversation or in `zine_copy_axis_captions_annotations.md` if we added one there.

### 4. Zine layout in Canva
- Use the [Canva template](https://www.canva.com/...) from the assignment (or get permission to deviate).
- **Spread 1 (2 pages):** Proposition + Viz A (FOR). Export or screenshot the chart from `viz_a_for.html` (e.g. right-click the card → copy, or browser “Save as PDF” / screenshot).
- **Spread 2 (2 pages):** Viz B (AGAINST), same idea.
- **Other pages:** Design rationale bullets for Viz A, then for Viz B.
- **Back page:** Final reflection.
- Follow the 8-page fold structure (upside-down top half, etc.) so it prints and folds correctly.

### 5. Submit
- **PDF of the zine** (all 8 pages, correct order for the template).
- **PDF of the reflection** if your course asks for it separately.
- Upload to MarkUs as required.

---

## Optional: Align Viz A with your CSV

- The HTML uses **1973–2017** and hardcoded numbers. Your `NationalAndStatePregnancy_PublicUse.csv` has **US** through **2020**.
- If you want Viz A to match the CSV exactly:
  - Run `python build_abortion_series.py` and use `us_abortion_rate_for_chart.csv` for the line (or extend the `raw` array in `viz_a_for.html` to 2020 and change the x-domain to `[1973, 2020]`).
  - Updating to 2020 would show the small post-2017 rise; keeping 2017 is a **design choice** (stops at “historic low”) that you should mention in your rationale (e.g. “We ended the series at 2017 to emphasize the long-term decline; including 2018–2020 would show a slight national rise.”).

---

## Quick reference

- **View Viz A:** open `viz_a_for.html` in Chrome/Firefox/Safari.
- **View Viz B:** open `viz_b_against.html` in the same way.
- **Regenerate data:** `python build_abortion_series.py`
- **Copy for zine:** `zine_copy_axis_captions_annotations.md` + this file for next steps.
