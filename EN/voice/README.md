# How the English of the 57 chapters was made

The 57 chapters of al-Battānī's *Zīj* and the eight short ones after them were translated from the Arabic once more on 24 December 2026. The first English, of October 2026, was accurate, but stiff.

## The instruction

The translator, GPT-6.2 Sol (OpenAI) at reasoning effort max, got the Arabic in whole paragraphs, a glossary, and rules: every sentence in full, nothing added, the numbers as they stand, a mistake of the original translated as it is and reported. About the voice it got one general text, which we also use for other authors. It asks the translator to imagine the author speaking today, the same person with the same temper, and it ends with this:

> Keep the original imagery. Be exactly as formal as the author intended to sound: if the English sounds more formal than the author would have sounded to their audience then, it is too formal; if it sounds less formal, it is not formal enough.

It says nothing about al-Battānī himself. We had tried that first: a page on how he talks, with sentences of his and our English for them. It made him talk more than he does. The same passages under five prompts, and what each prompt gave: [prompts_compared.md](prompts_compared.md).

## The steps

1. Misprints of the Arabic print that Nallino lists or that the sense shows were corrected in the text that the translator got (59 places).
2. The translation: 599 paragraphs, 76,000 Arabic words, 110,000 English words, in 23 requests over the batch interface, for $5.33.
3. Programs compared page marks, numbers, brackets and the letters of the figures with the Arabic.
4. Six readers (Claude Opus 5.6 at effort high) read the new English whole beside the Arabic and beside the first English, which had been checked against the Arabic and against Nallino's Latin, and did the sums. To see how well they read, changes of meaning had been put into their copies in 19 places; they found all 19.
5. Their other findings, 447 with those on the notes, were decided one by one by Claude Opus 5.6 at effort max: 311 changes of the English, 85 changes of the notes, 35 new notes; 16 needed nothing.
6. Last, the words for peoples, religions and countries were looked at once more beside the Arabic. A glossary carries the view of the people it was taken from: Nallino's Latin calls the emperor Julian “the pagan”, and our tables had taken that over; the Arabic has *al-ḥanīf*, a word that the Qurʾān uses of Abraham. Such words are kept now, and what stands before the tables of the kings explains them.


7. In January 2027 the English was read beside the two medieval translations, which were made from other Arabic copies: [january_2027.md](january_2027.md).

## What we noticed

- The new translator found many slips of the text that the first English had passed over, because it was asked to report them. 35 of them have a note now. Each was reckoned again before it was entered.
- It is better to look at such words in the glossary before the translation goes out than after it.
- One word for one thing does not come by itself over 23 requests, even with a glossary. The readers' most frequent remark was a technical word that changed from chapter to chapter.
- We were not sure whether the English should say “God” or “Allah”. It says “God”, because the translation that we preferred as a whole, among five trials, says so; in shāʾ Allāh stays, as “inshallah”. If you know more about this than we do, please tell us, in [an issue](https://github.com/KokunoYumeto/al-battani/issues). We are happy to change it to whatever is right.

## Files

| File | Content |
|---|---|
| [prompts_compared.md](prompts_compared.md) | the same passages of al-Khwārizmī and al-Battānī under five prompts, and what each prompt gave |
| [translation_general_example.txt](translation_general_example.txt) | the fifth of these prompts, whole, as it was sent for al-Khwārizmī's *Algebra* |
| [instructions_chapters.txt](instructions_chapters.txt) | the instruction as it was sent, with the glossary |
| [instructions_reading.txt](instructions_reading.txt) | the brief for the readers |
| [january_2027.md](january_2027.md) | the reading beside the Latin of Plato of Tivoli and the Castilian |
| [january_2027_changes.tsv](january_2027_changes.tsv) | every sentence and note that was changed then, with what stood there before |
| [instructions_reading_beside.txt](instructions_reading_beside.txt) | the two briefs for those readers |

Everything in this folder is dedicated to the public domain (CC0 1.0).
