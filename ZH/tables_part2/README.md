# 纳利诺校订本第二部分的表，中文本 — the tables of Part II of al-Battānī's *Zīj*, in Chinese

**阅读：** [tables_zh.pdf](tables_zh.pdf)（117页）

C. A. Nallino prints al-Battānī's tables in Part II of *Al-Battānī sive Albatenii opus astronomicum* (Milan, 1907) from the Escorial codex, with the Arabic heads of the codex and his Latin translation of them. This folder gives the tables that Part III does not print in Arabic, pp. 7–32, 55–91, 93–143 and 187–188, with Chinese in place of the Latin. The tables that Part III also prints are translated from the Arabic in [../zij_zh.pdf](../zij_zh.pdf).

- The pages are the readers of [S06](../../S06/). `build_tables_zh.py` puts the Chinese of [heads_zh.tsv](heads_zh.tsv) in place of every run of Latin text and the Chinese names of the Arab and the Syrian months in place of their transliterations. The numbers, the Arabic heads, the folio marks of the codex and Nallino's page numbers stand as printed.
- The build stops if a run with Latin words has no Chinese or a row of `heads_zh.tsv` is not used. It checks that no character is missing and that every page has its running head.
- The Chinese heads were compared with the Arabic ones. In the heading of the table of shadows (p. 60) Nallino's Latin has the «altitude of the pole», where the Arabic has only «the altitude»: the numbers belong to the altitude of the sun, and the Chinese follows the Arabic.
- The terms are those of the Chinese *Zīj* and its [dictionary](../DICTIONARY_ZH.tsv).

## Credits

- C. A. Nallino: the edition of the tables and the Latin translation of their heads (1907), in the public domain.
- The transcription of the tables: [S06](../../S06/) of this repository.
- The Chinese: AI-translated (Claude Opus 5.6 at effort max), 2026. No person has proofread it. Dedicated to the public domain (CC0 1.0).
