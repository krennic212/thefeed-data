# thefeed-data

Public data feed for **The Feed**, an unofficial index of publicly reported attacks and honor killings. This repo holds the dataset only. It is not a newsroom and it is not an official database.

Every row is tied to a news outlet, a court account, or a police statement. The `quote` field is copied from that source. If the source did not print the words, they are not in quotes. Nothing here is invented to fill a gap.

## What is included

A row is included only when a credible source links the act to one of these:

- A shouted or stated phrase such as “Allahu Akbar,” “Free Palestine,” “kill for Allah,” or a named Islamist claim.
- An honor killing, or a court sentence the outlet itself describes as an honor killing.
- A jihadist or Islamist terror attack (category `islamist`), where authorities or a reputable outlet report the motive, for example Islamic State-inspired or charged as terrorism, even when no phrase was reported.
- An antisemitic attack on Jews or on Jewish- or Israel-linked targets (category `antisemitic`), where police, prosecutors or a reputable outlet describe it that way and no Islamist motive has been found.
- A foiled plot (category `plot`): a charge, conviction, or police statement that names a specific plan that was stopped.
- At most three items per incident. Extra coverage is cut to the three most radicalizing lines. The BBC Kingsbury quote “I will die for Allah, I will kill for Allah.” is kept.

Ordinary crime with no reported phrase, terror motive, antisemitic motive or honor element is left out. A case stays in the file when officials later dispute the motive, and the row says so. Example: the Toulouse police stabbing, where the outlet reported both the shout and the prosecutors’ statement that the attack was not Islamist.

## Feed

Base URL: `https://raw.githubusercontent.com/krennic212/thefeed-data/main`

| File | What it is |
|---|---|
| `data/incidents.json` | One object per report |
| `data/incidents.csv` | The same rows |
| `docs/methodology.md` | Keywords, inclusion rules, caveats |
| `scrapers/x-keywords.md` | How X posts are searched and reviewed |
| `scripts/build_csv.py` | Rebuilds the CSV from the JSON |

## How a row is added

1. Search X for the keyword list in `scrapers/x-keywords.md`.
2. Keep posts from a news outlet that link to an article.
3. A person checks the post text against the article before the row is written.
4. Add the row to `data/incidents.json` (newest first), then run `python3 scripts/build_csv.py` to regenerate `data/incidents.csv`.
5. Commit the JSON and CSV together.

There is no unattended scraper writing to this repo. Outlet pages block a lot of automated fetches, and unsourced pages get the motive wrong.

## Caveats

This is a compilation of published reports, not a census. Most people in any group are not in it. Mental health is often reported alongside ideology in lone-actor cases. Honor killings are concentrated in specific cultural and legal settings. Correlation is not a count of a population.
