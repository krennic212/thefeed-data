# Changelog

## 2026-12-09 (sweep 2)

- Added 22 report rows covering 13 incidents, each tied to a named outlet, with quotes copied from the page: Villach (Feb 2025), Bielefeld (May 2025), Sydney Wakeley church (Apr 2024), Algeciras churches (Jan 2023), Paris Bir-Hakeim (Dec 2023), Île d’Oléron (Nov 2025), Brussels-North police stabbing (Nov 2022), Elad (May 2022), Chicago West Loop (Sep 2026, charged Nov 2026), and four honor-killing reports (Larkana, Kohat, Sanandaj, Patna).
- Motive notes sit in `body`. Disputed or unresolved: Algeciras (court found a psychotic disorder, acquitted), Oléron (psychiatric angle, anti-terror prosecutor not leading), Wakeley and Chicago (allegations at time of reporting).
- Added `scripts/build_csv.py`: regenerates `data/incidents.csv` from `data/incidents.json`. Run `python3 scripts/build_csv.py`; `--check` verifies the CSV is current.

## 2026-12-09

- Opened the feed with 21 reports already checked against outlet pages.
- Added 8 reports from a reviewed X pass: Serbia embassy, NYC synagogue, Toulouse (motive disputed by prosecutors), Upper West Side, Shangla, Rotterdam, Djanet, and a 2024 synagogue shooting report. Each quote is the outlet’s own post.
- Left out the Daily Mail flag-burning case. No attack on a person.
