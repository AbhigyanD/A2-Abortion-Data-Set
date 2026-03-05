#!/usr/bin/env python3
"""
Build U.S. abortion rate series and 3-year rolling average for Assignment 2 zine.
Outputs CSVs for Excel/Tableau and prints summary stats for annotations.

Usage:
  python build_abortion_series.py

Input:  NationalAndStatePregnancy_PublicUse.csv (same directory)
Output: us_abortion_rate_series.csv, us_abortion_rate_for_chart.csv
"""

import csv
from pathlib import Path

DATA_FILE = Path(__file__).parent / "NationalAndStatePregnancy_PublicUse.csv"
OUT_SERIES = Path(__file__).parent / "us_abortion_rate_series.csv"
OUT_CHART = Path(__file__).parent / "us_abortion_rate_for_chart.csv"


def load_us_series():
    """Load US rows: year, abortionratetotal. Return list of (year, rate)."""
    rows = []
    with open(DATA_FILE, newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        for row in r:
            if row.get("state") != "US":
                continue
            year = int(row["year"])
            try:
                rate = float(row["abortionratetotal"])
            except (ValueError, KeyError):
                continue
            rows.append((year, rate))
    rows.sort(key=lambda x: x[0])
    return rows


def rolling_avg_3(rows):
    """3-year centered rolling average. Edges use 2-year (first/last year)."""
    n = len(rows)
    out = []
    for i, (year, rate) in enumerate(rows):
        if i == 0:
            # first year: average of year 0 and 1
            r = (rows[0][1] + rows[1][1]) / 2
        elif i == n - 1:
            # last year: average of last two
            r = (rows[n - 2][1] + rows[n - 1][1]) / 2
        else:
            r = (rows[i - 1][1] + rows[i][1] + rows[i + 1][1]) / 3
        out.append((year, round(r, 2)))
    return out


def main():
    rows = load_us_series()
    if not rows:
        print("No US rows found. Check CSV path and 'state' column.")
        return

    smoothed = rolling_avg_3(rows)

    # Summary stats for annotations (use smoothed for "peak" and decline)
    rates = [r for _, r in smoothed]
    peak_rate = max(rates)
    peak_idx = rates.index(peak_rate)
    peak_year = smoothed[peak_idx][0]
    latest = smoothed[-1]
    latest_year, latest_rate = latest[0], latest[1]
    pct_decline = round((1 - latest_rate / peak_rate) * 100) if peak_rate else 0

    # Full series CSV: year, raw rate, 3-year average (for Excel/Tableau flexibility)
    with open(OUT_SERIES, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["year", "abortionratetotal", "abortion_rate_3yr_avg"])
        for (y, raw), (_, avg) in zip(rows, smoothed):
            w.writerow([y, raw, avg])

    # Chart-ready CSV: only year and smoothed rate (for a simple line chart)
    with open(OUT_CHART, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["year", "abortion_rate_3yr_avg"])
        for y, avg in smoothed:
            w.writerow([y, avg])

    print("Output files written:")
    print(f"  {OUT_SERIES}")
    print(f"  {OUT_CHART}")
    print()
    print("Summary (for annotations):")
    print(f"  Peak: {peak_rate} per 1,000 in {peak_year} (3-yr avg)")
    print(f"  Latest: {latest_rate} per 1,000 in {latest_year}")
    print(f"  Decline: ~{pct_decline}% since peak")
    print()
    print("Suggested annotation text: \"~{0}% decline since early 1980s peak\"".format(pct_decline))


if __name__ == "__main__":
    main()
