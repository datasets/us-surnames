"""Build the list of US surnames held by at least 92 people in the 2020 Census, with counts by race and Hispanic
origin, from the Census Bureau workbook (kept in archive/):
https://www2.census.gov/topics/genealogy/2020surnames/Names2020_LastNames_RaceHispanic.xlsx
Writes data/surnames.csv. Needs openpyxl. Run: python3 scripts/build.py
"""
import csv
from pathlib import Path

import openpyxl

ROOT = Path(__file__).resolve().parent.parent
HEAD = ["LAST NAME", "RANK", "FREQUENCY (COUNT)", "PROPORTION PER 100,000 POPULATION", "CUMULATIVE PROPORTION",
        "NON-HISPANIC OR LATINO WHITE ALONE", "NON-HISPANIC OR LATINO BLACK OR AFRICAN AMERICAN ALONE",
        "NON-HISPANIC OR LATINO AMERICAN INDIAN AND ALASKA NATIVE ALONE",
        "NON-HISPANIC OR LATINO ASIAN AND NATIVE HAWAIIAN AND OTHER PACIFIC ISLANDER ALONE",
        "NON-HISPANIC OR LATINO TWO OR MORE RACES", "HISPANIC OR LATINO ORIGIN"]
COLS = ["surname", "rank", "count", "per_100000", "cumulative_per_100000", "white", "black",
        "american_indian_alaska_native", "asian_pacific_islander", "two_or_more_races", "hispanic"]


def main():
    ws = openpyxl.load_workbook(ROOT / "archive" / "Names2020_LastNames_RaceHispanic.xlsx", read_only=True, data_only=True).active
    rows = ws.iter_rows(values_only=True)
    for r in rows:
        if r and r[0] == "LAST NAME":
            assert [str(c).strip() for c in r[:11]] == HEAD, r
            break
    out = []
    for r in rows:
        if not r or r[0] is None or r[0] == "ALL OTHER NAMES":
            continue
        assert isinstance(r[1], int) and all(isinstance(c, int) for c in r[5:11]), r
        out.append([r[0], r[1], r[2], f"{r[3]:.3f}", f"{r[4]:.3f}"] + list(r[5:11]))
    assert len(out) > 150000 and out[0][0] == "SMITH", (len(out), out[:1])
    with open(ROOT / "data" / "surnames.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(COLS)
        w.writerows(out)
    print(f"{len(out)} surnames")


if __name__ == "__main__":
    main()
