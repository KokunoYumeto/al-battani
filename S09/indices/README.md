# S09 — Nallino's indexes (Part II pp. 359–413)

Nallino's two indexes to the edition: the *Index geographicus* (pp. 359–372) and the *Index historicus* (pp. 373–413). Each entry gives a name, often with its Arabic or Greek form transcribed in italics, and the places where it occurs: italic numbers are the places of al-Battānī's text, upright numbers those of Nallino's notes (as the introduction of p. 359 says); numbers after «II» are pages of Part II, the others of Part I. The edition is diplomatic and line-anchored, in the format of the S09 edition of the glossary: every printed line is one line of the edition, with its hyphenation, its punctuation, its letter-spaced names and its italics, and every line has a stable anchor.

The transcription is complete: pp. 359–413, the Index geographicus (pp. 359–372, the introduction and the entries from Ābaskūn to Zubeyr) and the Index historicus et rerum (pp. 373–413, its introduction and the entries from Abāqā Khān to Zuretti, closed by a short rule on p. 413): 55 printed pages, 4,828 anchored lines and 1,315 observations on the print.

## Read

- [Part II pp. 359 onward](p2_indices.pdf).

## Files

| File | Content |
|---|---|
| `pages/AB01-PDF####.txt` | The transcription of one printed page (master PDF page = printed page + 449). The format is described at the head of `build_indices.py`. |
| `build_indices.py` | Builds `p2_indices.tex`, the page records and the anchor list from the page files. It is the engine of `S09/glossarium/build_glossarium.py` with a body in two columns: `@colL` and `@colR` begin the left and the right column of a page, each with its own printed baselines, and a thin rule is set between them as printed. |
| `records/AB01-PDF####.json` | One record per page in the S02 schema: the head of the page and the two columns, line by line, with anchors, the TeX of each line and the transcription. Observations on the print are kept in `observations`. |
| `anchors.tsv` | Every printed line: anchor, printed page, section, transcription. |
| `check_observations.py` | Checks the line numbers named in the observations against the transcribed lines. |
| `fonts/NallinoSigns.otf` | The zero sign of the tables (shared with the glossary). |
| `page_disposition.tsv` | The leaves of the master scan after the last page of Part II (PDF 863-867): blank leaves and a leaf with a printed presentation statement of the Brera Observatory and the half-title of the work, both transcribed there; the Latin title pages of Part III follow (S10). |

## Conventions

- Anchors: `AB01-PDF0808-col_left-L005` is line 5 of the left column of master PDF page 808 (printed p. 359); `col_right` is the right column and `body` the head of the page (title and introduction). The entries are anchored per column (`AB01-PDF0808-col_left-E01`, ...).
- Each entry begins at the left edge of its column; its continuation lines are indented as printed (10.7 PDF points). An entry that runs from the foot of one column to the head of the next continues there as a continuation line.
- The transcriptions of Arabic, Persian and other names keep the diacritics that are printed: macrons, the dots under ḥ, ṣ, ṭ, ḍ, ẓ, the ‘ of ʿayn and the ’ of hamza, and ǵ (g with an acute), Nallino's transcription of the letter jīm (ج), as in Ādharbayǵān and al-Aflāǵ. Small differences of the print (a dot over a macron, a letter printed broken) are kept or described in the page record.
- The lowercase ḥ of the transcriptions is cast as one sort whose dot below is joined to the foot of the h, so that at low resolution the letter looks like a b with a dot or an h with a breve below (al-Muḥammadiyyah, al-ḥaǵar, p. 367); it is transcribed ḥ. The other letters with a dot below (ṣ, ṭ, ḍ, ẓ, Ḥ) carry a separate round dot.
- Italic and upright numbers are distinguished as printed: they separate the places of al-Battānī's text from those of Nallino's notes.
- The lines are set at their printed baselines (`@baselines`, measured on the scan for each line of each column). The space between two letter groups is printed as it falls, one line or two and a half lines, and is kept.
- The Index geographicus ends on p. 372 with a short rule under the columns; it is set at its printed distance, length and thickness (`@endrule`).
- Footnotes of the indexes (the first on p. 373) are set as printed under a short rule, in two columns with a thin rule between them, at their printed baselines (`@noterule`, `@notes`, `@col`); the rule is placed from the last line of the longer column.
- The dot of i and the bar of ī are told apart by measurement (`_intake/notes/tools_s09/macron_audit.py` in the working files: a dot is 1.1–1.4 points wide and round, a bar 1.6–2.4 points wide and flat), since the two are hard to separate by eye in the bold type of the index.
- Hyphens, dashes and points are measured too (`_intake/notes/tools_s09/hyphen_audit.py`, `punct_audit.py`, `short_marks.py` and `loose_pieces.py` in the working files): a hyphen of this type is 2.7–3.7 points long and an em dash 9.5–10.6; a point is round (about 2.0 by 2.0 points), a comma has a tail. A hyphen printed as a point at mid height, an em dash whose end stands apart, a short comma that looks like a point and the loose ball terminals of figures and of r are transcribed as hyphen, dash, comma and letter and described in the page record.
- Syriac words keep their printed vowel points: the East Syriac dot vowels (zqāpā U+0735, the angular zlāmā U+0739) and the West Syriac Greek-letter vowels (zqāpā U+0733, rbāṣā U+0736) are told apart on the print (p. 384, deqansā). A horizontal line above a letter that is not pronounced is set as U+0304 over that letter (p. 392, ܓܢ̄ܒܪܐ, gabbārā, with the line over the nun).
- The sign of right ascension, an italic A joined to an upright R in one sort, is transcribed AR (p. 384).
- A reading that departs from what one expects is kept as printed and described in the page record.

## Rebuild

```
python build_indices.py
xelatex p2_indices.tex
```

The fonts are those of the glossary: Linux Libertine O, Amiri, FreeSerif, Frank Ruhl Hofshi, Segoe UI Historic, Ebrima and Noto Serif.

This is not a human proofread.

## Corrections of 22 December 2026

The text was compared line by line with two OCR texts of the scan, and every place where neither reads as this edition does was looked at on the enlarged scan. The page numbers of the entries were checked by looking up the names on the pages they cite (7,147 numbers; 6,483 names found, the others compared with the print). Two corrections came out of it; they are in [scan_corrections_20261222.tsv](scan_corrections_20261222.tsv). The comparison and the corrections were made by AI: Claude Opus 5.6 (Anthropic) at effort max.
