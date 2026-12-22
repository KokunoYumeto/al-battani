# 巴塔尼《萨比积尺》中文本 — al-Battānī, *al-Zīj al-Ṣābiʾ*, in Chinese

**阅读：** [《萨比积尺》，正文与第三部分的表（175页）](zij_zh.pdf) · [第二部分的数表（117页）](tables_part2/tables_zh.pdf) · [术语对照表](DICTIONARY_ZH.tsv) · [人名与月名](names_zh.tsv)

巴塔尼（Abū ʿAbd Allāh Muḥammad ibn Jābir al-Battānī，929年卒）的天文表书，由纳利诺（C. A. Nallino）所印的阿拉伯文（第三部分，罗马，1899年）译成现代汉语。“积尺”（*zīj*）是阿拉伯天文学家对附有使用说明的天文表书的称呼。

- **正文全译：** 章目、第1至57章，以及埃斯科里亚尔抄本中第57章之后没有编号的八个短章（纳利诺的 A 至 H）。
- **各表全译：** 第三部分所印的纳利诺的说明、年代表、地理表、两幅圆图、星表与1211年各星的表；第二部分其余的数表（第7–188页），以中文代替纳利诺的拉丁文表头。
- **译法：** 现代汉语书面语，每一句都按原文的次序译出；数用数字，单位为度、分、秒、微、纤、忽、芒、尘，第八位以下用位次称呼。为文义所加的词放在〔 〕中。注指明引文的出处、纳利诺的改正与译文的读法。页边“阿文”后的数字，是阿拉伯文本的页码。
- **译者：** 译文由 AI 译成（Claude Opus 5.6，effort max），2026年。没有人校读过。贡献于公有领域（CC0 1.0）。

---

A complete Chinese translation, in plain modern written Chinese, of the canons of al-Battānī's *Zīj* and of all its tables. It is translated from the Arabic text as Nallino printed it (Part III, Rome, 1899), transcribed in [S10](../S10/textus/), [S11](../S11/textus/), [S12](../S12/textus/) and [S13](../S13/), with the English translation of this repository ([EN/](../EN/)) and Nallino's Latin as checks on the sense.

## What it contains

- The list of the 57 chapters, chapters 1–57 and the eight short unnumbered chapters that follow them in the Escorial codex (Nallino's A–H), with the notes and the figures of the English edition.
- All that Part III prints of the tables: Nallino's notice, the chronological and the geographical tables, the two circular figures, the star catalogue and the tables of the stars for the year 1211.
- The tables of Part II that Part III does not print (pp. 7–188), with Chinese in place of Nallino's Latin heads, in [tables_part2/](tables_part2/).

Nallino's own commentary, his notes on the tables, his glossary and his indexes are in Latin ([S01](../S01/)–[S09](../S09/)) and in English ([EN/nallino/](../EN/nallino/)).

## How it is translated

- **Every sentence, in its order.** Each paragraph carries the anchors of the Arabic lines it translates. The build stops if an Arabic line is missing or covered twice, or if a paragraph or a note of the English edition has no counterpart.
- **Numbers.** Every number is the same as in the English edition; a script compares them block by block. Sexagesimal places are 度、分、秒、微、纤、忽、芒、尘, and from the eighth on 第八位, 第九位 … A sign of the zodiac is 宫, a house 宫位, a constellation 座.
- **Terms.** [DICTIONARY_ZH.tsv](DICTIONARY_ZH.tsv) gives the terms as the translation uses them, with the English expression, the Arabic in transliteration, a note where one is needed and, in the column «reference», the list of approved terms that has the term. The lists are those of the China National Committee for Terminology in Science and Technology (全国科学技术名词审定委员会), looked up on 22 December 2026 at [termonline.cn](https://www.termonline.cn): 天文学名词 (2024), 海峡两岸天文学名词 (2013), 数学名词 (1993), 航海科技名词 (1996) and 海峡两岸大气科学名词 (2020). Where the list has another word than this translation, that word stands in brackets. Every Chinese term in it occurs in the text or the tables.
- **Names.** [names_zh.tsv](names_zh.tsv) gives the persons and the months; the places and the stars stand in `tables/geography.tsv` and `tables/stars.tsv`. Established Chinese forms are used where there are any (托勒密, 喜帕恰斯, 巴格达), and the names of the Qurʾān as in Ma Jian's translation (左勒盖尔奈英, 希耳剌). In the tables a name without an established form stands in transliteration, with the present-day name or the modern identification beside it.
- **Quoted words.** Arabic words quoted in the notes stay in Arabic script between « ». Words that the Chinese adds for the sense stand in 〔 〕.
- **Figures** are those of the Arabic edition, with the letters of the English edition and the words on them in Chinese.

## Files

| File | Content |
|---|---|
| `text/C##.txt` | one file per chapter: each block of Chinese with the anchors of the Arabic lines it translates, and its notes; the format is that of [EN/text](../EN/text/) |
| `tables/*.tsv`, `tables/intro.txt` | the Chinese of the tables of Part III, keyed to the rows transcribed in S13 |
| `tables_part2/` | the tables of Part II with Chinese heads ([README](tables_part2/README.md)) |
| `build_zh.py`, `build_tables.py`, `make_pdf.py` | check the coverage and build `zij_zh.pdf`; `make_pdf.py --check` builds it again and compares it byte for byte |
| `alignment.tsv` | every block of the Chinese with its Arabic lines and pages |
| `DICTIONARY_ZH.tsv`, `names_zh.tsv` | the terms and the names |

The build needs XeLaTeX with the fonts Noto Serif CJK SC and Noto Sans CJK SC besides those of the English edition.

## Credits

- al-Battānī: the text.
- C. A. Nallino: the edition of the Arabic text, the Latin translation and the notes (1899–1907), in the public domain.
- The transcription of the Arabic, the drawing of the figures and the English edition: AI-made in this repository (Claude Opus 5.5 at effort max).
- The Chinese: AI-translated (Claude Opus 5.6 at effort max), 2026; the notation standard and the first term list by Claude Opus 5.5 at effort max. No person has proofread it. Dedicated to the public domain (CC0 1.0).
