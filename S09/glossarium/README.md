# S09 — Nallino's Glossarium (Part II pp. 319–358)

Nallino's *Glossarium* of al-Battānī's technical vocabulary: Arabic headwords, often vowelled, with their Latin, Greek and Arabic explanations and with references to the pages and lines of the Arabic text (Part III), printed in Arabic-Indic numerals. The edition is diplomatic and line-anchored, in the format of the S07 edition of the notes on the tables: every printed line is one line of the edition, with its hyphenation, its punctuation, its letter-spaced names and its italics, and every line has a stable anchor.

The transcription is complete: pp. 319–358, from the title page of the glossary (p. 319) to the short rule that closes it (p. 358), with the introduction (pp. 319–321) and the entries from ابد to يوم; 40 printed pages, 1,690 anchored lines, 488 observations on the print.

## Read

- [Part II pp. 319–358](p2_glossarium.pdf).

## Files

| File | Content |
|---|---|
| `pages/AB01-PDF####.txt` | The transcription of one printed page (master PDF page = printed page + 449). The format is described at the head of `build_glossarium.py`. |
| `build_glossarium.py` | Builds `p2_glossarium.tex`, the page records and the anchor list from the page files. It is the engine of `S07/adnotationes/build_adnotationes.py`, with the Arabic-Indic numerals set in the Arabic font, overlined letters of figures, a short rule of a given length, and the lines set at their printed baselines (`@baselines`, `@noterule`). |
| `records/AB01-PDF####.json` | One record per page in the S02 schema: the body and the footnote columns, line by line, with anchors, the TeX of each line and the transcription. Observations on the print are kept in `observations`. |
| `anchors.tsv` | Every printed line: anchor, printed page, section, transcription. |
| `check_observations.py` | Checks the line numbers named in the observations against the transcribed lines. |
| `fonts/NallinoSigns.otf` | The zero sign of the tables. |

## Conventions

- Anchors: `AB01-PDF0768-body-L004` is line 4 of the body of master PDF page 768 (printed p. 319); `notes_left`, `notes_right` and `notes` are the footnote columns.
- Each entry begins at the left margin with its Arabic headword, usually the unvowelled root, then a dash and the vowelled forms; its continuation lines are indented as printed (21.2 PDF points), and a paragraph that begins inside an entry by twice that (p. 345). The entries are anchored per page (`AB01-PDF0771-body-E01`, ...).
- Arabic is transcribed with the vowel signs, shaddas and sukūns that are printed. The page references to the Arabic text are transcribed in the Arabic-Indic digits of the print (U+0660–0669, ٢٥٦ = 256), most significant digit first; the line numbers printed beside them as small figures are transcribed as subscripts. The 3 of these figures often prints with its terminals touching the middle stroke and the bowl, so that it shows one or two narrow closed counters; it is told from the 8, whose two counters are round, and from the 9, whose single counter is a tall oval, by comparison with the sorts of the same page at 2,400–4,800 dpi (pp. 323, 324, 334, 340, 348, 349).
- The Arabic type casts a final hamza with its dammatan or its damma as one sort, with two small loops or one on its head (جُزْءٌ, أدِلَّاءُ, p. 331); these are transcribed ءٌ and ءُ. The sorts are told apart by their size: the plain hamza is about 3.9 by 3.2 points, the hamza with a damma 3.7 by 5.2, the hamza with a dammatan 4.1–4.8 by 5.5–5.8.
- The type sets a damma over a shadda laid flat: a round head at its right end with a thin tail (الشُّجَاعُ, جَنُوبِيُّ, p. 340; أَفُلُّن, p. 322). It is about as large as a fatha (3.9 by 2.0 points) and is told from it by the head; a fatha is a straight stroke.
- Hebrew is transcribed with the points that are printed (none, except in «الמִצְווֹת», p. 334, where the Hebrew word stands with the Arabic article inside an Arabic quotation and is set in the Hebrew font within the Arabic run).
- The waṣla that the type prints over the alif of a connecting hamza (فٱضْرِبْها, p. 320; الٱسْتِوَاء, pp. 330 and 339) is transcribed ٱ.
- Persian quotations (p. 335) keep the letters of the print: پ and چ, the final yāʾ without dots as ى, and the gāf, which the type prints as kāf with three dots above, as ڭ.
- Elongated joins (kashīda) are not transcribed, as in S07; the observations record them. A vowel sign printed over a join is given to its letter.
- Each Arabic example is a run read from the right inside the Latin text, which runs from the left. An example broken at the end of a line has its first words at the right end of that line and its last words at the beginning of the next; each line gives its own words in reading order. The full stop after an Arabic quotation follows the run in the order of the Latin text, so where the quotation fills its last line the full stop stands at the right end of that line (p. 338).
- The vowel signs open the printed lines unevenly. Each page file gives the printed baselines of its lines (`@baselines`, measured on the scan) and the position of the rule over the notes (`@noterule`); the build sets every line there. Where the scan is skewed, a line's baseline is measured at its middle, and a short line's at its text.
- Greek, Arabic, Syriac and Hebrew words, numbers and diacritics are read on enlarged images of the scan (up to 3,000 dpi).
- The Greek type has two sorts of theta, θ and ϑ; each is transcribed as printed. It casts ὁ (omicron with the rough breathing) as one sort that resembles δ (ὁ Κρατήρ, ὁ Βοώτης, ὁρίζων), with the head turned to the right, and ὀ (with the smooth breathing) as a like sort with the head turned to the left (ὀρϑῆς, p. 330); they are transcribed ὁ and ὀ. The sorts of ε and α with a breathing follow the same rule: ἑ (ἑσπερία, ἑῴα) has the head of the breathing opening to the right, ἀ (ἀνατολή, ἀπηλιώτης) to the left (pp. 346-347). A breathing printed before a capital is given with the capital (Ἀρκτοφύλαξ, p. 347).
- The rule over the footnotes is printed 115 points (40.6 mm) long and centred; the edition sets it so.
- The zero sign of the tables, which Nallino also prints inside Arabic quotations (p. 328), is transcribed `{0}` and set in `fonts/NallinoSigns.otf`.
- The signs of the Sun and the Moon (p. 338) are transcribed ⊙ and ☾, as in the Adnotationes (S07).
- A reversed apostrophe (head on top, tail down to the right) is transcribed ‛ where it is printed: for the hamza of al-Bannā‛ and as the closing mark of an Arabic quotation (p. 345). The ordinary apostrophe ’ has its tail down to the left.
- A reading that departs from what one expects is kept as printed and described in the page record (for example «الحاصّة» printed without the dot of the khāʾ on p. 328).

**The addenda of Part II.** The Addenda et emendanda printed in the front matter of Part II (p. XXX) that concern these pages are recorded as observations on the pages they concern, with what was checked, and every entry is routed in [S05/versio/corrigenda_routing.tsv](../../S05/versio/corrigenda_routing.tsv); the printed text is kept.

## Rebuild

```
python build_glossarium.py
xelatex p2_glossarium.tex
```

The fonts are those of S07: Linux Libertine O, Amiri, FreeSerif, Frank Ruhl Hofshi, Segoe UI Historic, Ebrima and Noto Serif.

This is not a human proofread.

## Corrections of 22 December 2026

The text was compared line by line with two OCR texts of the scan, and every place where neither reads as this edition does was looked at on the enlarged scan. Every Arabic and Greek passage was compared with the print, enlarged, beside the typeset page; the page and line numbers of the references were checked against the Arabic text (Part III), and those that differ were looked at again. The corrections, with the text before and after, are in [scan_corrections_20261222.tsv](scan_corrections_20261222.tsv). Several remarks that called a word misprinted were themselves misreadings and have been taken out. The comparison and the corrections were made by AI: Claude Opus 5.6 (Anthropic) at effort max.
