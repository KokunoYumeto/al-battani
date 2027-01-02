# The calculations behind the notes of January 2027

Programs in Python, without other packages. Run them in this folder; `stars_1211.py`, `stars_1211_rules.py` and `stars_1211_codex.py` read the transcriptions in [S13](../../../S13/), `visibility_of_the_planets.py` the table in [EN/tables_part2](../../tables_part2/). `four_eclipses.py` and `two_dates.py` ask the [Horizons](https://ssd.jpl.nasa.gov/horizons/) service of the Jet Propulsion Laboratory.

| Program | What it calculates |
|---|---|
| `chapters.py` | chapters 25, 28, 30, 39: the rule for a star's longitude against the exact one, the epicycles as sines, the distance of the sun for shadows of different size, the factor 18;46,50 |
| `moon_first_day.py` | chapter 41: how much the moon gains on the sun in the first day after a conjunction, by the simple and by the full theory |
| `stars_1211.py`, `stars_1211_rules.py`, `stars_1211_codex.py` | the 75 stars of the year 1211, all six columns, from the catalogue by three readings of the rules of chapter 18; the same with the uncorrected numbers of the codex; other shifts of the longitudes. Result star by star: `stars_1211.tsv` |
| `commentary.py`, `tables.py`, `small_checks.py` | the numbers of the notes to Nallino's commentary and to the tables |
| `visibility_of_the_planets.py` | which depth of the sun the tables of pp. 142 and 143 rest on, and which columns are morning and evening |
| `four_eclipses.py`, `two_dates.py` | the four eclipses of chapter 30; the sky of Julian of Laodicea and of the *Liber embadorum* |

Made by Claude Opus 5.6 (Anthropic) at effort max, 2 January 2027. CC0.
