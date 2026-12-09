# Methodology

Compiled December 9, 2026. Window: public reports from December 9, 2021 forward.

## Keyword seeds

Islamist or jihadist phrases, only in a violent incident: Allahu Akbar, kill for Allah, die for Allah, soldier of Allah, Islamic State, ISIS, Daesh.

Palestine-related, only when the slogan is reported during an attack: Free Palestine, Free Gaza, I did it for Gaza.

Honor-based: honor killing, honour killing, a court sentence for a relative killing a woman over marriage, clothing, or “honor.”

Islamist terror, with no phrase needed: an attack that police, prosecutors, a court or the interior ministry describe as Islamist, jihadist or Islamic State-inspired, or charge as terrorism. Category `islamist`.

Antisemitic attacks: an attack on Jews, or on Jewish- or Israel-linked people, places or embassies, that police, prosecutors, courts or a reputable outlet call antisemitic or hate-motivated, where no Islamist motive is reported. Category `antisemitic`. Where the outlet quote is about the antisemitic target and the Islamist motive is a separate finding, the incident may carry rows in both categories.

## Categories

`allahu-akbar`, `free-palestine`, `honor`, `islamist`, `antisemitic`. The `phrase` field is null for `honor`, `islamist` and `antisemitic` rows with no reported phrase.

## Source rank

1. Police, prosecutor, or court record.
2. A major outlet quoting those officials (AP, Reuters, BBC, CNN, and the national paper of record for that country).
3. An outlet post on X that states the phrase and links to its own article.

Social posts with no article are not rows.

## Fields

`date` is the publication date, US civil order in the site (Dec 8, 2026) and ISO in the file. `quote` is verbatim. `killed` and `injured` are omitted when the source did not give a number. `tweet` is the outlet post when one was used.

## Disputes

The schema has no dispute field. Any contested motive, mental-health finding, conflicting witness account or differing casualty count goes at the end of `body`, prefixed “Disputed:”. A row states charges as allegations until a conviction is reported.

## Reviewed and left out

On December 9, 2026 a Daily Mail post about masked men who burned pub flags while shouting “Allahu Akbar” and “Free Palestine” was reviewed and not added. It was a public-order case, not an attack on a person.
