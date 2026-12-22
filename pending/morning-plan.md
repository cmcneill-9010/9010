# 90/10 morning plan, 22 December 2026

## (a) Summary

I played the website copy end to end on a phone-sized screen: home, customise, setup, a full 5-round game with misspellings and nicknames, reveal, final screen and recap, rematch, end match, the question bank, stats, handicaps, prestige, Dracula mode, teams and the menu. Nothing threw a console error. The scores added up correctly in every round I checked. The worst problems were all in the multi-phone rooms. A guest who dropped out mid-round couldn't get back into that round. A wrong code, or a host who had left, left guests waiting forever with no way out. Two phones could also join under the same name without anyone noticing. I fixed those, plus six smaller faults, on the `morning-fixes` branch: 9 commits, re-tested, not merged. Two scoring rules need your decision: nonsense answers cost a flat +20, and figures are rounded to whole numbers. The data sweep found 63 open sources the bank hasn't used yet. The best three are the UK baby names, the 2026 Winter Olympics and the Michelin Guide.

## (b) Bugs, ranked by how much they hurt a game night

| # | Bug | How to reproduce | Status |
|---|---|---|---|
| 1 | **Rooms: a guest who drops and rejoins mid-round is stuck.** They see "Waiting for the host to start a round…" until the next round, so when it's their turn the round stalls until the host types their answer. | Host a game with 2 guests and start a round. Close one guest's tab, then rejoin with the same code and name. | Fixed on morning-fixes: the host resends the live round when someone joins, and a guest's half-typed answer is kept |
| 2 | **Rooms: guests have no way out, and a wrong code just waits.** Joining a code nobody is hosting says "Waiting for the host…" forever. When the host leaves or ends the match, guests aren't told. Guest screens have no button at all. | Join with code `zzzz`. Or host, let a guest join, then close the host tab. | Fixed on morning-fixes: a "Leave room" button, plus a note after 6 seconds ("Can’t find a host in room …") and when the host goes ("The host has left this room"). End match now closes the room. |
| 3 | **Nonsense beats a bad real answer.** An unmatched answer costs +20, but a real answer can cost more (Bacon 49% = 39 off; Guinea-Bissau 37% = 27 off). Typing "Narnia" is the smart play whenever you're more than 20 points out. | Play "US survey: something you get with your eggs at breakfast". Answer Bacon, and Narnia for another player. | Needs Cameron (it's a rule) |
| 4 | **Figures are rounded to whole numbers before scoring.** 9.6% to 10.4% all count as 0 off and set off "Big Juicy", while the pie chart beside them shows 9.9%. Two answers at 9.6% and 10.4% tie. | Rolling Stones Hot 100 weeks: "Emotional Rescue" (9.9%) scores 0 off and Big Juicy. | Display part fixed. "Closest in real life" now shows the true name and figure, e.g. "Emotional Rescue 9.9%" rather than the typed "Emotional Resce 10%". The rounding rule needs Cameron. |
| 5 | **Short typos get no match and no suggestion.** "Toat" (Toast) and "Gase" (Gas) score +20 with nothing to tap. Words of 5+ letters match fine (Ethiopa, Brazl, New Yok, Flowes). | Type "Toat" in the breakfast survey. | Fixed on morning-fixes: a one-letter slip now offers a "Did you mean" button. Auto-matching stays strict on purpose (Iran/Iraq). |
| 6 | **Rooms: two phones with the same name merge silently.** Both phones think they're "Lily", and only one Lily plays. | Two guests join as Lily. | Fixed on morning-fixes: the host's lobby warns "Two phones are using the name Lily". |
| 7 | **Website setup text is wrong.** "Play on separate phones" told everyone to open the link "signed in to Claude, with Contributor access". | Setup → Play on separate phones. | Fixed on morning-fixes (website wording only; the Claude version is unchanged) |
| 8 | **Website: "Save data" and the recap's save fallback were dead ends.** On phones and computers that can't share files, they said saving isn't available. | Final screen → Save data. | Fixed on morning-fixes: both now download the file |
| 9 | **"Results sent" when nothing is sent.** End match and Rematch say "Results sent" although game reports are off (`NINETY_FEEDBACK_URL` is null). | End match. | Fixed on morning-fixes: it only says so when reports are on |
| 10 | **Teams: an unnamed team plays as "Player 3"** even though the box says "Team 3". The name then shows up in Regulars and Mental handicaps. | Teams on, leave team 3 blank, start. | Fixed on morning-fixes |
| 11 | **Join or Host waits up to 10 seconds with no sign of life** if the Supabase library is slow or blocked. | Block cdn.jsdelivr.net, then tap Join. | Needs Cameron (small change: show "Connecting…") |
| 12 | **Guests never see the final standings.** Their screen stops at the last round result. | Play a room game to the end. | Needs Cameron (new message type, see improvements) |
| 13 | **Typed spellings show in the recap.** The recap card and Highs and lows show "Joe: Emotional Resce". | As in 4. | Needs Cameron (low) |
| 14 | **Some category tags look wrong.** "A colour’s share of the world’s favourite colours" is under History & people · People & society. "A state’s share of US land" is under History & people · History & politics. | Seen on the pick screen. | Needs Cameron (bank tidy-up) |
| 15 | **Small layout faults.** "Round by round" has no left padding on the final screen. "↩ Undo last round" wraps to three lines. Stats shows "17.6over 5 rounds" with no space. Source links in the Sources sheet are 15px tall and bank list rows 42px (both under 44px). Dracula's speech bubble briefly covers the step tabs. | Final, Stats and Sources screens. | Needs Cameron (look changes, so I left them) |
| 16 | **Two prestige and menu oddities.** After prestiging, a reload lands on Stats rather than Home (screen not saved). The menu on the Final screen offers "Standings and finish game". | Prestige, then reload. | Needs Cameron (cosmetic) |

Other checks:
- **Console:** no errors in any flow. The only failure was the Supabase library from cdn.jsdelivr.net, which my sandbox blocks.
- **Scores:** checked by hand for all 4 players across 5 rounds. All correct.
- **w.json:** valid. It has 240 questions, all present in bank.json, with every figure between 0 and 100. Its version (2026-12-22d) is a little behind the bank's (2026-12-22x).
- **Service worker:** bank.json is served from the cache at once and refreshed in the background. That's sensible, but new questions only appear on the second open after an update. config.js isn't precached, so a first launch offline runs without accounts.

## (c) Room function results

**How I tested.** The Supabase host (and cdn.jsdelivr.net) is blocked from my sandbox, so I couldn't use the real Realtime service. Instead I replaced the Supabase library with a stand-in that does the same broadcast and presence jobs and relays messages between separate browser windows. I then ran a host and up to four guests through every case. The game code under test was unchanged. Real-network timing wasn't tested. On real Supabase, a phone that sleeps may stay "present" for about 30 seconds.

| Case | Before | After morning-fixes |
|---|---|---|
| Hosting, and the code shown in the lobby | Works | Works |
| Joining with the code; players listed in the lobby | Works | Works |
| Answers in turn order ("▶ Lily", "You’re next") | Works | Works |
| No repeated answers | Works. The guest is blocked with "Someone’s already said that", and the host also ignores repeats. | Works |
| Reveal on both | Guests get the round result (scores and closest) after the host locks in. There is no live reveal. | Same |
| Guest drops and rejoins | Stuck until the next round | Gets the live question back straight away |
| Host leaves | Guests wait forever | "The host has left this room" plus Leave room |
| Two rooms at once | Kept separate | Kept separate |
| Wrong code | Waits forever | Note after 6 seconds plus Leave room |
| Same name twice | Silently merged | Host warned in the lobby |

**Supabase (read only).** Project `ninety-ten` (eu-west-2) is healthy. Tables `progress` and `handicaps` have RLS on and 0 rows. The security and performance advisors are clean. The logs show no sign-ins and no Realtime client connections yet, so nobody has used accounts or rooms on the live site. I couldn't read the auth redirect settings through the connector.

**Caveat.** The new "no host" note depends on the host's phone running the new code. A host whose phone still has the old page cached would trigger a harmless "Can’t find a host" note for guests until it updates.

## (d) Improvement points, ranked by value for effort

1. **Pin the Supabase library version.** It loads `@supabase/supabase-js@2` unpinned, so one bad release could break rooms and accounts overnight. This is a one-line change.
2. **Show "Connecting…" on Host and Join.** This removes the silent 10-second wait (bug 11).
3. **Decide the penalty rule.** For example, nonsense could cost the worst real answer in the round plus 5, or at least 20. This stops gibberish being the smart play (bug 3).
4. **Pick one precision.** Either score to one decimal place or show whole numbers in the pie chart too, so Big Juicy and the chart agree (bug 4).
5. **Send guests the final standings.** A "game over" broadcast from the Final screen means guests see who won.
6. **Use the matched name everywhere,** in the recap, Highs and lows and the round list, as is now done for "Closest in real life". It looks cleaner on shared images.
7. **Precache config.js and offer "New questions — refresh".** The bank updates hourly at the moment, and players see them one open late.
8. **Bank tidy-up script:** flag questions whose `cat` and `sub` don't fit the wording (bug 14).
9. **Small CSS pass:** Round by round padding, the Undo label, stats spacing, and 44px tap targets for source links and bank rows (bug 15).
10. **Regenerate w.json whenever bank.json changes,** so the widget never lags.
11. **Tell guests why an answer was refused by the host.** If two guests send the same answer at once, the host silently drops the second one.
12. **Add the top new sources:** UK baby names, Winter Olympics 2026 and Michelin. Each is a quick win (see (e)).

## (e) Data sweep: open sources not yet used

63 sources: 20 unused TidyTuesday weeks and 43 others, grouped by theme, best first. A figure marked (computed) is my own count from the downloaded data; (seen) means it was read from the source page; unverified means the page couldn't be reached from here. Shares near 10% are only given where the numbers were checked.

### Sources already used

From bank.json and pending/*.json (355 distinct source links):

- **TidyTuesday:** 131 distinct week folders appear in the URLs (some have only one or two questions). The heaviest are Billboard Hot 100, the two Olympics weeks, nu3 food carbon, Gutenberg, Nobel, Ramen Rater, cheese.com and Glottolog.
- **ProtoQA:** 365 questions. **CIA Factbook (factbook.json):** 95. **hampusborgos flags:** 99.
- **GitHub datasets/\*:** 5 repos (population, gdp, airport-codes, s-and-p-500-companies, world-cities). World Bank population and GDP alone account for about 90 questions.
- **OWID GitHub:** 3 repos (energy-data, co2-data, owid-datasets), about 120 questions.
- **FiveThirtyEight data:** 9 folders (biopics, births, bob-ross, classic-rock, college-majors, comic-characters, daily-show-guests, most-common-name, weather-check).
- **Other GitHub repos:** 31. These include goodbooks-10k, martj42, DLu/oscar_data, mledoze, WRI power plants, OurAirports, engsoccerdata, PokeAPI, Pokémon TCG, Periodic-Table-JSON, Open Exoplanet Catalogue, mammaldiversity, vega-datasets, seaborn-data, Gapminder systema_globalis, gemoji, dwyl words, KJV Bible, jfjelstul/worldcup and the CMU data repository.
- **Wikipedia, Wikiwand and similar pages:** about 50 (sports champions lists, the Beatles, YouTube and Spotify records, human bones and so on).
- **YouGov articles:** 24. **UK and US government pages:** about 15 (ONS, DfT/TfL, ORR, CAA, Met Office, USGS, BLS, USDA, NASA JPL).
- **Other web sources:** about 70 (StatCounter, Deloitte, Forbes, SIPRI, FAS, Box Office Mojo, The Numbers, BARB, Official Charts, FAOSTAT, OIV, Pew and others).

**Checking methods.** The shell can reach only raw.githubusercontent.com, so I downloaded every GitHub-hosted file below and computed its shares myself. A share marked **(computed)** came from my own count. A share marked **(seen)** was read from the source's own page. Where no share is given, I did not see the figures. Several WebFetch calls were blocked by the permission system; those sources are marked **unverified**.

---

### 1. TidyTuesday weeks not yet used (best first)

None of these weeks is cited in the bank or pending batches. Each one's data is at `https://github.com/rfordatascience/tidytuesday/tree/main/data/<year>/<date>`. The full list of 316 unused weeks is in the appendix.

| # | Week / dataset | What it is | Example questions | Near 10% | Rating |
|---|---|---|---|---|---|
| 1 | **2026-06-16 UK Baby Names** (ONS, NRS, NISRA) | Name counts for England & Wales 1996–2024, plus Scotland and Northern Ireland; OGL | An initial letter’s share of girls born in E&W in 2024 · An initial letter’s share of boys born in 2024 · A name’s share of all girls named in Scotland | Girls 2024: A 16.6%, **M 10.9%, E 10.2%**. Boys: A 13.5%, **M 8.9%, R 8.0%** (computed) | great |
| 2 | **2024-12-17 D&D Spells (2024)** | 314 spells from the 2024 Player’s Handbook, with school, level and class lists | A school of magic’s share of all spells · A class’s share of spell-list entries · A spell level’s share of spells | Transmutation 18.8%, evocation 15.3%, **enchantment 9.9%, divination 9.2%**, necromancy and illusion 8.6% each (computed) | great |
| 3 | **2026-02-10 2026 Winter Olympics** | Milan–Cortina schedule: 116 medal events by discipline and venue | A discipline’s share of medal events at Milano Cortina 2026 · A venue’s share of medal events | Freestyle 12.9%, speed skating 12.1%, **cross-country 10.3%, snowboard 9.5%, biathlon 9.5%**, alpine 8.6% (computed, de-duplicated by event code) | great |
| 4 | **2022-03-08 Erasmus mobility** | About 310,000 Erasmus+ participants, 2014–2020, by sending and receiving country | A country’s share of Erasmus+ participants sent · A country’s share received · A field of education’s share | Sending: DE 11.1%, **PL 10.0%**, UK 6.4% (computed) | great |
| 5 | **2025-10-28 Selected British Literary Prizes 1990–2022** | 952 winners and shortlistees with genre, gender, university and more | A genre’s share of prize shortlistings · A university’s share of shortlisted writers · A prize’s share | Fiction 47.1%, non-fiction 14.8%, poetry 12.7%, **crime 11.2%**. Universities: **Oxford 12.2%**, Cambridge 7.7% (computed) | great |
| 6 | **2021-11-30 ODI World Cup cricket matches** (ESPNcricinfo) | 1,237 ODIs, 1996–2005 | A country’s share of ODI wins 1996–2005 · A venue country’s share of matches | Australia 14.6%, SA 14.3%, Pakistan 14.1%, India 12.9%, Sri Lanka 12.4%, **NZ 8.2%**, WI 7.7%, England 7.1% (computed) | good |
| 7 | **2023-11-07 US House election results** (MIT Election Lab) | Every House race 1976–2022, with candidate votes | A state’s share of all US House votes cast in 2022 · A party’s share of votes | **California 9.6%**, Texas 7.0%, Florida 6.6% (computed). Party shares are about 50/47, so not useful | good |
| 8 | **2019-03-12 Board Games** (BoardGameGeek) | About 10,500 games with categories, mechanics and publishers | A category’s share of category tags on BGG games · A mechanic’s share of mechanic tags · A publisher’s share | Category: **Card Game 10.9%**, Wargame 7.4%. Mechanic: **Dice Rolling 10.2%, Hand Management 9.1%** (computed) | good |
| 9 | **2020-08-18 Extinct Plants** (IUCN) | 500 plant species assessed as extinct, by country, continent and threat | A continent’s share of extinct plant species · A country’s share | Africa 43.6%, N America 17.8%, S America 16.6%, **Asia 11.8%**. Countries: Madagascar 19.6%, USA 13.2%, **Ecuador 10.4%** (computed) | good |
| 10 | **2023-07-04 Historical Markers** (HMdb) | 42,700 US roadside markers, by state | A state’s share of US historical markers | Texas 25.1%, **Georgia 7.7%, Virginia 7.6%** (computed) | good |
| 11 | **2021-11-23 Doctor Who** (datardis) | Episodes, writers and directors of the revived series, 2005–2022 | A writer’s share of Doctor Who episodes (2005–2022) · A Doctor’s share of episodes | Moffat 25.9%, RTD 16.8%, **Chibnall 14.1%** (computed) | good |
| 12 | **2022-03-22 US baby names** (SSA via `babynames`) | SSA national names 1880–2017 | An initial letter’s share of US girls born in a year · A name’s share of boys born in the 1990s | — | good (overlaps 538 most-common-name, which is used) |
| 13 | **2026-12-15 Time Person of the Year** | 1927–2025 table of winners with gender and runners-up | A country’s share of Time Persons of the Year · An occupation’s share | — | good |
| 14 | **2024-12-10 Parfumo Fragrances** | Tens of thousands of fragrances with brand, notes and ratings | A brand’s share of fragrances on Parfumo · A main accord’s share | — | good |
| 15 | **2026-10-27 IKEA sofas and their Swedish places** | IKEA seating products named after Swedish places | A Swedish county’s share of IKEA sofa names | — | niche–good |
| 16 | **2019-03-26 Seattle Pet Names** | 52,500 pet licences | A breed’s share of licensed dogs in Seattle · A name’s share of pets | Labrador 13.8%, golden retriever 5.4%. No breed near 10% (computed) | niche |
| 17 | **2023-01-10 Project FeederWatch** | 2021 bird-feeder counts across North America | A species’ share of birds counted at feeders | — | niche |
| 18 | **2025-07-08 xkcd Colour Survey** | 1 million colour-naming answers | A colour’s share of top-five colour answers | Only 5 categories: green 29.7%, blue 27.2%, purple 23.5%, **pink 12.4%**, brown 7.2% (computed) | niche |
| 19 | **2018-12-18 Cetaceans in US captivity** | 2,194 captive whales and dolphins | A species’ share of captive cetaceans | Bottlenose 76%, so too lopsided (computed) | niche |
| 20 | **2023-03-21 Programming Languages (PLDB)** | 4,300 languages with type, creators and year | A decade’s share of programming languages created | 'pl' type is 78%, so filter it first (computed) | niche |

Other promising unused weeks I did not compute: 2018-06-12 FIFA World Cup audience (country share of TV audience), 2021-06-01 Survivor, 2024-07-23 American Idol, 2024-10-08 National Park species, 2024-12-31 James Beard Awards, 2025-03-11 Pixar films, 2025-09-09 Henley Passport Index, 2025-10-07 EuroLeague basketball, 2025-12-30 Christmas novels, 2026-01-20 APOD archive, 2026-11-03 Grambank, 2023-11-28 Doctor Who episodes, 2023-03-28 time zones and 2020-09-29 Beyoncé and Taylor Swift lyrics. 2024-10-22 CIA Factbook and 2025-04-01 Pokémon are unused weeks but repeat sources the bank already has. The readme links for 2018-04-17 Global Mortality and 2018-06-12 FIFA Audience did not resolve at the path I tried (**unverified**).

---

### 2. Sport

| Source | What it is | Link | Licence / access | Coverage | Example questions | Near 10% | Rating |
|---|---|---|---|---|---|---|---|
| **TML-Database (ATP matches)** | Every ATP tour-level match, Sackmann-style columns | https://github.com/Tennismylife/TML-Database | Free, **no commercial use without permission**; now maintained on stats.tennismylife.org | 1968 to 2024 on GitHub; live on the website | A country’s share of ATP match wins in 2024 · A surface’s share of ATP matches · A hand’s share of winners | 2024: USA 11.8%, **Italy 9.4%, France 8.6%**. Surfaces: hard 57.5%, clay 31.9%, **grass 10.6%** (computed) | great |
| **transfermarkt-datasets** (dcaribou) | Football: 88,000 games, 50,000 players, valuations, 12 tables | https://github.com/dcaribou/transfermarkt-datasets | Open on GitHub and Kaggle; data comes from Transfermarkt | **Paused at 6 July 2026**, but includes the World Cup 2026 group stage | A nationality’s share of Premier League players · A club’s share of a league’s squad value · A league’s share of the top 500 players’ value | — | great |
| **f1db** | Every F1 race and session since 1950, with drivers, constructors, engines and tyres | https://github.com/f1db/f1db | CC BY 4.0; CSV, JSON and SQL releases | Updated after every race | A constructor’s share of all F1 race wins · An engine maker’s share of wins · A country’s share of Grands Prix held · A tyre maker’s share of wins | — | great (the bank's F1 questions use Ergast via TidyTuesday 2021 plus manual additions, so f1db brings it up to date) |
| **openfootball** (football.json, worldcup.json) | Public-domain fixtures and results for leagues and World Cups | https://github.com/openfootball/worldcup.json | Public domain (CC0) | Includes **2026 World Cup (104 matches)** | A team’s share of goals at the 2026 World Cup · A team’s share of 2022 World Cup goals | 2022: **France 9.3%, Argentina 8.7%**, England 7.6%. 2026: France and England 6.5% each (computed) | good (World Cup overlaps martj42) |
| **Lahman Baseball Database** (SABR) | MLB batting, pitching, teams and postseason since 1871 | https://sabr.org/lahman-database/ | CC BY-SA. The old chadwickbureau GitHub mirror returned 404 | Through the 2025 season | A franchise’s share of World Series titles · A team’s share of all-time home runs · A birth country’s share of MLB players | — | good (**unverified**, search only) |
| **Cricsheet** | Ball-by-ball data for Tests, ODIs, T20Is, IPL and more | https://cricsheet.org/ | ODC-BY (as I recall; check) | 2000s to present, updated continuously | A team’s share of IPL titles · A country’s share of T20I matches played · A dismissal type’s share of Test wickets | — | good (**unverified**: the shell could not reach it) |
| **Lichess chess-openings** | 3,865 named ECO openings with moves | https://github.com/lichess-org/chess-openings | CC0 | Current | An opening family’s share of named chess openings · A first move’s share of named openings | **Sicilian 10.3%**, Ruy Lopez 6.1%. First move: e4 52.6%, d4 34.5% (computed) | good |
| **JeffSackmann tennis_atp / tennis_wta** | The classic tennis datasets | github.com/JeffSackmann | CC BY-NC-SA | — | — | — | **Raw files return 404. The repo seems removed or private; a mirror exists on Hugging Face (Aneeshers/tennis-sackmann-archive). Use TML instead** |

---

### 3. Places, travel and transport

| Source | What it is | Link | Licence / access | Coverage | Example questions | Near 10% | Rating |
|---|---|---|---|---|---|---|---|
| **UN/LOCODE** (datasets/un-locode) | UN list of 116,000 trade and transport locations, with function codes | https://github.com/datasets/un-locode | UNECE, open | Current | A country’s share of the world’s seaports (UN/LOCODE) · A country’s share of coded airports | Ports: **US 10.0%, Japan 8.8%**, GB 7.7%. Airports: US 23.2%, Australia 6.9% (computed) | great |
| **OpenFlights** | Airlines, airports and 67,663 routes | https://github.com/jpatokal/openflights | ODbL | Frozen at 2014, so dated | A country’s share of active airlines · An airline’s share of OpenFlights routes · An airport’s share of departures | Active airlines: **US 12.5%**, Russia 6.4%. Routes: Ryanair 3.7% (computed) | good |
| **Michelin Guide restaurants** (ngshiheng/michelin-my-maps) | 20,000 Michelin-listed restaurants with award and cuisine | https://github.com/ngshiheng/michelin-my-maps | MIT (scraped from guide.michelin.com) | Updated regularly | A country’s share of Michelin-starred restaurants · A cuisine’s share of starred restaurants · A country’s share of Bib Gourmands | Starred (3,925): France 16.4%, **Italy 9.8%, Japan 9.1%**, Germany 8.5% (computed) | great (one existing question used an Oysterlink Michelin article) |
| **DfT vehicle licensing data files** (df_VEH0120, VEH0160) | Licensed vehicles by make, model and fuel, quarterly | https://www.gov.uk/government/statistical-data-sets/vehicle-licensing-statistics-data-files | OGL v3 | GB from 1994, UK from 2014; to Q2 2026 (seen) | A make’s share of cars licensed in the UK · A make’s share of new registrations · A fuel’s share of new cars | — | great |
| **ORR station usage** (Table 1410) | Entries and exits for every GB station | https://dataportal.orr.gov.uk/station-usage | OGL | April 2025 to March 2026 (seen); Liverpool Street 102.7m | A station’s share of all GB rail entries and exits · A region’s share · An operator’s share | — | good (an existing question used an ORR news article) |
| **Eurostat tourism nights** (tour_occ_ni) | Nights spent in EU tourist accommodation | https://ec.europa.eu/eurostat/web/products-eurostat-news/w/ddn-20260304-1 | Eurostat free reuse | 2025: about 3.1bn nights (seen) | A country’s share of EU tourist nights in 2025 | Spain 16.6%, Italy 15.4%, France 15.2%, Germany 14.3% (seen; the rest share the remaining 38%) | good |

---

### 4. Science, space and nature

| Source | What it is | Link | Licence / access | Coverage | Example questions | Near 10% | Rating |
|---|---|---|---|---|---|---|---|
| **NASA Exoplanet Archive** (counts and PS table) | Confirmed exoplanets by method and facility | https://exoplanetarchive.ipac.caltech.edu/docs/counts_detail.html | Public | 6,488 planets (seen) | A discovery method’s share of confirmed exoplanets · A mission’s share of discoveries | Transit 74%, RV 18.6%. Facilities: Kepler 42.9%, TESS 15.9%, **K2 8.5%** (seen, divided by 6,488) | good (the Open Exoplanet Catalogue is already used, so pick new angles) |
| **Minor Planet Center discoverers** | Credited discoverers of numbered minor planets | https://en.wikipedia.org/wiki/List_of_minor_planet_discoverers (data from MPC MPDiscsNum) | MPC public | October 2025: over 800,000 numbered (seen) | A survey’s share of numbered asteroids discovered | Spacewatch 244,648, Mt Lemmon 167,501, LINEAR 153,157, **Pan-STARRS 98,373 (about 12%)**, NEAT 52,000 (seen) | good |
| **USGS ComCat, M6+ since 1900** (datahub core/earthquakes) | About 15,000 M6+ earthquakes with place | https://datahub.io/core/earthquakes · API https://earthquake.usgs.gov/fdsnws/event/1/ | USGS public domain; compilation CC BY-SA | Weekly to December 2026 (seen) | A country’s share of M6+ earthquakes since 1900 · A decade’s share of M7+ quakes | — (needs place parsing) | good |
| **AnAge** (Human Ageing Genomic Resources) | Longevity records for 4,122 animals | https://zenodo.org/records/13316331 · https://genomics.senescence.info/species/ | CC BY 4.0 | 2024 build | A class’s share of AnAge species · An order’s share of mammals over 50 years’ lifespan | Mammals 32.3%, birds 26.6%, fishes 23.3%, **reptiles 13.1%** (seen counts) | good |
| **IOC World Bird List** | Global bird checklist by order and family | https://www.worldbirdnames.org/ioc-lists/master-list-2 | CC BY 3.0, XLSX | v15.2, April 2026 (seen) | A bird family’s share of the world’s species · An order’s share (passerines dominate) · A continent’s share of endemics | — | good |
| **World Checklist of Vascular Plants** (Kew) | Accepted plant species by family | https://www.catalogueoflife.org/data/dataset/2232 · paper https://pmc.ncbi.nlm.nih.gov/articles/PMC8363670 | CC BY; GBIF or Kew download | Continuously updated | A plant family’s share of all flowering-plant species · A region’s share of endemics | — | good |
| **IUCN Red List via OWID** | Threatened species by group (IUCN Table 1a) | https://ourworldindata.org/grapher/number-species-threatened | CC BY (OWID); IUCN terms | 2025-1 | A group’s share of all threatened species · A group’s share of species assessed | — | good |
| **GBIF** | 2.5bn+ occurrence records | https://www.gbif.org/ | CC0, CC BY or CC BY-NC per dataset | Live | A country’s share of GBIF bird records · A kingdom’s share of occurrences | — | niche (**unverified**) |

---

### 5. People, language, politics

| Source | What it is | Link | Licence / access | Coverage | Example questions | Near 10% | Rating |
|---|---|---|---|---|---|---|---|
| **ONS Census 2021, country of birth** | Usual residents of E&W by country of birth (Nomis TS004/TS012) | https://www.ons.gov.uk/peoplepopulationandcommunity/populationandmigration/internationalmigration/bulletins/internationalmigrationenglandandwales/census2021 | OGL | 2021 | A country’s share of non-UK-born residents of England & Wales · A main language’s share of non-English speakers · A religion’s share | Non-UK-born 10.0m: **India 920k (9.2%)**, Poland 743k (7.4%), Pakistan 624k (6.2%) (seen) | great |
| **ParlGov** | Parties, elections and cabinets for 37 EU and OECD democracies | https://parlgov.org/data-info/ · https://datahub.io/core/parlgov | CC0 | 1900 to June 2023 (seen) | A party family’s share of cabinet seats in Europe · A country’s share of elections held since 1945 · A party family’s share of votes | — | good |
| **MIT Election Data + Science Lab** | US presidential, Senate and House returns by state, county and precinct | https://electionlab.mit.edu/data | Harvard Dataverse, CC0 or CC BY | 1976–2024 | A state’s share of US presidential votes cast in 2024 · A county’s share of a state’s votes | 2022 House: **California 9.6%** of votes (computed, from TT 2023-11-07) | good |
| **SSA baby names** | All US names with 5+ births, by year and state | https://www.ssa.gov/oact/babynames/limits.html | US public domain | 1880–2025 (seen) | An initial’s share of US girls born in 2025 · A name’s share of boys in Texas | — | good |
| **V-Dem v15** | Democracy indicators by country and year | https://v-dem.net/data/the-v-dem-dataset/ | CC BY-SA | 1789–2024 | A region’s share of the world’s liberal democracies · A regime type’s share of countries | — | niche |
| **UNESCO Intangible Cultural Heritage** | 903 inscribed elements across 161 countries (seen) | https://ich.unesco.org/en/lists | Public listing (scrape) | 2025 | A country’s share of UNESCO intangible heritage elements · A domain’s share | — | good |
| **FrequencyWords** (hermitdave) | Word frequencies from OpenSubtitles in 60+ languages | https://github.com/hermitdave/FrequencyWords | MIT / CC BY-SA | 2016 and 2018 | A word’s share of English subtitle words · A letter’s share of first letters of the top 10,000 words | — | niche |
| **Wikipedia language editions** | Article counts per edition | https://meta.wikimedia.org/wiki/List_of_Wikipedias | CC BY-SA | Live | A language edition’s share of all Wikipedia articles | — | good (**unverified**: the fetch failed) |

---

### 6. Film, TV, music, video and games

| Source | What it is | Link | Licence / access | Coverage | Example questions | Near 10% | Rating |
|---|---|---|---|---|---|---|---|
| **IMDb non-commercial datasets** | title.basics, ratings, principals and crew (TSV) | https://developer.imdb.com/non-commercial-datasets (redirects to data.imdb.com) | Personal and non-commercial use only | Daily | A genre’s share of feature films on IMDb · A decade’s share of films rated 8+ · A title type’s share | — | great, but check the licence (**unverified**: the fetch was blocked) |
| **Global YouTube Trending 2022–2025** (Illinois Databank) | 726,627 trending videos across 104 countries, with category | https://databank.illinois.edu/datasets/IDB-9307654 | Licence not stated on the page | July 2022 to June 2025 (seen) | A category’s share of UK trending videos · A country’s share of globally trending videos · A language’s share | — | great |
| **MusicBrainz dumps** | Artists, releases, recordings and areas | https://musicbrainz.readthedocs.io/en/latest/musicbrainz_database/download.html | Core is CC0; derived data CC BY-NC-SA | Twice weekly (seen) | A country’s share of artists in MusicBrainz · A release type’s share · A decade’s share of releases | — | good (heavy to process) |
| **Steam games** (FronkonGames on Hugging Face) | 148,909 Steam games from the Steam API and SteamSpy | https://huggingface.co/datasets/FronkonGames/steam-games-dataset | MIT (seen) | Recent | A genre’s share of games on Steam · A publisher’s share of Steam releases · A release year’s share | — | good |
| **MTGJSON** | Every Magic: The Gathering card in JSON and CSV | https://mtgjson.com/ · https://github.com/mtgjson/mtgjson | MIT code; data free | Current sets | A colour’s share of Magic cards · A card type’s share · A rarity’s share | — | good |
| **HearthSim hsdata** | Hearthstone card definitions (CardDefs.xml) | https://github.com/HearthSim/hsdata | Free (Blizzard data) | Current | A class’s share of collectible Hearthstone cards | Neutral 25.3%, then each class about 7% (computed), so no 10% answer | niche |
| **FiveThirtyEight, unused folders** | steak-survey, tarantino, hip-hop-candidate-lyrics, avengers, pulitzer, star-wars-survey, food-world-cup, nfl-fandom and others | https://github.com/fivethirtyeight/data | CC BY 4.0 | 2014–2024 | A doneness’s share of Americans’ steak orders · A Tarantino film’s share of his on-screen swearing · A candidate’s share of hip-hop lyric mentions | Steak: medium-rare 38.3%, medium 30.5%, medium-well 17.3%, **well done 8.3%**, rare 5.3%. Tarantino: Pulp Fiction 27.5%, Reservoir Dogs 24.7%, Jackie Brown 21.6%, Django 15.4% (computed) | good |
| **Spotify Charts archives** | Daily Top 200 by country | https://zenodo.org/records/5675872 and similar mirrors | Varies | Mostly 2017–2021 | An artist’s share of UK Top 200 streams in a year | — | niche (**unverified**) |

---

### 7. Trade, economy and Our World in Data

| Source | What it is | Link | Licence / access | Coverage | Example questions | Near 10% | Rating |
|---|---|---|---|---|---|---|---|
| **Atlas of Economic Complexity** (Harvard Growth Lab) | Bilateral trade by product (HS92, HS12, HS22, SITC) | https://atlas.hks.harvard.edu/data-downloads/ | Free, cite the source; GraphQL API | SITC 1962 to present, HS92 1995 to present (seen) | A country’s share of world coffee exports · A country’s share of world car exports · A product’s share of Germany’s exports | — | great |
| **OWID grapher charts** (non-energy and non-CO₂) | Thousands of charts, each with a CSV download | e.g. https://ourworldindata.org/grapher/fish-seafood-production · https://ourworldindata.org/grapher/capture-fishery-production | CC BY 4.0 | Varies (fish to 2023) | A country’s share of world fish and seafood production · A country’s share of world meat production · A country’s share of the world’s refugees hosted | — | great (the table values do not render in WebFetch; download the CSV) |
| **World Bank WDI** (beyond population and GDP) | 1,400 indicators | https://data.worldbank.org/indicator/ER.FSH.CAPT.MT | CC BY 4.0, API | To 2024 or 2025 | A country’s share of world forest area · A country’s share of world arable land · A country’s share of remittances received | — | good |
| **UN Comtrade** | Official UN trade database | https://comtradeplus.un.org/ | Free with registration; limited preview without a key | To 2025 | A country’s share of world wine imports · A country’s share of UK imports | — | good (**unverified**; the Atlas is easier) |
| **datasets/co2-fossil-by-nation** | CDIAC fossil CO₂ by nation and fuel | https://github.com/datasets/co2-fossil-by-nation | ODC-PDDL | 1751–2014 | A country’s share of cumulative coal emissions to 2014 | — | niche (overlaps OWID co2) |

---

### 8. Food

| Source | What it is | Link | Licence / access | Coverage | Example questions | Near 10% | Rating |
|---|---|---|---|---|---|---|---|
| **Open Food Facts** | 3m+ products with brand, country, Nutri-Score and NOVA | https://world.openfoodfacts.org/data · Parquet at https://huggingface.co/datasets/openfoodfacts/product-database | ODbL | Daily | A country’s share of Open Food Facts products · A Nutri-Score grade’s share of UK products · A brand’s share of UK products | — | good (**unverified**: the shell could not reach it) |

FAOSTAT is not listed because the bank already uses fao.org/faostat, and statisticsoftheworld crop pages built on FAO data.

---

### Notes

- **Blocked fetches** (WebFetch timed out waiting for permission or the site was unreachable): meta.wikimedia.org/wiki/List_of_Wikipedias, data.imdb.com, and the MPC MPDiscsNum page. The figures for the last of these came from Wikipedia instead.
- **Repos missing or moved:** JeffSackmann/tennis_atp and tennis_wta (404), and chadwickbureau/baseballdatabank (404).

---

### Appendix: all 316 unused TidyTuesday weeks (2018–2026)

These weeks appear in a year readme but in no source link. "Bring your own data" weeks are excluded.

- **2018:** 04-03 US Tuition Costs · 04-10 NFL Positional Salaries · 04-17 Global Mortality · 04-24 Australian Salaries by Gender · 05-01 ACS Census Data (2015) · 05-08 Global Coffee Chains · 05-15 Star Wars Survey · 05-22 US Honey Production · 05-29 Comic book characters · 06-05 Biketown Bikeshare · 06-12 FIFA World Cup Audience · 06-19 Hurricanes & Puerto Rico · 06-26 Alcohol Consumption · 07-03 Global Life Expectancy · 07-10 Craft Beer USA · 07-17 Exercise USA · 07-24 p-hack-athon collaboration · 07-31 Dallas Animal Shelter FY2017 · 08-07 Airline Safety · 08-14 Russian Troll Tweets · 08-21 California Fires · 08-28 NFL Stats · 09-04 Fast Food Calories · 09-11 Cats vs Dogs (USA) · 09-18 US Flights or Hypoxia · 09-25 Global Invasive Species · 10-02 US Births · 10-09 US Voter Turnout · 10-16 College Major & Income · 10-30 R and R package downloads · 11-13 Malaria Data · 11-27 Baltimore Bridges · 12-04 Medium Article Metadata · 12-18 Cetaceans Data
- **2019:** 01-01 #Rstats & #TidyTuesday Tweets · 01-08 TV's Golden Age · 01-22 Incarceration Trends · 02-05 House Price Index & Mortgage Rates · 02-12 Federal R&D Spending · 02-26 French Train Delays · 03-05 Women in the Workplace · 03-12 Board Games · 03-19 Stanford Open Policing Project · 03-26 Seattle Pet Names · 04-02 Seattle Bike Traffic · 04-16 The Economist Data Viz Mistakes · 04-30 Chicago Bird Collisions · 05-07 Global Student to Teacher Ratios · 05-21 Global Plastic Waste · 07-16 R4DS Membership · 07-30 Video Games · 08-27 Simpsons Guest Stars · 09-03 Moore's Law · 09-10 Amusement Park Injuries · 09-24 School Diversity · 10-01 All the Pizza · 10-08 Powerlifting · 11-05 Bike & Walk Commutes · 11-12 CRAN Code · 11-26 Student Loan Debt · 12-03 Philly Parking Tickets · 12-10 Replicating plots in R
- **2020:** 01-07 Australian Fires · 01-28 San Francisco Trees · 02-04 NFL Attendance · 02-11 Hotel Bookings · 02-25 Measles Vaccination · 03-03 NHL Goals · 03-10 College Tuition, Diversity, and Pay · 03-17 The Office · 03-24 Traumatic Brain Injury · 03-31 Beer Production · 04-21 GDPR Violations · 06-02 Marble Races · 06-09 African-American Achievements · 06-16 African-American History · 06-23 Caribou Locations · 06-30 Claremont Run of X-Men · 07-21 Australian Animal Outcomes · 07-28 Palmer Penguins · 08-04 European Energy · 08-18 Extinct Plants · 08-25 Chopped · 09-01 Global Crop Yields · 09-15 Gov Spending on Kids · 09-29 Beyonce & Taylor Swift Lyrics · 10-06 NCAA Women's Basketball · 10-13 `datasauRus` dozen · 10-20 Great American Beer Festival Data · 10-27 Canadian Wind Turbines · 11-10 Historical Phones · 11-17 Black in Data · 11-24 Washington Trails · 12-01 Toronto Shelters · 12-08 Women of 2020 · 12-15 Ninja Warrior · 12-22 Big Mac Index
- **2021:** 01-19 Kenya Census · 02-02 HBCU Enrollment · 02-09 Wealth and Income · 02-16 W.E.B. Du Bois Challenge · 02-23 Employment and Earnings · 03-09 Bechdel Test · 03-23 UN Votes · 03-30 Makeup Shades · 04-13 US Post Offices · 04-27 CEO Departures · 05-04 Water Access Points · 05-11 US Broadband · 05-18 Ask a Manager Salary Survey · 06-01 Survivor TV Show · 06-08 Great Lakes Fish · 06-15 WEB Du Bois and Juneteenth · 06-22 Public Park Access · 07-20 US Droughts · 08-10 BEA Infrastructure Investment · 08-17 Star Trek Voice Commands · 08-24 Lemurs · 08-31 Bird Baths · 09-28 NBER Papers · 10-05 Registered Nurses · 11-02 Making maps with R · 11-09 Learning with `afrilearndata` · 11-16 `#BlackInDataWeek` 2021 · 11-23 Dr. Who · 11-30 World Cup Cricket · 12-14 Spice Girls · 12-21 Starbucks drinks
- **2022:** 02-01 Dog breeds · 02-08 Tuskegee Airmen · 02-15 `#DuBoisChallenge2022` · 02-22 World Freedom index · 03-08 Erasmus student mobility · 03-15 CRAN/BIOC Vignettes · 03-22 Baby names · 03-29 Collegiate Sports Budgets · 04-05 Digital Publications · 04-12 Indoor Air Pollution · 04-19 Crossword Puzzles and Clues · 04-26 Kaggle Hidden Gems · 05-03 Solar/Wind utilities · 05-31 Company reputation poll · 06-07 Pride Corporate Accountability Project · 06-14 US Drought · 06-21 Juneteenth · 06-28 UK Gender pay gap · 07-05 San Francisco Rentals · 08-02 Oregon Spotted Frog · 08-16 Open Source Psychometrics · 08-23 CHIP dataset · 08-30 Pell Grants · 09-20 Hydro Wastewater plants · 10-04 Product Hunt products · 10-11 Ravelry data · 10-18 Stranger things dialogue · 11-08 Radio Stations · 11-15 Web page metrics · 12-06 Elevators · 12-13 Monthly State Retail Sales · 12-20 Weather Forecast Accuracy · 12-27 Star Trek Timelines
- **2023:** 01-10 Bird FeederWatch data · 01-24 Alone data · 01-31 Pet Cats UK · 02-07 Big Tech Stock Prices · 02-14 Hollywood Age Gaps · 02-28 African Language Sentiment · 03-07 Numbats in Australia · 03-14 European Drug Development · 03-21 Programming Languages · 03-28 Time Zones · 04-04 Premier League Match Data · 04-11 US Egg Production Data · 04-18 Neolithic Founder Crops · 05-02 The Portal Project · 05-09 Childcare Costs · 05-23 Central Park Squirrels · 06-06 Energy · 06-13 Studying African Farmer-Led Irrigation Survey · 06-27 US Populated Places · 07-04 Historical Markers · 07-11 Global Surface Temperatures · 07-18 GPT detectors · 07-25 Scurvy · 08-01 US States · 08-08 Hot Ones Episodes · 08-15 Spam E-mail · 08-29 Fair Use · 09-05 Union Membership in the United States · 09-19 CRAN Package Authors · 09-26 Roy Kent F**k count · 10-03 US Government Grant Opportunities · 10-24 Patient Risk Profiles · 10-31 Horror Legends · 11-07 US House Election Results · 11-14 Diwali Sales Data · 11-21 R-Ladies Chapter Events · 11-28 Doctor Who Episodes · 12-05 Life Expectancy · 12-19 Holiday Episodes · 12-26 R Package Structure
- **2024:** 01-16 US Polling Places 2012-2020 · 01-30 Groundhog predictions · 02-06 World heritage sites · 02-20 R Consortium ISC Grants · 02-27 Leap Day · 03-05 Trash Wheel Collection Data · 03-12 Fiscal Sponsors · 03-19 X-Men Mutant Moneyball · 03-26 NCAA Men's March Madness · 04-02 Du Bois Visualization Challenge 2024 · 04-09 2023 & 2024 US Solar Eclipses · 04-16 Shiny Packages · 04-30 Worldwide Bureaucracy Indicators · 05-28 Lisa's Vegetable Garden Data · 06-11 Campus Pride Index · 06-18 US Federal Holidays · 06-25 tidyRainbow Datasets · 07-02 TidyTuesday Datasets · 07-09 David Robinson's TidyTuesday Functions · 07-23 American Idol data · 07-30 Summer Movies · 08-27 The Power Rangers Franchise · 09-03 Stack Overflow Annual Developer Survey 2024 · 09-10 Economic Diversity and Student Outcomes · 10-08 National Park Species · 10-15 Southern Resident Killer Whale Encounters · 10-22 The CIA World Factbook · 10-29 Monster Movies · 11-05 Democracy and Dictatorship · 11-12 ISO Country Codes · 11-19 Bob's Burgers Episodes · 11-26 U.S. Customs and Border Protection (CBP) Encounter Data · 12-03 National Highways Traffic Flow · 12-10 The Scent of Data - Exploring the Parfumo Fragrance Dataset · 12-17 Dungeons and Dragons Spells (2024) · 12-31 James Beard Awards
- **2025:** 01-14 posit::conf talks · 01-28 Water Insecurity · 02-11 CDC Datasets · 02-18 Agencies from the FBI Crime Data API · 02-25 Academic Literature on Racial and Ethnic Disparities in Reproductive Medicine in the US · 03-11 Pixar Films · 03-18 Palm Trees · 03-25 Text Data From Amazon's Annual Reports · 04-01 Pokemon · 04-08 Timely and Effective Care by US State · 04-15 Base R Penguins · 04-22 Fatal Car Crashes on 4/20 · 04-29 useR! 2025 program · 05-06 National Science Foundation Grant Terminations under the Trump Administration · 05-13 Seismic Events at Mount Vesuvius · 05-20 Water Quality at Sydney Beaches · 06-10 U.S. Judges and the historydata R package · 06-17 API Specs · 06-24 Measles cases across the world · 07-01 Weekly US Gas Prices · 07-08 The xkcd Color Survey Results · 07-15 British Library Funding · 07-22 MTA Permanent Art Catalog · 07-29 What have we been watching on Netflix? · 08-05 Income Inequality Before and After Taxes · 08-12 Extreme Weather Attribution Studies · 08-19 Scottish Munros · 09-02 Australian Frogs · 09-09 Henley Passport Index Data · 09-30 Crane Observations at Lake Hornborgasjön, Sweden (1994–2024) · 10-07 EuroLeague Basketball · 10-14 World Food Day · 10-21 Historic UK Meteorological & Climate Data · 10-28 Selected British Literary Prizes (1990-2022) · 11-04 Lead concentration in Flint water samples in 2015 · 11-11 WHO TB Burden Data: Incidence, Mortality, and Population · 11-25 Statistical Performance Indicators · 12-02 Can an exploding snowman predict the summer season? · 12-09 Cars in Qatar · 12-30 Christmas Novels
- **2026:** 01-13 The Languages of Africa · 01-20 Astronomy Picture of the Day (APOD) Archive · 01-27 Brazilian Companies · 02-03 Edible Plants Database · 02-10 The 2026 Winter Olympics! · 02-17 Agricultural Production Statistics in New Zealand · 02-24 Science Foundation Ireland Grants Commitments · 03-03 Golem Grad Tortoise Data · 03-10 How likely is 'likely'? · 03-17 Salmonid Mortality Data · 03-24 One Million Digits of Pi · 03-31 Coastal Ocean Temperature by Depth · 04-14 Bird Sightings at Sea · 04-28 US Agricultural Tariffs · 05-05 Italian industrial production · 05-19 State of Crossref metadata by member country · 05-26 Sustainable Energy for All · 06-02 European Parenting Leave Policies · 06-16 UK Baby Names · 06-23 Papal Encyclicals: Industrial Revolution vs. AI Revolution · 06-30 Wreck Inventory of Ireland · 07-14 Many penguins · 07-21 Near-Death Experiences (NDERF) · 07-28 Ecotourism · 08-04 Basotho Wool · 08-11 the Palomar Spectroscopic Survey of Nearby Galaxies · 08-18 IELTS exam results · 08-25 Country Music Lyrics · 09-08 The Cappuccino Index · 09-22 Average share of green areas across cities · 09-29 Health metrics in urban centres worldwide · 10-06 Avocado Oil Authenticity · 10-20 Which College Majors Are Safest From AI (and Do They Pay)? · 10-27 IKEA Sofas and Their Swedish Places · 11-03 Grambank · 11-10 evidence-graded power rankings of fictional characters · 11-17 Cholesterol and Mortality in US Adults · 12-08 Shelter lifesaving by state in 2025 · 12-15 Time magazine Person of the Year

---

## (f) Open action points for Cameron

1. **Merge `morning-fixes`.** It's on GitHub: https://github.com/cmcneill-9010/9010/tree/morning-fixes (9 commits, index.html only). Open https://github.com/cmcneill-9010/9010/compare/main...morning-fixes, press **Create pull request**, then **Merge**. Then do a quick two-phone test on the live site: host, join, lock a picked phone's screen and come back. The overnight task keeps committing bank changes to main, but those don't touch index.html, so there should be no conflicts.
2. **Review the overnight batch:** `pending/overnight-2026-12-22.json` (98 questions from 8 runs at the time of writing). `pending/overnight-review.md` wasn't in the repo yet when I wrote this; the overnight task may still add it. **Decide whether Pokémon and gaming questions stay.** By a rough keyword count, about 40 of the 98 are Pokémon or video games.
3. **Game reports.** `config.js` still has `window.NINETY_FEEDBACK_URL = null`. Follow `SETUP-FEEDBACK.md`: make the Sheet, add the Apps Script, deploy it as a Web app with access for Anyone, and paste the `/exec` link into config.js. Send me the `/exec` link and the Sheet link if you'd like me to wire it in and check it.
4. **Copyright name.** The README, the meta tag and the footer say "© 2026 C. McNeill", not "Cameron" alone. Tell me if you want your full name there instead; it's a two-line change.
5. **Supabase redirect URL.** I couldn't check it, and nobody has signed in yet. In Supabase, go to Authentication → URL Configuration. Set the Site URL to `https://cmcneill-9010.github.io/9010/` and add the Redirect URL `https://cmcneill-9010.github.io/9010/**`. Then send yourself a sign-in link and check it comes back to the game.
6. **New: two rule calls.** The +20 penalty (bug 3) and whole-number rounding (bug 4). Tell me what you want and I'll make the change.
7. **New: choose which data sources to build next** from (e). I'd start with the top three.
