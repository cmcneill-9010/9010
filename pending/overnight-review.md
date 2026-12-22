# Overnight batch review – 22 December 2026

**100 questions are waiting in `pending/overnight-2026-12-22.json`. None of them are live.** They stay pending until you approve them, and `bank.json` has not been touched.

## What happened overnight

- There were nine hourly runs, from 21:10 to 05:10, using about 50 data sources, and they produced 110 questions.
- The final run checked the whole batch:
  - **Duplicates:** 10 questions were removed (listed below).
  - **Figures:** every remaining figure was worked out again from its source with code. Four questions had wrong figures and were corrected. A dozen notes were tightened.
  - **Answer names:** missing alternative names were added, and names that clashed with each other were removed. There are now 865 answer names with alternatives.

## Counts by category

| Category | Questions |
|---|---|
| Games & play (14 of them Pokémon) | 35 |
| Science & nature | 11 |
| TV, film & music | 11 |
| Animals | 9 |
| History & people | 8 |
| Food & drink | 8 |
| Art & culture | 4 |
| Places & flags | 3 |
| Travel & transport | 3 |
| Books & words | 3 |
| Tech & brands | 2 |
| Home & habits | 1 |
| Money & work | 1 |
| Sport | 1 |

Difficulty: 5 easy, 69 medium, 26 hard.

Games & play is heavy, as you asked for Pokémon and gaming. If you want a more even mix, approve them in stages.

Question patterns vary. The most common is "A country's share of…", with 12 questions. No other pattern has more than 4.

## The 10 best

1. **A main type's share of all Pokémon** (ov-4e55c4bc). Grass is 10.05%. Flying is the rarest main type, with only 9 Pokémon.
2. **A meteorite's share of the weight of all known meteorites** (ov-5b826882). Hoba alone is 9.9%.
3. **An organ's share of the energy your body burns at rest** (ov-6f1bd3a7). The brain is 2% of your weight but uses a fifth of your energy at rest.
4. **A moon's share of the mass of all known moons** (ov-a7162862). Our Moon is 11.5%, and it is only fifth.
5. **A company's share of all games consoles sold** (ov-8228161c). Microsoft is 10.3%, behind Nintendo and Sony.
6. **A franchise's share of the 10 biggest franchises' earnings** (ov-dfb407c8). Anpanman is 10.3%, ahead of Mario.
7. **A country's share of the world's cocoa beans** (ov-49a9c3fb). Ghana is 10.1%, Côte d'Ivoire over a third.
8. **A decade's share of people who've been to space** (ov-34acc67f). The 2010s are 9.6%, the 1990s nearly 30%.
9. **A piece's share of all moves in online chess** (ov-272a0c57). The king makes 10.8% of moves, close to the queen's 12.5%.
10. **A game series' share of video-game film box office** (ov-9e61bd03). Sonic is 10.2%, and 11 Resident Evil films have earned more than 3 Sonic films.

## Removed in the final check

- **Duplicates of the bank:**
  - Heliports (d20d34cad)
  - Merchant ships (d0ae9dcf7)
  - Coastline (de7e1c2bf)
  - Railway track (d718e2865)
  - 206 bones (de6dbb3da)
  - Average person's day (ddb6ea693, same data)
  - Tour de France stage wins: a near-duplicate of the Tour de France wins question (d34a7f59a). Once its figures were corrected, its closest answer was also more than 2 points off 10%.
- **Duplicates within the batch:**
  - Types of the original 151 Pokémon (too close to the all-Pokémon type question)
  - Genres of Nintendo's game sales (too close to the overall genres question)
  - All rated chess players by country (kept the women's version)

## Corrections made

- **Pokémon cards, ten most-printed Pokémon:** Mew had been left out. Mew replaces Gyarados and the total is now 913.
- **YouTube questions (both):** the view counts have grown since August, so they were updated to the 20 December figures. In the top-ten question, the answer closest to 10% is now the Facebook advert (9.8%), not Despacito.
- **Hollywood box office:** the question said 1965–2006, but the data runs to 2011. The question and note are fixed.
- **Lists that skipped entries:**
  - LEGO: four themes bigger than some listed ones were missing (Educational and Dacta, Town, Universal Building Set, LEGO Ideas). Added.
  - Mammals found in one country: Ecuador, DR Congo and Japan were missing. Added.
- **Small fixes:**
  - Palm fruit: Red was 501, now 500.
  - Bee note: the year was wrong.
  - Video-game sales notes: they said every game sold over 100,000 copies, which is false.
  - Mammal name endings: the "rat beats mouse" claim now has a caveat.
  - Didius Julianus: the "66 days" claim couldn't be checked and is gone.
  - Scooby-Doo: the "Scooby-Dooby-Doo!" answer is really "Rooby-Rooby-Roo!" in the data, so it was renamed.
  - Frogs: "Horned toads" is now "Litter frogs", because "horned toad" usually means a lizard.

## For your call

- **YouTube (ov-5c0b389e, ov-f7c2c481):**
  - The figures now come from a third-party tracker (SociaVault). I couldn't reach Wikipedia to check them against it.
  - View counts change every day.
  - Consider whether you want questions this live.
- **Test cricket wins (ov-5ef47fca):** the ESPNcricinfo figures run to 2025, so this year's Tests are not included.
- **Bananas, avocados, cocoa:** the FAOSTAT 2024 figures were read from an aggregator site (statisticsoftheworld.com). They match that site exactly but weren't checked against FAO directly.
- **Lists that pick entries rather than a strict top N:**
  - Rodent families: Nesomyidae, 74, is left out.
  - Mammal name endings: "Myotis" and "Deermouse" are left out.
  - Hoofed mammals and whales: a few small families are left out.
  - Language isolates: India and the Solomon Islands tie with the last two listed.
  - D&D creature types: swarms are left out.
- **Perhaps dull or too niche:**
  - Munro first words
  - Chromosome sizes
  - Pokémon Egg Groups
  - BoardGameGeek tags
  - Black's replies to 1.e4
  - Exoplanet system sizes
  - D&D best ability
  - US seaplane bases
- **Two 199-country questions (mealtimes, and TV and passive leisure, as a share of a country's day):** each player picks a country. They rely on the country names already in the bank.
- **Answer-matching quirks (in the game code, not this batch):**
  - The matcher strips "#", so typing "C#" in the musical-key question matches C, not C sharp.
  - Two bank country abbreviations clash: "SA" is listed for both Saudi Arabia and South Africa, and "GA" for both Georgia and Gabon.

## Sources used

The sources are mostly TidyTuesday datasets: Animal Crossing, Avatar, Scooby-Doo, board games, meteorites, astronauts, Roman emperors, global human day, Steam, Spotify, anime, Lichess, cocktails, space launches, Bake Off, D&D monsters, Bob Ross, Mario Kart 64, media franchises, bee colonies, video-game films, frogs, Allrecipes, ramen, palm trees, Munros, FIDE ratings, A Christmas Carol, and Glottolog languages.

The rest are:

- **Pokémon:** PokeAPI CSVs and PokemonTCG/pokemon-tcg-data.
- **Video games:** VGChartz sales (vgsales.csv), Wikipedia's list of best-selling consoles, and SociaVault for YouTube.
- **Other GitHub datasets:**
  - LEGO (Rebrickable)
  - FiveThirtyEight comic characters and Bob Ross
  - vega-datasets movies
  - Periodic-Table-JSON
  - Mammal Diversity Database
  - NASA JPL moon parameters
  - CIA World Factbook (factbook.json)
  - Open Exoplanet Catalogue
  - GRCh38 chromosome sizes
  - OurAirports (datasets/airport-codes)
- **Other web sources:**
  - Wang et al. 2010 (PMC2980962), for organ energy use
  - ESPNcricinfo
  - FAOSTAT 2024, via Statistics of the World
  - Wikipedia and the UN, for UN membership

Every question in the JSON has its full links.
