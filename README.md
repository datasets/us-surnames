Smith is still America's most common surname, held by 2.4 million people in the 2020 Census, followed by Johnson, Williams, Brown and Jones. But six of the 20 most common are names whose holders are mostly Hispanic: Garcia (6th), Rodriguez, Martinez, Hernandez, Lopez and Gonzalez. Nguyen, 29th, is the most common surname held mostly by Asian Americans. This dataset lists every surname held by at least 92 people in the 2020 Census, 156,621 names in all, with the number of people of each race and Hispanic origin who have it, from the US Census Bureau.

## What stands out

- **More Black than white Americans are called Williams**, the third most common name; most people named Jackson or Washington are Black.
- **Locklear, Begay and Yazzie are the most common surnames held mostly by American Indians**: Yazzie, a Navajo name, is held by about 14,000 people.
- **A thousand names cover 40% of people**: the 10 most common account for nearly 5% of everyone counted, the 1,000 most common for 40%.

## Data

- `data/surnames.csv`: one row per surname held by at least 92 people: its rank, the number of people, people per 100,000 and the cumulative share, and the number of people with the name who are non-Hispanic white, Black, American Indian or Alaska Native, Asian or Pacific Islander, or of two or more races, and Hispanic (of any race).

The counts cover people in the 2020 Census who gave a last name. Another 36 million people have surnames held by fewer than 92 people, which the Census Bureau groups as "all other names" and which are left out here. Race and Hispanic origin are as people reported them in the census. The Census Bureau protects privacy by adding statistical noise to 2020 Census results (it also publishes a version of this list before negative counts were removed), so small counts are approximate.

## Source and licence

US Census Bureau, [Frequently Occurring Last Names in the 2020 Census by Race and Hispanic Origin](https://www2.census.gov/topics/genealogy/2020surnames/Names2020_LastNames_RaceHispanic.xlsx) (kept in `archive/`). A work of the US federal government, in the public domain in the US; this package is also dedicated to the public domain. Please credit the US Census Bureau.

## Upkeep

Frozen snapshot of the 2020 Census list, built on 19 December 2026. The Census Bureau publishes a new list after each decennial census; a new list would be a new build from its workbook with `python3 scripts/build.py` (it needs openpyxl).
