# Methodology

Compiled December 9, 2026. Window: public reports from December 9, 2021 forward.

## Keyword seeds

Islamist or jihadist phrases, only in a violent incident: Allahu Akbar, kill for Allah, die for Allah, soldier of Allah, Islamic State, ISIS, Daesh.

Palestine-related, only when the slogan is reported during an attack: Free Palestine, Free Gaza, I did it for Gaza.

Honor-based: honor killing, honour killing, a court sentence for a relative killing a woman over marriage, clothing, or “honor.”

Islamist terror, with no phrase needed: an attack that police, prosecutors, a court or the interior ministry describe as Islamist, jihadist or Islamic State-inspired, or charge as terrorism. Category `islamist`.

Foiled or planned Islamist attacks are in scope when a charge, conviction, or police statement names a specific plan that was stopped. Category `plot`. Propaganda-only arrests stay out. Do not describe how a plot was built.

Antisemitic attacks: an attack on Jews, or on Jewish- or Israel-linked people, places or embassies, that police, prosecutors, courts or a reputable outlet call antisemitic or hate-motivated, where no Islamist motive is reported. Category `antisemitic`. Where the outlet quote is about the antisemitic target and the Islamist motive is a separate finding, the incident may carry rows in both categories.

## Categories

`allahu-akbar`, `free-palestine`, `honor`, `islamist`, `plot`, `antisemitic`. The `phrase` field is null when the source reports no shouted phrase.

## Cap

No incident keeps more than three items. When more than three outlets cover the same attack, keep the three most radicalizing lines from police, a court, or a major outlet. The BBC Kingsbury quote “I will die for Allah, I will kill for Allah.” stays. A defendant’s minimization, or a second write-up of the same court release with no new line, is dropped first.

## Where to look

These are lead lists only. A row still needs its own outlet, court, or police sentence. Do not copy a database’s wording into `quote`.

- Europol TE-SAT, for EU jihadist attacks and foiled plots.
- CST’s UK terror-attack and foiled-plot databases, filtered to jihadist cases.
- Fondapol’s Islamist-attack compilation, and the Global Terrorism Database / ACLED figures it cites, for incidents to look up.
- TheReligionofPeace yearly lists, as a news index, then open the underlying article.
- National prosecutors and counter-terror police. A press release beats a retelling.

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
