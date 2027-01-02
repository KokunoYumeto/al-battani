# Cross-Work Arabic Terminological Standardization: al-Khwārizmī (~825 CE) ↔ al-Battānī (~900 CE)

> **Correction, 2 January 2027 (Anthropic Claude Opus 5.6 at effort max).** In the OpenITI texts a page mark closes its page; on 25 December 2026 the marks had been read as opening it, so most page numbers of the old Arabic books were one too low. In `old_readers_ar.tsv` each quotation has been looked up again: 497 of its 539 references with pages changed. In the word list (`../glossary.tsv`) the pages are corrected too, and a reference whose page does not have the word of its row was replaced or taken out. This comparison and `cross_work_terms.tsv` are records of 25 December and keep their page numbers.


**Date:** 25 December 2026  
**Baselines compared:**
- **al-Khwārizmī (~825 CE):** *al-Kitāb al-Mukhtaṣar fī Ḥisāb al-Jabr wa-l-Muqābala* (`ro-ar.tex`, `ro-ne.tex`), *Arithmetic* & *Zīj al-Sindhind* (`alkhwarizmi/book/glossary.tsv`, 75 rows), grounded in `alkhwarizmi/old_readers/old_readers_ar.tsv` (126 terms, 816 quotations, 38 texts).
- **al-Battānī (~900 CE):** *Kitāb al-Zīj al-Ṣābiʾ* (`zij-ar.tex`, `zijtab-ar.tex`, `zij-en.tex`, `zijtab-en.tex`, `al-battani/EN/glossary.tsv`, 359 rows), grounded in `albattani/old_readers/old_readers_ar.tsv` (120 terms, 826 quotations, 43 texts).
- **Machine-readable table:** [`cross_work_terms.tsv`](cross_work_terms.tsv) (45 directly verified cross-work term pairs).

## Governing Editorial Principle

Standardization across 9th-century Arabic scientific editions must **prevent accidental translator drift on identical concepts without erasing real historical, disciplinary, or school differences** between authors:
- **Category A — Standardize across works (25 entries):** The two authors use the **same Arabic word in the same sense** (shared Islamic doxology, shared calendar/chronology, shared spherical astronomy, shared geometric mensuration). Divergent English renderings here are purely accidental and should be harmonized.
- **Category B — Author-specific vocabulary for the same object (9 entries — preserve each author's tradition and cross-reference):** Al-Khwārizmī's *Zīj* (~820) draws heavily on **Indo-Persian (*Sindhind* / *Zīj-i Shāh*)** loanwords (`أوج`, `حضيض`, `جوزهر`, `بهت`, `جيب`, `ظل مستوٍ/معكوس`, `مطرح الشعاع`), whereas al-Battānī (~900) writes in the **Ptolemaic–Ḥarrānian Arabic** tradition of al-Ḥajjāj (828) and Thābit ibn Qurra (`البعد الأبعد/الأقرب`, `العقدة/الرأس والذنب`, `المسير/سبق القمر`, `الوتر المنصّف/الراجع`, `الظل البسيط/القائم`, `إلقاء الشعاع`). **Do NOT force al-Battānī into al-Khwārizmī's terms or vice versa**; preserve each author's literal Arabic lexicon and cross-reference the exact primary Arabic bridges (Thābit, *Mafātīḥ al-ʿulūm*, Ibn al-Haytham, al-Tahānawī) in both glossaries.
- **Category C — Polysemous / domain-divergent terms (11 entries — do NOT forcibly standardize):** The same Arabic root/word carries genuinely different technical senses across algebra, inheritance *fiqh*, mensuration, spherical astronomy, and astrology (`مقابلة`, `دور`, `صورة`, `دليل`, `جنس`, `تكسير`, `جذر`, `مراتب/مرتبة`, `قياس`, `بيت/بيوت`, `عمود`). Keep domain-faithful English renderings and cross-note the shared Arabic root so readers are never misled by false friends.

---

## Category A — Identical Concepts to Standardize Across Both Editions (25 Terms)

### A.1 Active Divergences & Shared Fixes Needed (9 Terms)

| Arabic | al-Khwārizmī (current) | al-Battānī (current) | Primary Arabic Grounding | Recommended Cross-Work Standard |
|---|---|---|---|---|
| `تبارك` | `ro-ne.tex` p. 1: `"Blessed is God"` | `zij-en.tex` p. 6: `"blessed and exalted is He: 'Blessed is He'"` | al-Ṭabarī XVII, 482 (`تقدس الرب`); al-Rāghib p. 118 (`ثبوت الخير الإلهي`) | **De-Christianize both consistently** (avoid passive `"Blessed"`; use active divine abundance/exaltation or document the root in both glossaries). |
| `التوفيق` | `ro-ne.tex` pp. 2, 19: `"Success comes from God"` | `zij-en.tex` pp. 7, 12, 204, 215, 219: `"success is from God"` | al-Jawharī IV, 1567; al-Rāghib pp. 876–877; al-Jurjānī p. 68 (`مطابقة / موافقة`) | **Align both** around enabling/right alignment from God (or explain `tawfīq` identically in both glossaries). |
| `آلاء` | `ro-ne.tex` p. 2: `"great bounties"` | `zij-en.tex` p. 6: `"favors"` | Abū Hilāl pp. 193–194 (`النعمة العظيمة التي تتلوها غيرها`) | Align on `"bounties"` / `"great bounties"`. |
| `سهم` | `alkhwarizmi/book/glossary.tsv`: `"arrow"` (`ro-ne.tex` pp. 52–53, circular segment height) | `al-battani/EN/glossary.tsv` L212: `"the sagitta"` (`zij-en.tex` Chs. 43–44, eclipse segment height; **never** versed sine) | Identical geometric quantity (height from chord to arc); *Mafātīḥ* p. 227; Ikhwān L457; al-Tahānawī I, 985 | **Choose one convention or explicitly cross-link both:** `"sagitta (literally: arrow)"` in astronomical mensuration, or `"arrow (sagitta)"` where the bow/chord/arrow triad (`قوس، وتر، سهم`) is active. Never gloss al-Battānī's `سهم` as versed sine. |
| `علامة / علامة السنة` | `alkhwarizmi/book/glossary.tsv`: `"nota; weekday"` | `al-battani/EN/glossary.tsv` L164 & L310 (duplicated): `"the sign of the year"` (`zij-en.tex` pp. 101–102, 218–221) | al-Bīrūnī *Hind* p. 350 (`علامة اليوم من الأسبوع`) | **Eliminate `"sign"` in al-Battānī** (collides with zodiacal `البرج` = `"sign"`). Standardize across both works on **`"weekday mark (nota)"` / `"year-mark (nota)"`** and deduplicate `al-battani` L164/L310. |
| `الزيج` | `alkhwarizmi/book/glossary.tsv`: `"zīj; astronomical tables"` | `zij-en.tex` p. 101: `"astronomical handbooks"`; **missing from `al-battani/EN/glossary.tsv`** | *Mafātīḥ* pp. 241–242; *Lisān* II, 293; Ibn al-Nadīm `#L15799` | Add `الزيج` to `al-battani/EN/glossary.tsv` standardized as **`"zīj; astronomical tables / handbook"`**. |
| `قطر` | `alkhwarizmi/book/glossary.tsv`: `"diameter"` only (`ro-ne.tex` uses `"diameter"` & `"diagonal"`, incl. right-triangle hypotenuse pp. 57–58) | `al-battani/EN/glossary.tsv` L60: `"the diameter"` + L103 `"hypotenuse of the shadow triangle"` (also quadrilateral diagonal pp. 57, 197 & hypotenuse p. 206) | Both authors use `قطر` for diameter, quadrilateral diagonal, and right-triangle hypotenuse; al-Tahānawī II, 1149, 1331 | **Upgrade BOTH glossaries** to `"diameter; diagonal; right-triangle hypotenuse (literally: diameter/diagonal)"`. |
| `التأريخ` | `alkhwarizmi/book/glossary.tsv`: `"era"` | `al-battani/EN/glossary.tsv`: `"the era"` (`zij-en.tex` also uses `"date / dating / chronologies"`) | al-Jawharī I, 417; al-Masʿūdī p. 166 | Expand both glossaries uniformly to **`"era; date; dating; chronology"`**. |
| `الخلل` | `ro-ne.tex` p. 2: `"flaw"`; missing from `glossary.tsv` | `zij-en.tex` pp. 7, 28: `"flaws"` (p. 100 `"error"`); missing from `glossary.tsv` | al-Khalīl IV, 140; al-Ḥajjāj Euclid preface; al-Jawharī IV, 1689 | Already aligned on `"flaw(s)"`; add `الخلل` to **both** glossaries. |

### A.2 Already Aligned Concepts (16 Terms — Preserve & Cite Primary Arabic in Both Glossaries)

| Arabic | Aligned English Across Both Works | Primary Arabic Witnesses |
|---|---|---|
| `إن شاء الله` | `"inshallah"` (57× in al-Battānī; consistent in al-Khwārizmī) | Q 18:23–24; al-Farrāʾ II, 177 — add entry to both glossaries |
| `البرهان` | `"proof"` (add missing entry to `alkhwarizmi/book/glossary.tsv`, noting 1× on p. 53) | al-Ḥajjāj *Majisṭī* p. 2; al-Nayrīzī p. 7; Abū Hilāl p. 67 |
| `السنون المجموعة / المبسوطة` | `"collected years / single years"` | al-Ḥajjāj p. 36; Thābit *Sanat al-shams* p. 61 |
| `السنة الكبيسة` | `"leap year"` | al-Khalīl V, 315; al-Masʿūdī pp. 183–184; *Mafātīḥ* p. 245 |
| `وسط` | `"mean motion; mean longitude"` | Thābit *Tashīl* p. 7; *Mafātīḥ* p. 244; al-Tahānawī II, 1781 |
| `مركز` | `"center; centrum"` | *Mafātīḥ* p. 244; al-Tahānawī II, 1512–1513 |
| `تعديل` | `"equation"` (plus tabular `"interpolation"` in al-Battānī & `"equation of time/days"` in both) | Thābit *Tashīl* p. 8; *Mafātīḥ* p. 244; al-Tahānawī I, 475–478 |
| `ميل` | `"declination"` (and ecliptic `"inclination"`; al-Battānī separates off-ecliptic `البعد`) | Ibn al-Haytham p. 27; al-Tahānawī II, 1675–1676 |
| `عرض` | `"latitude"` | *Mafātīḥ* p. 240; Ibn al-Haytham p. 27 |
| `مقام` | `"station"` (both use `مقام`, 26× in al-Battānī — neither uses `إقامة`) | Ibn Rusta p. 16; al-Qabīṣī pp. 98–102 |
| `رجوع` | `"retrogradation"` | al-Qabīṣī pp. 98–102; *Mafātīḥ* p. 243 |
| `ارتفاع` | `"altitude"` | Thābit *Tashīl* p. 2; *Mafātīḥ* p. 240; Ibn al-Haytham p. 28 |
| `مطالع` | `"ascensions"` | al-Ḥajjāj f. 4a; Qusṭā p. 72; *Mafātīḥ* p. 242 |
| `الفلك المستقيم` | `"right sphere"` (76× in al-Battānī) | al-Ḥajjāj f. 4a; al-Masʿūdī p. 8; *Mafātīḥ* p. 239 |
| `اجتماع` & `استقبال` | `"conjunction"` & `"opposition"` (al-Battānī uses both `استقبال` 42× and `مقابلة` 19×) | al-Ḥajjāj f. 66a; Thābit *Tashīl* p. 9; Ibn al-Haytham pp. 41–45 |
| `كسوف` & `اختلاف المنظر` | `"eclipse"` (both use `كسوف` for sun AND moon; `خسوف` = 0× in al-Battānī) & `"parallax"` (`"difference of sight"` literal) | al-Ḥajjāj f. 92a; Thābit *Tashīl* pp. 8–9; *Mafātīḥ* p. 244; al-Bīrūnī p. 363 |

---

## Category B — Author-Specific Vocabulary for the Same Mathematical/Astronomical Object (9 Pairs — Preserve Author Vocabulary, Cross-Reference Only)

| Object | al-Khwārizmī (~825, Indo-Persian / *Sindhind*) | al-Battānī (~900, Ptolemaic / Ḥarrānian) | Explicit Premodern Arabic Bridge | Editorial Rule |
|---|---|---|---|---|
| **Sine & Versed Sine** | `جيب` (*elgeib*, from Sanskrit *jīvā*) / `جيب معكوس` | **`الوتر المنصّف`** (shortened to `وتر` after p. 15; **`جيب` = 0×**) / **`الوتر الراجع`** | *Mafātīḥ* p. 227; Ibn al-Haytham p. 29; al-Ṭūsī f. 6b; al-Tahānawī I, 985 | Preserve al-Battānī's chord-based framing (note `"sine"` / `"halved chord"` switch); do **not** back-project `جيب` onto al-Battānī. |
| **Apogee & Perigee** | `أوج` (*awj*, Sanskrit *ucca*) / `حضيض` (*ḥaḍīḍ*) | **`البعد الأبعد`** (102×) / **`البعد الأقرب`** (31×), plus Greek `افيجيون / فريجيون` (1×, p. 174). **`أوج` = 0×, `حضيض` = 0×.** | Thābit *Sanat al-shams* p. 28 (`البعد الأبعد ... يسميها المنجمون الأوج`); *Mafātīḥ* p. 243; Ibn al-Haytham p. 39 | Preserve `"farthest / nearest distance"` across **all** al-Battānī body text (fix the 8 `"apogee"` slips in `zij-en.tex`), and `"apogee / perigee"` in al-Khwārizmī. |
| **Lunar / Planetary Nodes** | `جوزهر` (*jawzahar*, Middle Persian *gōzihr* = Dragon) | **`العقدة / العقدان`** (23×), **`الرأس والذنب`** (2×); `جوزهر` appears **only 1×** as a gloss (`p. 112` `رأس الجوزهر`) | Thābit *Tashīl* p. 3; Ikhwān L706; *Mafātīḥ* pp. 242–243; al-Tahānawī I, 600 | Keep `"node"` / `"head and tail"` in al-Battānī (add `الجوزهر` to `al-battani` glossary for p. 112) and `"the Dragon; node"` in al-Khwārizmī. |
| **Anomaly / Argument** | `خاصة` (*khāṣṣa*, pointed *khāʾ* in `alkhwarizmi/book/glossary.tsv` — though Adelard's `elheza` points to unpointed `الحصة / الحاصة`!) | **`الحاصّة`** (unpointed *ḥāʾ*, 106× for anomaly) vs. **`الحصّة / الحصص`** (47× for share/argument); pointed `خاصّة` (7×) is only adverbial | *Mafātīḥ* p. 244 (`الخاصة ... ويسمى: الحصة وهو بالفارسية: الكندر`); al-Qabīṣī p. 88; al-Tahānawī I, 679 & II, 1512 | Translate both as `"anomaly"` (keeping `"share / argument"` for `حصّة`, fixing p. 107 in `zij-en.tex`), while preserving the exact Arabic spelling distinction (`حاصة` vs. `خاصة`) and noting Adelard's `elheza` in both glossaries. |
| **True Daily / Synodic Velocity** | `بهت` (*buht*, Sanskrit *bhukti*) | **`المسير`** (`مسير الشمس والقمر المختلف`) & **`سبق القمر للشمس`** (35×). **`بهت` = 0×.** | *Mafātīḥ* p. 244 (`البهت المعدل هو سير الكوكب المعدل ليوم وليلة`); al-Tahānawī I, 927 | Keep `"*elbuht*; true daily motion"` in al-Khwārizmī and `"unequal course / gain of the moon on the sun"` in al-Battānī; cross-reference in glossaries. |
| **Cotangent & Tangent Shadows** | `ظل مستوٍ` (*elmustewia*) / `ظل معكوس` (*elmankuz*), 12-digit gnomon | **`الظلّ البسيط / المبسوط`** (`"horizontal shadow"`) / **`الظلّ القائم / المنتصب`** (`"vertical / erect shadow"`), 12-digit gnomon | **al-Tahānawī II, 1149–1150** explicitly equates `الظل المستوي = المبسوط` and `المعكوس/المنكوس = المنتصب` | Keep each author's Arabic adjectives literally in English, cross-referencing al-Tahānawī II, 1149–1150 in both glossaries. |
| **Projection of Rays** | `مطرح الشعاع` (*radiatio*, `"projection of the rays"`) | **`إلقاء الشعاع`** (`"casting rays"`, Ch. 54 pp. 5, 196–197) | Same astrological trigonometric procedure | Preserve `"projection of the rays"` vs. `"casting rays"` and cross-link the two glossaries. |
| **Unqualified / Pure Number** | `عدد مفرد` (`"simple number"`, standing apart from algebraic `جذر` and `مال`) | **`عدد مطلق`** (`"absolute number"`, standing apart from sexagesimal `الأجناس`, Ch. 2 p. 10) | Thābit *Nicomachus* p. 19; al-Tahānawī I, 57, 211 | Preserve both (`"simple number"` vs. `"absolute number"`) and explain the structural opposition in each glossary. |
| **Rule-of-Three Cross-Pair vs. Spatial Opposite** | `مبائن / متبائنان` (disjoint/unlike cross-paired terms in `معاملات`, pp. 48–50 — **NOT** `مقابل`) | `مقابل` & `نظير` (diametric 180° opposite/counterpart on ecliptic, pp. 111, 194) | Ibn Fāris I, 326 (`ب ي ن`); `zij-ar.tex` p. 111 (`ومعنى النظير هو الجزء المقابل له على قطر الفلك`) | Never render al-Khwārizmī's `مبائن` as spatial `"opposite"`; reserve `"opposite / counterpart"` for `مقابل / نظير`. |

---

## Category C — Polysemous / Domain-Divergent Terms That Must NOT Be Forcibly Standardized (11 Terms)

| Arabic | Sense in al-Khwārizmī | Sense in al-Battānī | Why NOT to Force Identical English |
|---|---|---|---|
| **`مقابلة`** | Algebraic balancing / cancelling equal terms across an equation (*al-Jabr*) | 180° diametric opposition in aspects & syzygies (`Ch. 54`, `Ch. 42`) | Completely distinct mathematical operations; keep `"balancing / al-muqābala"` in *al-Jabr* vs. `"opposition"` in *al-Zīj al-Ṣābiʾ*. |
| **`دور`** | (1) Circle circumference (*al-Jabr* mensuration); (2) cyclic return / circularity in *fiqh* bequests (pp. 65–122) | Strictly a 360° full **revolution** (circumference is strictly `محيط`, Chs. 2–3, 53) | Different geometric & legal concepts; keep `"circumference"` / `"return (circularity)"` in al-Khwārizmī vs. `"revolution"` in al-Battānī. |
| **`صورة`** | Drawn geometric proof diagram (`ro-ar.tex` pp. 8, 24) | Star constellation (`الصور الثمان والأربعون`) & drawn constellation figure (`ليس في الصورة`) | Both derive from *"drawn figure"*, but `"figure / diagram"` fits *al-Jabr* while `"constellation"` (prose) / `"figure"` (star catalogue) fits al-Battānī. |
| **`دليل`** | Logical indicator / mathematical proof (`ro-ar.tex` pp. 8, 52) | Astrological life-significator (`تسيير الأدلاء`, paired with `الهيلاج`, Ch. 55 p. 203) | Keep `"evidence / proof"` in *al-Jabr* vs. `"significator"` in al-Battānī. |
| **`جنس`** | Fractional denominator class (`genus` = `"kind"`) & algebraic species (*al-Jabr*) | Sexagesimal place/order (`الدرج، الدقائق، الثواني…`, Ch. 2 pp. 8–12) | Keep `"kind"` in al-Khwārizmī vs. `"order"` in al-Battānī (noting the shared root `جنس`). |
| **`تكسير`** | **Both** 2D planar area AND 3D solid volume (`تكسير المجسم`, pp. 50–63) | Strictly **2D planar area** of circles and eclipsed disks (`Chs. 43–44`; 3D volume is `عظم الجرم / المكعب`) | Keep `"area; volume; content"` in al-Khwārizmī vs. strictly `"area"` in al-Battānī (backed by *Mafātīḥ* pp. 91 & 94). |
| **`جذر`** | Both numerical square root AND the algebraic unknown $x$ paired with `مال` = $x^2$ | Strictly numerical square root (`التجذير`, Ch. 2 pp. 10–11) | Explicitly contrasted by al-Tahānawī I, 554 (`جذر` in reckoning, `ضلع` in mensuration, `شيء` in algebra). |
| **`مراتب / مرتبة`** | Decimal place-value ranks (`Arithmetic`: units, tens, hundreds, thousands) | Four distinct senses: (1) 15° declination *bathmos* (`p. 19`), (2) sexagesimal rank (`p. 11`), (3) planetary distance rank (`p. 186`), (4) fixed-star magnitude class (`pp. 245, 275`) | Keep `"place / rank"` in al-Khwārizmī and `"rank"` (with 4-sense glossary note) in al-Battānī; note the exact parallel between decimal `مراتب` and sexagesimal `مرتبة` (p. 11). |
| **`قياس`** | Analogical calculation model / worked template (`فعلى هذا القياس فاعمله`, *al-Jabr*) | Dual sense switching even on one page (`p. 28`): (1) analogical reasoning/inference, (2) observational instrument sighting/measurement | Both derive from `تقدير الشيء بالشيء` (Ibn Fāris V, 40), but require context-specific English (`"procedure / model"` vs. `"analogy"` vs. `"measurement"`), unified by adding `قياس` to **both** glossaries. |
| **`بيت / بيوت`** | Mundane horoscopic houses (*Zīj*, 12 houses) | Three distinct senses: (1) 12 mundane houses (`Ch. 35`), (2) planetary domiciles (`أرباب البيوت`, `p. 244`), (3) 5° graduation cells on instrument rings (`Ch. 57 p. 211`) | Standardize mundane `البيوت` = `"houses"` across both *zīj*es, but keep `"domicile"` (p. 244) and `"cell"` (p. 211) distinct in al-Battānī. |
| **`عمود`** | Geometric altitude / perpendicular (`ro-ar.tex` pp. 58–62) & truncated pyramid (`عمود مخروط`) | Both geometric perpendicular (`p. 72`) AND physical vertical gnomon/column (`العمود الموري` p. 35; sighting pillar p. 137) | Keep `"perpendicular"` for geometry and `"rod / pillar / column"` for physical instruments, noting the shared tent-pole root in both glossaries. |
