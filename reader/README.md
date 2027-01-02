# The Sabian Zīj in one book: Arabic, Latin, English, Chinese

[al-battani_zij_ar_la_en_zh.pdf](al-battani_zij_ar_la_en_zh.pdf) (2,226 pages) holds the whole of Nallino's edition (Milan 1899–1907) and its translations:

| Part | From page | What it holds |
|---|---|---|
| Arabic | 6 | a key in Arabic to the words of Nallino's Latin notes; al-Battānī's text (57 chapters and the eight short chapters after them) and the tables of Nallino's Part III, with his Latin notes under them |
| Latin | 213 | Nallino's prefaces, his translation with its notes, the commentary, the number tables with his notes, the glossary, the indexes |
| English | 962 | the book and its tables, translated from the Arabic with Nallino's Latin as the check on the sense; then what Nallino wrote himself, translated in full from his Latin: his 1,000 notes under the Arabic text and tables (from p. 1368), notes under the tables of places and stars, prefaces, notes to his translation, commentary, notes on the tables, glossary, indexes. His Latin translation is not translated a second time |
| Chinese | 1859 | the book and its tables, translated from the Arabic |
| Appendix | 2146 | glossary (Arabic, Latin, English, with primary-Arabic and English references), the Chinese terms with the official Chinese lists of terms, a guide to numbers and signs, how the English was made (p. 2215), sources and credits |

In the English tables of places and stars a colored number opens Nallino's note on that row, and the number at the note leads back. The number of a note under the Arabic opens its English, and the number there leads back.

The contents on page 2 give every chapter and every group of tables in the four languages. The printed page numbers in the margins and the line at the head of each page lead to the same place in the other languages. The Arabic and the Latin stand as printed, misprints included; the lists of misprints, and of numbers that differ from the computation, are with the parts of the transcription (S01–S13).

The English of the chapters is of 24–25 December 2026; the appendix prints the instruction to the translator, and [EN/voice/](../EN/voice/) and [EN/old_readers/](../EN/old_readers/) hold the prompt trials and primary-Arabic glossary provenance. The transcriptions and translations are AI-made; the front cover and the page on the edition at the end of the book state which model made each part.

## The LaTeX

[tex/](tex/) sets the book with one run of pdfLaTeX on `main.tex`. No font files are needed beyond a normal TeX distribution: the shapes of the Arabic, Chinese, Syriac, Hebrew, Coptic and Ethiopic letters are written into the source (from Amiri and Noto; this font data, in the files `*-glyphs.tex`, remains under the SIL Open Font License 1.1, whose text stands at the head of each of them), while the text itself is ordinary Unicode that can be searched and copied. After a change of the text, take the line `\usepackage{onepass}` out of `main.tex` and run pdfLaTeX until the references settle.

To translate the book into another language, start from `zij-en.tex`, with `zij-ar.tex` and `zij-la.tex` beside it, and then take `zijtab-en.tex`, `tab-en.tex` and the files of Nallino's writings (`pre-la`, `com-la`, `not-la` and so on, with their English). Build a glossary with references in the target language. Leave the commands `\Ar`, `\Nal`, `\PrNote` and `\Go` and all formulas where they stand, because they carry the pages and the links, and compare each paragraph with the original.

## The scripts

[scripts/](scripts/) write this LaTeX from the transcriptions and translations in this repository. They need Python with fontTools, uharfbuzz and PyMuPDF, a TeX distribution, and the font Noto Serif CJK SC (found with `kpsewhich`).

```
cd reader/scripts
python build.py ar,en,zh,la --front --passes=3     # writes out/ and sets the book in out/build
python freeze.py                                   # writes ../tex with the page numbers frozen
```

The typefaces in [scripts/fonts/](scripts/fonts/) are under the SIL Open Font License 1.1 as well ([OFL.txt](scripts/OFL.txt)); the copyright notice of each stands in the font file. `style.tex`, `preamble.tex`, `glyphsource.sty` and `back.tex` in [tex/](tex/) are written by hand; `build.py` takes them from there.
