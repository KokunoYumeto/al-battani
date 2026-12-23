"""front.py : cover, contents and appendix of the reader (upload/cover.tex, contents.tex, glossary.tex, glossary-zh.tex, back.tex)"""
import csv, re, common as c, nalt
from pathlib import Path
B = Path(c.B)
rd = lambda f: list(csv.DictReader(open(B / f, encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE))
def esc(s): return re.sub(r"([&%#_$])", r"\\\1", s or "").replace("«", "“").replace("»", "”")
def han(s): return re.sub(r"([\u2E80-\u9FFF\uF900-\uFAFF\u3000-\u303F\uFF00-\uFFEF](?:[\u2E80-\u9FFF\uF900-\uFAFF\u3000-\u303F\uFF00-\uFFEF·0-9 ]*[\u2E80-\u9FFF\uF900-\uFAFF\u3000-\u303F\uFF00-\uFFEF])?)", r"\\ZhW{\1}", s)
def arab(s): return re.sub(r"([\u0600-\u06FF](?:[\u0600-\u06FF\s]*[\u0600-\u06FF])?)", r"\\AR{\1}", s)
def gloss():
    G = rd("EN/glossary.tsv"); o = []
    for r in G:
        w = lambda k: arab(esc(r.get(k))); n = w("note"); ref = esc(r.get("reference"))
        o.append(r"\GRow{%s}{%s}{%s}{%s}{%s}" % (r"\\".join(r"\AR{%s}" % x.strip() for x in r["arabic"].split("/")), w("transliteration"), w("nallino_latin"), w("english") + (r"\ {\footnotesize(%s)}" % n if n else ""), ref))
    (c.UP / "glossary.tex").write_bytes(("\n".join(o) + "\n").encode())
    Z = rd("ZH/DICTIONARY_ZH.tsv"); N = rd("ZH/names_zh.tsv"); a = []
    for r in Z: a.append(r"\ZRow{%s}{%s}{%s}{%s}" % (esc(r["english"]), esc(r["arabic"]), han(esc(r["chinese"])), han(esc(r["reference"])) + ((r"\ " if r["reference"] else "") + han(esc(r["note"])) if r["note"] else "")))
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
    S("The Sabian Zīj"); row("", "Opening and list of the chapters", "ar-start", "la-n1", "en-start", "zh-start")
    for k, (n, t) in T.items(): row(n, t, *["%s-c%s" % (l, k) for l in ("ar", "la", "en", "zh")])
    S("The tables")
    KEY = {"kings": "tab-chronology", "places": "tab-geography", "climes": "tab-climes", "stars": "tab-stars", "status": "tab-status1211"}
    row("", "Nallino's notice before the tables", "ar-tab-notice", "", "en-tab-notice", "zh-tab-notice")
    for p, (k, en, la, zh) in nalt.TITLE.items():
        q = KEY.get(k); row("", en, "ar-" + q if q else "", "la-tf-" + k, "en-" + (q or "tf-" + k), "zh-" + (q or "tf-" + k))
    row("", "The astrological figure", "ar-tab-astrological", "la-nII.299", "en-tab-astrological", "zh-tab-astrological")
    S("Nallino on the text and the tables"); row("", "Notes to his translation (in the Latin at the foot of the pages)", "", "la-n1", "en-part-nte", "")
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
\vspace*{7mm}
\noindent{\LARGE\color{Ink}al-Battānī}\par
\vskip 7mm
\noindent{\color{Ink}\GSsize{31}{40}\AR{كتاب الزيج الصابئ}\par}
\vskip 5mm
\noindent{\fontsize{27}{32}\selectfont\color{Ink}The Sabian Zīj\par}
\vskip 3.5mm
\noindent{\Large\color{Ink}Opus astronomicum\quad\textcolor{Hairline}{\textbar}\quad\ZhW{《萨比积尺》}\par}
\vskip 5mm\Rule\vskip 5mm
\noindent{\large al-Battānī (Albategnius, died 929) observed the sky at Raqqa on the Euphrates and wrote this handbook of astronomy: 57 chapters of rules, with their reasons, and the tables to reckon with. Here are the Arabic text and tables after the edition of Carlo Alfonso Nallino (Milan, 1899–1907); Nallino's Latin translation, commentary, notes, glossary and indexes; an English translation of the Arabic and of all that Nallino wrote around it; and a Chinese translation of the book and its tables.\par}
\vskip 8mm
\newcommand{\ReadingChoice}[3]{\par\vskip 7pt\noindent\Go{#1}{\hbox to\linewidth{\vbox{\hbox{\fontsize{16}{19}\selectfont #2}\kern 4pt\hbox{\normalsize\color{Ink}#3}}\hfil\raisebox{8pt}{\normalsize\sffamily p.~\PageFor{#1}\enspace{\large\(\longrightarrow\)}}}}\par\vskip 7pt\Rule}
\noindent\Series{READ THE TEXT}\par\vskip 5pt\Rule
\ReadingChoice{ar-start}{Arabic\enspace\AR{العربيّة}}{the text and the tables of the Escorial manuscript, as Nallino printed them}
\ReadingChoice{la-start}{Latin}{Nallino's translation and all that he wrote on the book, with his tables}
\ReadingChoice{en-start}{English}{the book from the Arabic, and Nallino's writings on it from his Latin}
\ReadingChoice{zh-start}{Chinese\enspace\ZhW{中文}}{the book and its tables, translated from the Arabic}
\vskip 9mm
\noindent\begin{minipage}[t]{.47\linewidth}\Series{CONTENTS}\par\vskip 6pt\raggedright
\Go{contents}{The parts of the book, in four languages}\par\end{minipage}\hfill
\begin{minipage}[t]{.47\linewidth}\Series{EDITORIAL APPENDIX}\par\vskip 6pt\raggedright
\Go{glossary}{Glossary: Arabic, Latin, English}\par\smallskip\Go{glossaryzh}{The Chinese terms and names}\par\smallskip\Go{notation}{Numbers and signs}\par\smallskip\Go{edition}{Text, sources and credits}\par\end{minipage}\par
\vfill
\noindent\begin{minipage}{\linewidth}\raggedright\small The numbers in the right margin are the pages of Nallino's Arabic text; each opens the Arabic at that page, and from the Arabic the English. The bold numbers in the left margin are the pages of Nallino's Latin; each opens the same page in Latin or in English. The line at the head of each page leads to the same place in the other languages.\par\end{minipage}
\vskip 3.5mm\Rule\vskip 3mm
\noindent{\sffamily\small\color{Ink}Generated under the coordination of Floris Alderliefste}\par
\clearpage
"""
def build():
    g = gloss(); n = contents(); (c.UP / "cover.tex").write_bytes(COVER.encode()); print("front: glossary rows", g, "contents rows", n)
