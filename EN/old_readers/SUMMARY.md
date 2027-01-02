# Arabic-to-Arabic Primary-Source Glossary (`old_readers_ar.tsv`) & Cross-Work Standardization for al-Battānī's *Kitāb al-Zīj al-Ṣābiʾ*

> **Correction, 2 January 2027 (Anthropic Claude Opus 5.6 at effort max).** In the OpenITI texts a page mark closes its page; on 25 December 2026 the marks had been read as opening it, so most page numbers of the old Arabic books were one too low. In `old_readers_ar.tsv` each quotation has been looked up again: 497 of its 539 references with pages changed. In the word list (`../glossary.tsv`) the pages are corrected too, and a reference whose page does not have the word of its row was replaced or taken out. Sizes and checksums below are those of 25 December.


Compiled on 25 December 2026 by **Google Gemini 4 Neon at extra high effort** (`gemini-4-neon-xhigh`), following the methodology of `Documents/rules/EDITIONS.md` ("Words that no English word covers: a glossary in the language of the original") and `alkhwarizmi/old_readers/`.

## Deliverables

The files were made in the folder `albattani/old_readers/`:

| File | Size | SHA-256 | Role |
|---|---:|---|---|
| `old_readers_ar.tsv` | 363,929 bytes | `17327de98e28cb505fa5236148a31542a8f567b0de1fc77f0ffb76bdf8860bb4` | Pure Arabic-to-Arabic TSV (`word\tplace\tquotation\tsource\tpage`), 0 English glosses or Latin letters in `word` or `quotation` |
| `build_old_readers_ar.py` | 396,431 bytes | `81568fa8ca6e0a4099402f4695dd2768b70b07a5a742dca714413dcc3f0af004` | Standalone deterministic generator for `old_readers_ar.tsv` |
| `verify_old_readers_ar.py` | 20,821 bytes | `9a483690d847dedc8cbc32ac3bd6645d0079a2d8514b2592c10cdd394da647bf` | Strict self-contained word-for-word, locus-level, hygiene, and editor-intro verifier |
| `TRANSLATION_AUDIT.md` | 27,784 bytes | `e91c66324ac2895bb410f3357127200bb3e67dc1ce08af9d04b6b18707fc5eaa` | Full diagnostic audit of `zij-en.tex`, `zijtab-en.tex`, `al-battani/EN/glossary.tsv` (359 rows), and `upload/glossary.tex` against `old_readers_ar.tsv` |
| `CROSS_WORK_STANDARDIZATION.md` | 18,586 bytes | `daa7176df89c8b94f868c6d0994017a7139e48228b3efdee5f0b9d2b9dd160ea` | Cross-work terminological alignment policy separating Category A (standardize), B (preserve author vocabulary + cross-reference), and C (do not forcibly standardize) between al-Khwārizmī (~825) and al-Battānī (~900) |
| `cross_work_terms.tsv` | 12,827 bytes | `63b0a6244b5cd089945dc5fc50e5cc4e6687e06ee95a4e8364039eeff26c336b` | Machine-readable 45-row cross-work table (25 Category A, 9 Category B, 11 Category C) |
| `sources/` (41 files) | 122,621,180 bytes | — | 18 downloaded OpenITI astronomy/cosmology/chronology/astrology texts + 23 hardlinked shared classical lexica/sciences from `alkhwarizmi/old_readers/sources/` (`0` unreferenced) |

## Summary Counts & Deterministic Verification

- **Primary Arabic sources verified and cited:** **43** (`zij-ar.tex` & `zijtab-ar.tex` at `E_PD_ALBATTANI_ZIJ_AR_LA_EN_V3_20261224/upload/` + **41/41** premodern public-domain OpenITI texts in `sources/`, `0` unreferenced files).
- **Total target terms covered:** **120 / 120** (`0` missing, `0` extra; every term opens with `zij-ar.tex` or `zijtab-ar.tex` and has **5–10** verified verbatim Arabic quotations).
- **Total verified verbatim Arabic quotations:** **826**
  - **Group 1 — Preface, Method, Cosmology, Eras, Peoples & Geography:** 30 terms, 207 quotations (5–7 per term)
  - **Group 2 — Arithmetic, Trigonometry, Geometry, Instruments & Metrology:** 30 terms, 200 quotations (6–8 per term)
  - **Group 3 — Spherical Astronomy, Planetary Models, Eclipses & Crescent Visibility:** 30 terms, 209 quotations (6–10 per term)
  - **Group 4 — Fixed Stars, Constellations, Lunar Mansions & Astrology:** 30 terms, 210 quotations (5–9 per term)
- **Verification result (`verify_old_readers_ar.py`):** **PASS** (exit code `0`)
  - Schema errors: `0`
  - Latin/English characters in `word` or `quotation`: `0`
  - Residual OpenITI/PAL/ALCorpus markup, raw digit, or punctuation errors: `0`
  - `PageV00` or modern editor-introduction citations (`MIN_CLASSICAL_PAGE`, incl. `0393Jawhari >= V01P031` and `0440Biruni >= V01P012`): `0`
  - Duplicate `(word, quotation)` rows across all 120 terms: `0`
  - Missing source files: `0`
  - Full-text word-for-word mismatches: `0`
  - Page/verse/line locus mismatches: `0` (by the old reading of the page marks; see the correction above)
  - Missing or extra terms / thin terms (`<5` rows) / non-al-Battānī opening rows: `0`
  - Unreferenced files in `sources/`: `0`

## Primary Arabic Sources Saved & Cited (43 Texts)

| Rows | Primary Source | Saved Path / Reference | Size (bytes) |
|---:|---|---|---:|
| 203 | Muḥammad ibn Jābir al-Battānī (d. 317 AH / 929 CE), *Kitāb al-Zīj al-Ṣābiʾ* (Nallino 1899 Arabic prose) | `zij-ar.tex` (`E_PD_ALBATTANI_ZIJ_AR_LA_EN_V3_20261224/upload/`) | 1,002,011 |
| 86 | Muḥammad ʿAlī al-Tahānawī (d. 1158 AH / 1745 CE), *Kashshāf iṣṭilāḥāt al-funūn* | `sources/1158IbnCaliFaruqiTahanawi.KashshafIstalahat.Shamela0002573-ara1` | 7,347,459 |
| 79 | Abū ʿAbd Allāh al-Kātib al-Khwārizmī (d. 387 AH / 997 CE), *Mafātīḥ al-ʿulūm* | `sources/0387KatibKhwarizmi.MafatihCulum.Shamela0012077-ara1` | 295,306 |
| 44 | al-Khalīl ibn Aḥmad al-Farāhīdī (d. 170 AH / ~786 CE), *Kitāb al-ʿAyn* | `sources/0170KhalilFarahidi.Cayn.Shamela0001682-ara1` | 3,734,794 |
| 30 | Ikhwān al-Ṣafāʾ (4th c. AH / 10th c. CE), *Rasāʾil* | `sources/0375IkhwanSafa.Rasail.Hindawi095926405Vols-ara1.mARkdown` | 4,487,223 |
| 26 | Thābit ibn Qurra (d. 288 AH / 901 CE), *Tashīl al-Majisṭī* | `sources/0288ThabitIbnQurra.TashilMajisti.ALCorpus00035-ara1` | 26,108 |
| 26 | Ibn al-Haytham (d. 430 AH / 1040 CE), *Maqāla fī hayʾat al-ʿālam* | `sources/0430IbnHaytham.HayatCalam.ALCorpus00020-ara1` | 159,534 |
| 22 | al-Ḥajjāj ibn Yūsuf ibn Maṭar (828 CE), *Kitāb al-Majisṭī* (Ptolemy's *Almagest*) | `sources/0218HajjajIbnYusufIbnMatar.Majisti.PAL066800970-ara1.completed` | 880,715 |
| 22 | Ismāʿīl ibn Ḥammād al-Jawharī (d. 393 AH / 1003 CE), *al-Ṣiḥāḥ* | `sources/0393IbnHammadJawhari.SihahTajLugha.Shamela0023235-ara1` | 5,501,164 |
| 22 | Muḥammad ibn Jābir al-Battānī, *Kitāb al-Zīj al-Ṣābiʾ* (chronological tables, p. 244 circle, star catalogue, 1211 tables) | `zijtab-ar.tex` (`E_PD_ALBATTANI_ZIJ_AR_LA_EN_V3_20261224/upload/`) | 248,363 |
| 21 | Abū al-Ḥasan al-Masʿūdī (d. 346 AH / 956 CE), *al-Tanbīh wa-l-ishrāf* | `sources/0346Mascudi.TanbihWaIshraf.Shamela0023718-ara1.mARkdown` | 843,676 |
| 21 | Abū al-Ṣaqr al-Qabīṣī (fl. ~350 AH / 960 CE), *al-Mudkhal ilā ṣināʿat aḥkām al-nujūm* | `sources/0380Qabisi.MudkhalAhkamNujum.ALCorpus00019-ara1` | 161,192 |
| 17 | Aḥmad ibn Yūsuf Ibn al-Dāya (d. 340 AH / 951 CE), *Tafsīr Kitāb al-Thamara* | `sources/0340IbnDaya.TafsirKitabThamara.PAL075601135-ara1.completed` | 151,257 |
| 16 | Abū al-Rayḥān al-Bīrūnī (d. 440 AH / 1048 CE), *Taḥqīq mā li-l-Hind* | `sources/0440AbuRayhanBiruni.TahqiqMaLilHind.Shamela0011655-ara1` | 961,960 |
| 13 | The Qurʾān (Tanzil Simple Clean v1.1 via OpenITI `0025AH`) | `sources/0001Quran.Mushaf.Tanzil001-ara1.mARkdown` | 810,476 |
| 13 | Ibn Qutayba al-Dīnawarī (d. 276 AH / 889 CE), *Kitāb al-Anwāʾ fī mawāsim al-ʿArab* | `sources/0276IbnQutaybaDinawari.AnwaFiMawasim.Shamela0009093-ara1.mARkdown` | 267,521 |
| 13 | Aḥmad ibn ʿUmar Ibn Rusta (fl. ~290–300 AH / 903–913 CE), *al-Aʿlāq al-nafīsa* | `sources/0300IbnRusta.AclaqNafisa.Masaha004394-ara1` | 513,653 |
| 13 | Abū ʿAlī al-Marzūqī (d. 421 AH / 1030 CE), *Kitāb al-Azmina wa-l-amkina* | `sources/0421IbnMuhammadMarzuqi.AzminaWaAmkina.Shamela0011469-ara1.completed` | 1,645,893 |
| 13 | Zakariyyāʾ al-Qazwīnī (d. 682 AH / 1283 CE), *ʿAjāʾib al-makhlūqāt* | `sources/0682ZakariyaQazwini.CajaibMakhluqat.Masaha004844-ara1.completed` | 1,165,849 |
| 12 | Isḥāq ibn Ḥunayn / Thābit ibn Qurra (d. 288 AH / 901 CE), *Iṣlāḥ al-Majisṭī* | `sources/0288ThabitIbnQurra.Majisti.PAL066900971-ara1.completed` | 527,357 |
| 12 | Ibn Khaldūn (d. 808 AH / 1406 CE), *al-Muqaddima* & *Kitāb al-ʿIbar / Tārīkh* | `sources/0808IbnKhaldun.Tarikh.Shamela0012320-ara1.mARkdown` | 14,129,313 |
| 10 | Jamāl al-Dīn Ibn al-Qifṭī (d. 646 AH / 1248 CE), *Ikhbār al-ʿulamāʾ bi-akhbār al-ḥukamāʾ* | `sources/0646IbnQifti.IkhbarCulama.Shamela0026336-ara1.mARkdown` | 969,585 |
| 9 | Ibn Manẓūr (d. 711 AH / 1311 CE), *Lisān al-ʿArab* | `sources/0711IbnManzurIfriqi.LisanCarab.Shamela0001687-ara1.mARkdown` | 30,670,791 |
| 8 | Aḥmad ibn Fāris al-Qazwīnī (d. 395 AH / 1004 CE), *Muʿjam Maqāyīs al-lugha* | `sources/0395IbnFarisQazwini.MucjamMaqayis.Shamela0021710-ara1` | 3,768,378 |
| 8 | al-Rāghib al-Iṣfahānī (d. 502 AH / 1108 CE), *al-Mufradāt fī gharīb al-Qurʾān* | `sources/0502RaghibIsbahani.Mufradat.Shamela0023636-ara1` | 2,232,195 |
| 6 | Thābit ibn Qurra (d. 288 AH / 901 CE), *Fī sanat al-shams bi-l-arṣād* | `sources/0288ThabitIbnQurra.SanatShamsBiArsad.ALCorpus00005-ara1` | 75,330 |
| 6 | al-Ḥajjāj / Abū al-ʿAbbās al-Nayrīzī (d. 310 AH / 922 CE), *Sharḥ Uṣūl Ūqlīdis* | `sources/0310AbuCabbasNayrizi.SharhUsulLiUqlidis.GRAR000056-ara1` | 193,091 |
| 6 | Muḥammad ibn Jarīr al-Ṭabarī (d. 310 AH / 923 CE), *Jāmiʿ al-bayān* | `sources/0310Tabari.JamicBayan.Shamela0007798-ara1.inProgress` | 28,941,935 |
| 6 | Ibn al-Nadīm (d. 385 AH / 995 CE), *al-Fihrist* | `sources/0385IbnNadim.Fihrist.Shia003355-ara1.mARkdown` | 1,421,690 |
| 6 | Naṣīr al-Dīn al-Ṭūsī (d. 672 AH / 1274 CE), *Taḥrīr al-Majisṭī* | `sources/0672NasirDinTusi.TahrirMajisti.PAL071701068-ara1.completed` | 99,892 |
| 5 | ʿArīb ibn Saʿīd al-Qurṭubī (d. ~370 AH / 980 CE), *Kitāb al-Anwāʾ* (*Calendar of Córdoba*) | `sources/0370CaribQurtubi.TartibAnwa.Filaha002-ara1.mARkdown` | 73,819 |
| 5 | al-Sharīf al-Jurjānī (d. 816 AH / 1413 CE), *al-Taʿrīfāt* | `sources/0816IbnMuhammadSharifJurjani.Tacrifat.Shamela0007312-ara1` | 516,207 |
| 4 | Abū ʿUbayda Maʿmar ibn al-Muthannā (d. 209 AH / 824 CE), *Majāz al-Qurʾān* | `sources/0209AbuCubayda.MajazQuran.Shamela0023630-ara1` | 930,322 |
| 4 | Ibn al-Haytham (d. 430 AH / 1040 CE), *Kitāb al-Manāẓir* | `sources/0430IbnHaytham.Manazir.ALCorpus00006-ara2` | 1,382,449 |
| 4 | Sibṭ al-Māridīnī (d. 895–912 AH / 1490–1506 CE), *Sharḥ al-Fuṣūl fī mawārīth al-umma* | `sources/0895SibtMaridini.SharhFusul.Shamela0012018-ara1` | 642,177 |
| 3 | Abū Zakariyyā al-Farrāʾ (d. 207 AH / 822 CE), *Maʿānī al-Qurʾān* | `sources/0207IbnZiyadFarra.MacaniQuran.Shamela0023634-ara1` | 2,198,838 |
| 3 | Abū Hilāl al-ʿAskarī (d. 395 AH / 1005 CE), *al-Furūq al-lughawiyya* | `sources/0395AbuHilalCaskari.FuruqLughawiyya.Shamela0010414-ara1` | 712,577 |
| 2 | Ibn Qutayba al-Dīnawarī (d. 276 AH / 889 CE), *Adab al-kātib* | `sources/0276IbnQutaybaDinawari.AdabKatib.JK000973-ara1` | 685,042 |
| 2 | Thābit ibn Qurra (d. 288 AH / 901 CE), *al-Madkhal ilā ʿilm al-ʿadad* (Nicomachus) | `sources/0288ThabitIbnQurra.MadkhalLiNiqumakhus.GRAR000060-ara1` | 288,882 |
| 2 | al-Zamakhsharī (d. 538 AH / 1144 CE), *Asās al-balāgha* | `sources/0538JarAllahZamakhshari.AsasBalagha.Shamela0021568-ara1` | 3,017,493 |
| 1 | Qusṭā ibn Lūqā (d. ~300 AH / 912 CE), *Kitāb Ibsīqlāwus fī l-maṭāliʿ* (Hypsicles *Anaphorikos*) | `sources/0300QustaIbnLuqa.IbsiqlausFiMatalic.GRAR000055-ara1` | 18,264 |
| 1 | Abū Naṣr al-Fārābī (d. 339 AH / 950 CE), *al-Alfāẓ al-mustaʿmala fī l-manṭiq* | `sources/0339AbuNasrFarabi.AlfazMustacmalaFiMantiq.JK010713-ara1.completed` | 147,221 |
| 1 | Maslama al-Majrīṭī (d. 398 AH / 1007 CE), *Taʿlīq ʿalā Baṭlamyūs fī tasṭīḥ al-kura* | `sources/0398MaslamaMajriti.TacliqCalaBatlamiyusFiTastih.PAL065900960-ara1.completed` | 24,552 |

## Scope Boundaries

- No files inside `E_PD_ALBATTANI_ZIJ_AR_LA_EN_V3_20261224/`, `al-battani/EN/glossary.tsv`, or any git repository were modified in this pass.
- Dedicated early Arabic *zīj* prose works not currently in OpenITI (e.g., al-Bīrūnī's *al-Qānūn al-Masʿūdī*, Ḥabash al-Ḥāsib, al-Ṣūfī's full *Ṣuwar al-kawākib*) are outside the saved corpus; astronomical cross-witnesses therefore draw on al-Ḥajjāj (828), Thābit ibn Qurra (3 treatises), Qusṭā ibn Lūqā, Ibn Rusta, Ibn al-Dāya, al-Masʿūdī, ʿArīb al-Qurṭubī, al-Qabīṣī, *Mafātīḥ al-ʿulūm*, Maslama al-Majrīṭī, al-Marzūqī, Ibn al-Haytham (2 treatises), al-Bīrūnī (*Taḥqīq mā li-l-Hind*), Naṣīr al-Dīn al-Ṭūsī, al-Qazwīnī, Ibn al-Qifṭī, Ibn Khaldūn, Sibṭ al-Māridīnī, and al-Tahānawī.
- `اختلاف الأفق` (`zij-ar.tex#p.34`, 2×) has no standalone headword in the 41-file corpus; `old_readers_ar.tsv` pairs al-Battānī's own Ch. 11 definition with classical definitions of `الأفق / دائرة الأفق`.
