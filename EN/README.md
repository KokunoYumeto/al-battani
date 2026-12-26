# al-Battānī, *al-Zīj al-Ṣābiʾ* — an English translation

An English translation of the canons of al-Battānī's *Zīj*: the list of the 57 chapters and the chapters themselves, translated from the Arabic text as Nallino printed it in Part III of his edition (Rome, 1899), which this repository transcribes line by line in [S10](../S10/textus/), [S11](../S11/textus/) and [S12](../S12/textus/). We know of no other complete translation of the *Zīj* into a modern language; Nallino translated it into Latin (Part I, Milan, 1903). The chapters were translated anew on 24 December 2026: [how, and with which instruction](voice/).

## What the translation aims at

The English should say everything the Arabic says, and let al-Battānī speak as he would today. Concretely:

- **Every sentence is translated.** Nothing is summarised or left out, and no explanation is worked into the text. Every number, example and step of a procedure stands as al-Battānī gives it. Each paragraph of the English carries the anchors of the Arabic lines it translates. A script checks that every line of the Arabic text is covered once.
- **His voice.** The same person, with the same temper, in the English that people use now. His images stay, a long sentence that climbs is left to climb, and he sounds as formal as he meant to sound, no more and no less. Nothing is made simpler than it is, and nothing is added. Mathematical statements keep their form: «multiply it by itself» stays a multiplication, and a sine is «half the chord of twice the arc» where he defines it so.
- **Exact technical terms, used consistently.** One English term for each Arabic term, recorded in [glossary.tsv](glossary.tsv) with Nallino's Latin equivalent and, where one was found, a place in a standard work in English that uses the term or explains the thing (see [The works cited in the glossary](#the-works-cited-in-the-glossary)). Where an English term is not self-explanatory, the glossary says what it means. The standard modern name is used where it means exactly the same thing: «the ecliptic» for *falak al-burūj*, «the equator» for *falak muʿaddil al-nahār*. A literal rendering is used where al-Battānī's notion differs from the modern one: «the horizontal shadow» and «the vertical shadow» for *al-ẓill al-mabsūṭ* and *al-ẓill al-qāʾim*, not cotangent and tangent.
- **Numbers as he writes them.** Numbers that he writes in words stand in words, numbers that he writes in the letters of the alphabet stand in figures with their units (176° 51′). Sexagesimal fractions keep their places as written (minutes, seconds, thirds).
- **Figures.** The figures are redrawn from the measurements made for the Arabic edition, at the printed size and in the printed orientation. Their letters are transliterated (ا A, ب B, ج G, د D, ه H, و W, ز Z, ح Ḥ, ط Ṭ, ي Y, ك K, ل L, م M, ن N, س S, ع ʿ, ف F, ص Ṣ, ق Q, ر R, ش Sh, ت T, ث Th, خ Kh, ذ Dh, ض Ḍ, ظ Ẓ, غ Gh, and لا, lām-alif, LA), and the words on them are translated. Dark halves are hatched as printed. A figure that fills most of a page stands at the top of a page, with its notes under it.
- **Brackets.** Words in square brackets are supplied: by Nallino in the Arabic, or where a word has dropped out.
- **Notes, kept apart from the text.** Quotations from the Qurʾān are identified in notes. A note also records where Nallino corrects the Arabic and the translation follows him, where the translation corrects a misprint that his corrigenda do not list, where it reads the Arabic differently from Nallino, and where the reckoning shows a slip of the text: the English keeps the slip, and the note says what is right. Corrections that concern only the grammatical form of a word, and do not change the English, are not noted. Pages and lines are cited by Nallino's page numbers and his marginal line numbers, which his corrigenda also use.

## Sources and checks

- **The text translated:** Nallino's Arabic text (Part III), with his apparatus of the readings of the Escorial codex and his list of corrections. Where his corrigenda correct a misprint, the translation follows the correction and says so in a note.
- **Nallino's Latin translation** (Part I, transcribed here in [S02](../S02/), [S03](../S03/versio/) and [S04](../S04/versio/)) is the authoritative check on the meaning, sentence by sentence. Its margins give the pages of the Arabic text, so the two can be aligned chapter by chapter. His footnotes also report the readings of the twelfth-century Latin version of Plato of Tivoli wherever they bear on the text. His commentary (the *Adnotationes*, from Part I p. 151) and his Arabic–Latin glossary (Part II, transcribed in [S09](../S09/glossarium/)) explain the technical terms. Nallino's Latin is a check, not a model. Its phrasing is not carried over, and where the translation departs from his reading, a note gives the reason.
- **The medieval Latin and Castilian versions.** These are Plato of Tivoli's *De motu stellarum*, printed in 1537 and 1645, and the thirteenth-century Castilian *Cánones*. They are consulted through Nallino's notes. No free scan of the printed Latin has been found yet.
- The notes cite the *Almagest* by book and chapter as in Heiberg's edition and Toomer's translation. Nallino cites Halma's edition, whose chapters of Book I are numbered differently.
- [tools/sources.py](tools/sources.py) writes, for any chapter, the Arabic lines and Nallino's Latin of the same chapter in reading order. This is the working view for translating and checking a chapter.

The first English was made chapter by chapter in October 2026: each paragraph was compared with Nallino's Latin, and every number with the Arabic. The new English was made from the Arabic in one go and read whole beside the Arabic and beside the first; the steps are in [voice/](voice/).

**God or Allah.** We were not sure whether the English should say “God” or “Allah”. It says “God”, because the translation that we preferred as a whole, among five trials, says so; in shāʾ Allāh stays, as “inshallah”. If you know more about this than we do, please tell us, in [an issue](https://github.com/KokunoYumeto/al-battani/issues). We are happy to change it to whatever is right.

## The works cited in the glossary

The column «reference» gives the place(s) in Nallino's Arabic *Zīj* (Part III, pp. 1–279), followed by premodern Arabic definitions or parallels (verified verbatim in [old_readers/old_readers_ar.tsv](old_readers/old_readers_ar.tsv)) and/or a standard English work. Where a cited English work uses another word than this translation, that word stands in brackets.

- **van Dalen:** Benno van Dalen, *Ptolemaic Tradition and Islamic Innovation: The Astronomical Tables of Kūshyār ibn Labbān* (Ptolemaeus Arabus et Latinus, Texts 2), Turnhout: Brepols, 2021. Open access at [ptolemaeus.badw.de](https://ptolemaeus.badw.de/publications). Cited from its glossary of Arabic terms, pp. 553–565.
- **Wright:** al-Bīrūnī, *The Book of Instruction in the Elements of the Art of Astrology*, translated by R. Ramsay Wright, London: Luzac, 1934. Cited by section.
- **Sachau:** al-Bīrūnī, *The Chronology of Ancient Nations*, translated by C. Edward Sachau, London, 1879.
- **Dreyer:** J. L. E. Dreyer, *History of the Planetary Systems from Thales to Kepler*, Cambridge University Press, 1906.
- **Allen:** Richard Hinckley Allen, *Star-Names and Their Meanings*, New York, 1899.
- **Arabic editions cited in the glossary:** Nallino's Arabic text and tables (*Opus astronomicum*, Part III, Milan, 1899); al-Khalīl, *Kitāb al-ʿAyn* (ed. al-Makhzūmī & al-Sāmarrāʾī, 8 vols., Dār wa-Maktabat al-Hilāl); al-Ḥajjāj, *al-Majisṭī* (MS Leiden UB Or. 680) and Isḥāq–Thābit, *Iṣlāḥ al-Majisṭī* (MS Tunis 07116, Ptolemaeus Arabus et Latinus); Thābit ibn Qurra, *Tashīl al-Majisṭī* and *Sanat al-shams* (in *Œuvres d'astronomie*, ed. Morelon, Paris, 1987); al-Nayrīzī, *Sharḥ Uṣūl Uqlīdis* (ed. Besthorn & Heiberg, Copenhagen, 1897); al-Masʿūdī, *al-Tanbīh wa-l-ishrāf* (Dār al-Ṣāwī, Cairo); ʿArīb al-Qurṭubī, *Tartīb al-anwāʾ* (Dār al-Qalam, Beirut); Abū ʿAbd Allāh al-Khwārizmī, *Mafātīḥ al-ʿulūm* (ed. al-Abyārī, 2nd ed., Beirut); al-Jawharī, *al-Ṣiḥāḥ* (ed. ʿAṭṭār, 4th ed., 6 vols., Beirut, 1987); al-Marzūqī, *al-Azmina wa-l-amkina* (Dār al-Kutub al-ʿIlmiyya, Beirut); al-Bīrūnī, *al-Qānūn al-Masʿūdī* (3 vols., Hyderabad, 1954–56), *al-Tafhīm* (ed. Ḥasan, Tehran, 1318–19 SH), and *Taḥqīq mā li-l-Hind* (2nd ed., Beirut, 1983); Ibn Sīnā, *al-Shifāʾ* (Cairo, 1965); al-Rāghib al-Iṣfahānī, *al-Mufradāt* (ed. al-Dāwūdī, Damascus/Beirut, 1992); al-Ṭūsī, *Taḥrīr al-Majisṭī* and *al-Tadhkira fī ʿilm al-hayʾa*; Ibn Manẓūr, *Lisān al-ʿArab* (3rd ed., 15 vols., Dār Ṣādir, Beirut, 1994); Abū l-Fidāʾ, *Taqwīm al-buldān* (ed. Reinaud & de Slane, Paris, 1840); al-Jurjānī, *al-Taʿrīfāt* (Beirut, 1983); al-Tahānawī, *Kashshāf iṣṭilāḥāt al-funūn* (ed. Daḥrūj, 2 vols., Beirut, 1996).

## Status

**Done:** all the canons: the invocation, the list of the 57 chapters, chapters 1–57 and the eight short unnumbered chapters that follow chapter 57 in the Escorial codex (Nallino's A–H), Part III pp. 1–226; and all that Part III prints of the tables (pp. 227–279): Nallino's notice, the chronological and the geographical tables, the two figures of pp. 243 and 244, the star catalogue and the tables of the stars for the year 1211. Read [zij_en.pdf](zij_en.pdf).

**Done:** an English translation of al-Battānī's commentary on Ptolemy's *Tetrabiblos*, the whole commentary with its two tables, in [commentary/](commentary/).

**Done:** an English translation of Nallino's own Latin writing on the *Zīj* (his commentary on the canons, his notes on the tables, his prefaces, addenda, glossary and indexes), in [nallino/](nallino/). His notes under the tables of places and stars, which had been missing in full, were added on 23 December 2026: [nallino/notes_under_tables.tsv](nallino/notes_under_tables.tsv).

**Done:** the tables of Part II that Part III does not print in Arabic (Part II pp. 7–188: the weekday marks, the concordance of the eras, the mean motions, the syzygies, the spherical tables, the equations, the eclipses, the parallaxes, the planets, their stations, latitudes and apparitions, the revolutions of the years), with English in place of Nallino's Latin heads, in [tables_part2/](tables_part2/). Read [tables_part2/tables_en.pdf](tables_part2/tables_en.pdf).

Al-Battānī's astrological history, *Kitāb fī dalāʾil al-qirānāt wa-l-kusūfāt* ([S15](../S15/historia/)), is not translated here: E. S. Kennedy, B. van Dalen, G. Saliba and J. Samsó print an English translation beside Saliba's edition of the Arabic, «Al-Battānī's Astrological History of the Prophet and the Early Caliphate», *Suhayl* 9 (2009–2010), pp. 13–148.

| File | Content |
|---|---|
| `text/C##.txt` | one file per chapter: each block of English with the anchors of the Arabic lines it translates, and its notes; the format is described at the head of `build_en.py` |
| `build_en.py`, `make_pdf.py` | check that every Arabic line of each chapter is translated once, and build the PDF deterministically |
| `tables/*.tsv`, `build_tables.py` | the English of the tables of Part III, one file per table, keyed to the rows transcribed in [S13](../S13/); `build_tables.py` checks that every row is translated once and sets the tables with their numbers from S13 |
| `alignment.tsv` | every block of the English with its Arabic lines and pages |
| `tables_part2/` | the tables of Part II that Part III does not print, with English in place of Nallino's Latin heads ([README](tables_part2/README.md)) |
| `voice/` | how the English of the chapters was made: the instruction as it was sent, the same passages under five prompts, the readings ([README](voice/README.md)) |
| `glossary.tsv` | the technical terms (380 rows): Arabic, transliteration, English, Nallino's Latin, a note, a primary-Arabic or scholarly reference (`0` uncited rows) |
| `old_readers/` | primary Arabic-to-Arabic terminology bank (`old_readers_ar.tsv`, 826 verified verbatim quotations across 120 terms and 43 premodern Arabic texts), `TRANSLATION_AUDIT.md`, `CROSS_WORK_STANDARDIZATION.md`, `cross_work_terms.tsv`, and `SUMMARY.md` |
| `tools/sources.py` | the Arabic and Nallino's Latin of a chapter side by side |
| `checks/rules.py` | numerical checks of the mathematical claims in the notes (chapters 12, 18, 24, 25, 28, 30, 32, 33, 36, 38, 39, 40, 41, 42, 43, 44, 46, 47, 48, 50, 51, 52, 53, 54, 55, 56 and 57, with the short chapters after 57, the date of the star catalogue and the latitude of the tables of 1211), with their output in `rules.out.txt` |
| `checkpoint.json` | the chapters done and a checksum over the chapter files |

## Credits

- al-Battānī: the text.
- C. A. Nallino: the edition of the Arabic text, the Latin translation and the notes (1899–1907).
- The translation of the 57 chapters and of the chapters A to H: AI-translated by GPT-6.2 Sol at reasoning effort max, read whole beside the Arabic by Claude Opus 5.6 at effort high, corrected by Claude Opus 5.6 at effort max, December 2026; primary Arabic-to-Arabic glossary verification ([old_readers/old_readers_ar.tsv](old_readers/old_readers_ar.tsv), 826 verified quotations across 120 terms and 43 premodern Arabic texts), full *Zīj* page/chapter locator verification across all 380 rows of [glossary.tsv](glossary.tsv), and targeted terminology, footnote, and cross-work al-Khwārizmī alignment fixes by Google Gemini 4 Neon at extra high effort and Google Gemini 4 Carbon at high effort, 25–26 December 2026. The translation of the tables and of Nallino's writings: AI-translated by Claude Opus 5.5 at effort max, October to December 2026, with corrections by Claude Opus 5.6 at effort max; his notes under the tables of places and stars by GPT-6.2 Sol at reasoning effort max. The notes to the chapters are by Claude Opus 5.5 and 5.6 at effort max. Generated under the coordination of Floris Alderliefste. Dedicated to the public domain (CC0 1.0).
