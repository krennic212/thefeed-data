# Changelog

## 2026-12-09 (sweep 3)

- Scope widened: `islamist` rows no longer need a shouted phrase, and a new category `antisemitic` covers attacks on Jews or Jewish- and Israel-linked targets with no Islamist motive reported. `scripts/build_csv.py` now accepts `antisemitic`; README and `docs/methodology.md` document both.
- Added 33 report rows covering 20 incidents: Berlin Pride van attack (Jul 2026), Bondi Beach Hanukkah shooting (Dec 2025), Manchester Heaton Park synagogue (Oct 2025), Mannheim (May 2024), Zurich (Mar 2024), Berlin Holocaust memorial (Feb 2025), Boulder (CNN row added, Jun 2025), Michigan Temple Israel (Mar 2026), Paris Arc de Triomphe (Feb 2026), Munich Israeli consulate (Sep 2024), La Grande-Motte synagogue arson (Aug 2024), Golders Green (Apr 2026), Stamford Hill (Nov 2026), Amsterdam Maccabi fans (Nov 2024), Melbourne Adass Israel Synagogue arson (Dec 2024), Belgrade Israeli embassy (Jun 2024), Gracie Mansion devices (Mar 2026), Istanbul Israeli consulate (Apr 2026), Belleville synagogue (Sep 2026), and the BBC row for the Oct 2026 Serbia embassy attack.
- Disputes are in `body`, prefixed “Disputed:”.
- Fixed `vehari-sisters`: the outlet label read “Dawn” but the URL is urdupoint.com, so outlet and handle are now `UrduPoint`. No other existing row was changed.

## 2026-12-09 (sweep 2)

- Added 22 report rows covering 13 incidents, each tied to a named outlet, with quotes copied from the page: Villach (Feb 2025), Bielefeld (May 2025), Sydney Wakeley church (Apr 2024), Algeciras churches (Jan 2023), Paris Bir-Hakeim (Dec 2023), Île d’Oléron (Nov 2025), Brussels-North police stabbing (Nov 2022), Elad (May 2022), Chicago West Loop (Sep 2026, charged Nov 2026), and four honor-killing reports (Larkana, Kohat, Sanandaj, Patna).
- Motive notes sit in `body`. Disputed or unresolved: Algeciras (court found a psychotic disorder, acquitted), Oléron (psychiatric angle, anti-terror prosecutor not leading), Wakeley and Chicago (allegations at time of reporting).
- Added `scripts/build_csv.py`: regenerates `data/incidents.csv` from `data/incidents.json`. Run `python3 scripts/build_csv.py`; `--check` verifies the CSV is current.

## 2026-12-09

- Opened the feed with 21 reports already checked against outlet pages.
- Added 8 reports from a reviewed X pass: Serbia embassy, NYC synagogue, Toulouse (motive disputed by prosecutors), Upper West Side, Shangla, Rotterdam, Djanet, and a 2024 synagogue shooting report. Each quote is the outlet’s own post.
- Left out the Daily Mail flag-burning case. No attack on a person.
