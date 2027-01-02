"""front.py : cover, contents and appendix of the reader (upload/cover.tex, contents.tex, glossary.tex, glossary-zh.tex, back.tex)"""
import csv, re, common as c, nalt
from pathlib import Path
B = Path(c.B)
rd = lambda f: list(csv.DictReader(open(B / f, encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE))
def esc(s): return re.sub(r"\(~(\d)", r"(c.~\1", re.sub(r"([&%#_$])", r"\\\1", s or "").replace("«", "“").replace("»", "”"))
def han(s): return re.sub(r"([\u2E80-\u9FFF\uF900-\uFAFF\u3000-\u303F\uFF00-\uFFEF](?:[\u2E80-\u9FFF\uF900-\uFAFF\u3000-\u303F\uFF00-\uFFEF·0-9 ]*[\u2E80-\u9FFF\uF900-\uFAFF\u3000-\u303F\uFF00-\uFFEF])?)", r"\\ZhW{\1}", s)
def arab(s): return re.sub(r"([\u0600-\u06FF\u0750-\u077F\uFB50-\uFEFF](?:[\u0600-\u06FF\u0750-\u077F\uFB50-\uFEFF\s،؛؟]*[\u0600-\u06FF\u0750-\u077F\uFB50-\uFEFF])?)", lambda m: r"\AR{%s}" % c.mirror(m.group(1)), s)
def gloss():
    G = rd("EN/glossary.tsv"); o = []
    for r in G:
        w = lambda k: arab(esc(r.get(k))); n = w("note"); ref = w("reference")
        o.append(r"\GRow{%s}{%s}{%s}{%s}{%s}" % (r"\\".join(r"\AR{%s}" % c.mirror(x.strip()) for x in r["arabic"].split("/")), w("transliteration"), w("nallino_latin"), w("english") + (r"\ {\footnotesize(%s)}" % n if n else ""), ref))
    (c.UP / "glossary.tex").write_bytes(("\n".join(o) + "\n").encode())
    Z = rd("ZH/DICTIONARY_ZH.tsv"); N = rd("ZH/names_zh.tsv"); a = []
    for r in Z: a.append(r"\ZRow{%s}{%s}{%s}{%s}" % (esc(r["english"]), c.mirror(esc(r["arabic"])), han(esc(r["chinese"])), han(esc(r["reference"])) + ((r"\ " if r["reference"] else "") + han(esc(r["note"])) if r["note"] else "")))
    b = [r"\NRow{%s}{%s}{%s}" % (esc(r["english"]), han(esc(r["chinese"])), han(esc(r["note"]))) for r in N]
    (c.UP / "glossary-zh.tex").write_bytes(("\n".join(a) + "\n").encode()); (c.UP / "names-zh.tex").write_bytes(("\n".join(b) + "\n").encode())
    return len(G), len(Z), len(N)
def titles():
    t = (c.UP / "zij-en.tex").read_text(encoding="utf-8"); T = {}
    for m in re.finditer(r"\\UnitHead\{(Chapter [^{}]*)\}\{([^{}]*)\}\{", t):
        i = m.end(); d = 1; j = i
        while d: d += {"{": 1, "}": -1}.get(t[j], 0); j += 1
        x = re.sub(r"\\Ar\{\d+\}|\\footnote\{(?:[^{}]|\{[^{}]*\})*\}", "", t[i:j - 1]).strip().rstrip("."); T[m.group(2)] = (m.group(1).replace("Chapter ", ""), x)
    return T
def contents():
    T = titles(); o = []; row = lambda n, t, *k: o.append(r"\CRow{%s}{%s}%s" % (n, t, "".join("{%s}" % x for x in k)))
    S = lambda t: o.append(r"\CSub{%s}" % t)
    S("Before the text"); row("", "Nallino's preface: al-Battānī's life and works, the translations and the manuscript", "", "la-part-pre", "en-part-pre", "")
    row("", "Books and manuscripts that Nallino cites; his additions and corrections to Part I", "", "la-P25", "en-P25", "")
    S("The Sabian Zīj"); row("", "Opening and list of the chapters", "ar-a1", "la-n1", "en-start", "zh-start")
    for k, (n, t) in T.items(): row(n, t, *["%s-c%s" % (l, k) for l in ("ar", "la", "en", "zh")])
    S("The tables")
    KEY = {"kings": "tab-chronology", "places": "tab-geography", "climes": "tab-climes", "stars": "tab-stars", "status": "tab-status1211"}
    row("", "Nallino's notice before the tables", "ar-tab-notice", "", "en-tab-notice", "zh-tab-notice")
    for p, (k, en, la, zh) in nalt.TITLE.items():
        q = KEY.get(k); row("", en, "ar-" + q if q else "", "la-tf-" + k, "en-" + (q or "tf-" + k), "zh-" + (q or "tf-" + k))
    row("", "The astrological figure", "ar-tab-astrological", "la-nII.299", "en-tab-astrological", "zh-tab-astrological")
    S("Nallino on the text and the tables"); row("", "Notes to the Arabic text and tables (in Latin at the foot of the Arabic pages; a key in Arabic stands before the text)", "ar-key", "", "en-part-art", ""); row("", "Notes to his translation (in the Latin at the foot of the pages)", "", "la-n1", "en-part-nte", "")
    row("", "Commentary on the chapters", "", "la-part-com", "en-part-com", ""); row("", "Preface to the tables; additions and corrections to the three parts", "", "la-part-int", "en-part-int", ""); row("", "Notes under the tables of the places and the stars", "", "la-tf-places", "en-part-tno", ""); row("", "Notes on the tables", "", "la-part-not", "en-part-not", "")
    row("", "Glossary of al-Battānī's Arabic", "", "la-part-glo", "en-part-glo", ""); row("", "Indexes", "", "la-part-ind", "en-part-ind", "")
    (c.UP / "contents.tex").write_bytes((r"""\clearpage\Drop{contents}{0}{Contents}
\Banner{CONTENTS}{The parts of the book, in four languages}
\noindent The titles are those of the English translation. At its beginning each text has the list of its chapters in its own language. The numbers are pages of this reader and lead there.\par\medskip
\noindent\CHead\par\nobreak\vskip 3pt\Rule\vskip 3pt
{\small
""" + "\n".join(o) + "\n}\n\\clearpage\n").encode()); return len(o)
COVER = r"""\Drop{cover}{0}{al-Battānī, The Sabian Zīj}
\thispagestyle{empty}\noindent\Series{READING EDITION IN ARABIC, LATIN, ENGLISH AND CHINESE}\par
\vspace*{1.5mm}
\noindent{\LARGE\color{Ink}al-Battānī}\par
\vskip 3.5mm
\noindent{\color{Ink}\GSsize{31}{40}\AR{كتاب الزيج الصابئ}\par}
\vskip 3mm
\noindent{\fontsize{27}{32}\selectfont\color{Ink}The Sabian Zīj\par}
\vskip 3mm
\noindent{\Large\color{Ink}Opus astronomicum\quad\textcolor{Hairline}{\textbar}\quad\ZhW{《萨比积尺》}\par}
\vskip 3.5mm\Rule\vskip 3.5mm
\noindent{\large al-Battānī (Albategnius, died 929) observed the sky at Raqqa on the Euphrates and wrote this handbook of astronomy: 57 chapters of rules, with their reasons, and the tables to reckon with. Here are the Arabic text and tables after the edition of Carlo Alfonso Nallino (Milan, 1899–1907); Nallino's Latin translation, commentary, notes, glossary and indexes; an English translation of the Arabic and of all that Nallino wrote around it, his notes under the Arabic text and tables included; and a Chinese translation of the book and its tables.\par}
\vskip 1.5mm\noindent{\small Earlier translations: into Latin by Plato of Tivoli (twelfth century, printed in 1537 and 1645) and by Nallino (1903), into Castilian in the thirteenth century. Our English has been read beside all three. An English version of the Latin of 1645, made by AI, is in \href{https://sourcelibrary.org/book/de-scientia-stellarum-zij-al-sabi-albategnius}{Source Library}.\par}
\vskip 2.5mm
\newcommand{\ReadingChoice}[3]{\par\vskip 3pt\noindent\Go{#1}{\hbox to\linewidth{\vbox{\hbox{\fontsize{16}{19}\selectfont #2}\kern 3.5pt\hbox{\normalsize\color{Ink}#3}}\hfil\raisebox{8pt}{\normalsize\sffamily p.~\PageFor{#1}\enspace{\large\(\longrightarrow\)}}}}\par\vskip 3pt\Rule}
\noindent\Series{READ THE TEXT}\par\vskip 4pt\Rule
\ReadingChoice{ar-start}{Arabic\enspace\AR{العربيّة}}{the text and the tables of the Escorial manuscript, as Nallino printed them}
\ReadingChoice{la-start}{Latin}{Nallino's translation and all that he wrote on the book, with his tables}
\ReadingChoice{en-start}{English}{the book from the Arabic, and Nallino's writings on it from his Latin}
\ReadingChoice{zh-start}{Chinese\enspace\ZhW{中文}}{the book and its tables, translated from the Arabic}
\vskip 3mm
\noindent\begin{minipage}[t]{.47\linewidth}\Series{CONTENTS}\par\vskip 5pt\raggedright
\Go{contents}{The parts of the book, in four languages}\par\end{minipage}\hfill
\begin{minipage}[t]{.47\linewidth}\Series{EDITORIAL APPENDIX}\par\vskip 5pt\raggedright
\Go{glossary}{Glossary: Arabic, Latin, English}\par\vskip 1.5pt\Go{glossaryzh}{The Chinese terms and names}\par\vskip 1.5pt\Go{notation}{Numbers and signs}\par\vskip 1.5pt\Go{made}{How the English was made}\par\vskip 1.5pt\Go{edition}{Text, sources and credits}\par\end{minipage}\par
\vfill
\noindent\begin{minipage}{\linewidth}\raggedright\small The numbers in the right margin are the pages of Nallino's Arabic text; each opens the Arabic at that page, and from the Arabic the English. The bold numbers in the left margin are the pages of Nallino's Latin; each opens the same page in Latin or in English. The line at the head of each page leads to the same place in the other languages.\par\end{minipage}
\vskip 2mm\Rule\vskip 1.5mm
\noindent{\sffamily\small\color{Ink}Generated under the coordination of Floris Alderliefste}\par\vskip 1pt
\noindent{\scriptsize\color{Ink}AI-transcribed by Anthropic Claude Opus 5.5 at effort max (with Part~I front matter and pp.~1–53 by OpenAI ChatGPT at reasoning effort ultra, scan-checked by Claude Opus 5.6 at effort max). The English of the chapters AI-translated by OpenAI GPT-6.2 Sol at reasoning effort max, reviewed by Claude Opus 5.6 at effort high and max, and lexically aligned against primary Arabic sources by Google Gemini 4 Neon at extra high effort and Gemini 4 Carbon at high effort; Nallino's writings, tables, and Chinese AI-translated by Claude Opus 5.5 and 5.6 at effort max and GPT-6.2 Sol at reasoning effort max (his notes under the Arabic by Claude Opus 5.6 at effort max); AI-typeset by Claude Opus 5.6 at effort max.\par}
\clearpage
"""
def made():
    """how the English of the 57 chapters was made: the instruction on the voice as it was sent, God or Allah, one passage under the five prompts that were tried -> english-made.tex"""
    def mk(s): s = s.replace("إنّ، قد، إنّما، أمّا … فـ، لكنّ، بل، فإنّ", "إنّ, قد, إنّما, أمّا … ف, لكنّ, بل, فإنّ"); return re.sub(r"\*([^*]+)\*", r"\\emph{\1}", arab(esc(re.sub(r"\{\{[^}]*\}\} ?", "", s))))
    s = (B / "EN/voice/instructions_chapters.txt").read_text(encoding="utf-8")
    r4 = re.search(r"(?m)^\d+\. (The author's voice is the heart.*)$", s)[1]; v = s[s.index("THE VOICE\n") + 10:]; v = v[:v.index("American spelling")].strip().split("\n")
    o = [r"\clearpage\Drop{made}{0}{How the English was made}", r"\Banner{EDITORIAL APPENDIX\quad /\quad 4}{How the English was made}", r"\newcommand{\VoiceQ}[1]{\par{\leftskip=7mm\rightskip=7mm\noindent #1\par}\vskip 3pt}\newcommand{\VoiceI}[1]{\par{\leftskip=12mm\rightskip=7mm\parindent=-5mm\indent #1\par}\vskip 1pt}",
        r"\noindent The 57 chapters and the eight short ones after them were translated from the Arabic on 24 December 2026 by an AI model, GPT-6.2 Sol of OpenAI, at its highest effort. A first translation of October 2026 was accurate, but stiff. It had been checked against the Arabic and against Nallino's Latin, so it served in the reading: six readers (Claude Opus 5.6 at effort high) compared the new English, sentence by sentence, with the Arabic and with the old one, and did every sum. To measure the reading, changes of meaning had been put into their copies at 19 places; they found all 19. Claude Opus 5.6 at effort max decided their other findings one by one. In January 2027 nine more readers set the English beside the two medieval translations, the Latin of Plato of Tivoli and the Castilian of King Alfonso~X, which were made from other Arabic copies. Again changes of meaning had been put into their copies, 23 in the chapters that they read, and they found all 23. Where al-Battānī has a slip, the English keeps it and a note says what is right. Where the old translations show that the slip is only the manuscript's, the English follows them, and the note gives the reading of the manuscript. For the earlier translations see p.~\Go{edition}{\PageFor{edition}}.\par",
        r"\Subhead{What the translator was asked}", r"\noindent The translator was given the text in whole paragraphs, a glossary, and rules: every sentence in full, nothing added, the numbers as they stand. About the voice it was told what follows. It is a general text; it says nothing about al-Battānī himself, and what he is like, the translator had to hear in his book. The complete files are on \href{https://github.com/KokunoYumeto/al-battani/tree/main/EN/voice}{GitHub}.\par\smallskip",
        r"{\small"] + [r"\VoiceQ{%s}" % mk(r4)] + [(r"\VoiceI{%s}" if re.match(r"[a-j]\. ", x) else r"\VoiceQ{%s}") % mk(x) for x in v] + ["}", r"\medskip", r"""\noindent \textbf{God or Allah.} We were not sure whether the English should say “God” or “Allah”. It says “God”, because the translation that we preferred as a whole, among five trials, says so; \emph{in shāʾ Allāh} stays, as “inshallah”. If you know more about this than we do, please tell us, in \href{https://github.com/KokunoYumeto/al-battani/issues}{an issue on GitHub}. We are happy to change it to whatever is right.\par"""]
    P = (B / "EN/voice/prompts_compared.md").read_text(encoding="utf-8"); P = P[P.index("### Al-Battānī on the length of the year"):]; P = P[:P.index("\n### ", 5)]; A = dict(re.findall(r"(?m)^\*\*(\d)\. [^*]*\*\* (.*)$", P)); assert sorted(A) == list("12345"), sorted(A)
    T = [("1", "The general text; a page on how al-Battānī talks, with sentences of his and our English for them; a warning against the solemn voice of old translations"), ("2", "The same without the warning"), ("3", "The general text only"), ("4", "The general text and a list of things to avoid"), ("5", "The general text and the two sentences on imagery and formality, as printed above")]
    o += [r"\Subhead{One passage under five prompts}", r"\noindent Before the book was translated, the same model was given seventeen passages of al-Khwārizmī and al-Battānī under five prompts, once each. Only the part about the voice differed. Here is al-Battānī on the length of the year, from \Go{en-c27}{chapter 27}, in the five versions. That is too little to measure anything, but here is what we saw when we read them side by side.\par\smallskip",
        r"\noindent With the page about the author (1 and 2) he talks more than he does in Arabic: he calls an opinion unsound, and here it is “a rotten idea, and very plainly rotten”. With the general text alone (3) some of his images grew paler. With the list of prohibitions (4) the English was exact, and stiff in places. With the two sentences more (5) his images and the length of his sentences were there, and we took this one.\par"]
    for n, t in T: o.append(r"\par\addvspace{7pt}\needspace{4\baselineskip}\noindent{\sffamily\footnotesize\bfseries\color{Ink}%s\quad %s}\par\nobreak\vskip 1pt\noindent %s\par" % (n, t, mk(A[n])))
    o.append(r"\medskip\noindent\textbf{In the book} (the fifth prompt, a later run, read beside the Arabic): see p.~\Go{en-c27}{\PageFor{en-c27}}.\par"); (c.UP / "english-made.tex").write_bytes(("\n".join(o) + "\n").encode()); return len(v)
def build():
    print("how the English was made: paragraphs of the instruction", made())
    g = gloss(); n = contents(); (c.UP / "cover.tex").write_bytes(COVER.encode()); print("front: glossary rows", g, "contents rows", n)
