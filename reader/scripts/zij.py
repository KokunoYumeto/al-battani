"""zij.py : the English and the Chinese translation of the Zij, from the checked books of the repository (EN/zij_en.tex, ZH/zij_zh.tex and their tables)."""
import re, common as c
FIRST = {}                                   # Arabic pages that a text marks: lang -> [pages in order]
def arpages(lang, s):
    def f(p): FIRST.setdefault(lang, []).append(p.strip()); return r"\Ar{%s}" % p.strip()
    return c.sub_macro(s, "ArPage", f)
def notes(s, lang):
    s = s.replace(r"\xeCJKnobreak ", r"\NB ").replace(r"\xeCJKnobreak", r"\NB ")
    return s
def chinese(s):
    """Chinese quotation marks and dashes are those of the Chinese face"""
    H = "\u2E80-\u9FFF\uFF00-\uFFEF"
    s = s.replace("——", r"\ZD{}").replace("……", r"\ZE{}").replace("“", r"\ZL{}").replace("”", r"\ZR{}")
    s = re.sub(r"(?<=[%s])·(?=[%s])" % (H, H), r"\\ZP{}", s)
    return s
def item(m):
    a, n, b, x = m.groups(); return r"\ChItem{%02d}{%s}{%s}" % (int(n), n, (a or "") + (b or "") + x) + "\n"
def common_body(b, lang):
    b = c.scripts(b); b = notes(b, lang)
    b = re.sub(r"\\par\\noindent\\hangindent=2em\\hangafter=1 (\\ArPage\{\d+\})?\\makebox\[2em\]\[l\]\{(\d+)\.\}(\\ArPage\{\d+\})?(.*?)\\par\n", item, b, flags=re.S)
    b = arpages(lang, b)
    def row(m): FIRST.setdefault(lang, []).append(m.group(2)); return m.group(1) + r"\ArAlso{%s}" % m.group(2) + m.group(3)
    b = re.sub(r"(\\multicolumn\{\d+\}\{l\}\{\\footnotesize\\color\{gray\})(?:Ar\.\\,p\.|阿文)\\,(\d+)(\}\\\\)", lambda m: row(m).replace(r"\color{gray}", r"\sffamily") , b)
    b = b.replace(r"\textsuperscript{,}", r"\NoteComma ")
    b = re.sub(r"\n\\par (?=\S)", "\n\n", b); b = b.replace(r"\par" + "\n", "\n")
    b = re.sub(r"\n{3,}", "\n\n", b)
    return b
def build(lang):
    d, f = {"en": ("EN", "zij_en.tex"), "zh": ("ZH", "zij_zh.tex")}[lang]; t = (c.B / d / f).read_text(encoding="utf-8")
    i = t.index("\\par\\clearpage\n"); b = t[i + len("\\par\\clearpage\n"):t.rindex("\\input{")]
    heads = {}
    def chap(title, nn, page, note):
        if lang == "en": m = re.match(r"(Chapter \d+)\. (.*)", title, re.S); u, ti = m.group(1), m.group(2)
        else: m = re.match(r"(第\d+章)　(.*)", title, re.S); u, ti = m.group(1), m.group(2)
        heads[nn] = ti; return r"\UnitHead{%s}{%s}{%s}{%s}{%s}" % (u, nn, ti, note + page, c.pdfstr(re.sub(r"\\emph\{([^}]*)\}|\$", r"\1", u + ". " + ti)))
    def sec(title, nn, page, note):
        m = re.match(r"([A-H])\. (.*)", title, re.S); u = ("Chapter " if lang == "en" else "") + m.group(1) + ("" if lang == "en" else "章"); heads[nn] = m.group(2)
        return r"\UnitHead{%s}{%s}{%s}{%s}{%s}" % (u, nn, m.group(2), note + page, c.pdfstr(re.sub(r"\\emph\{([^}]*)\}|\$", r"\1", m.group(1) + ". " + m.group(2))))
    b = c.sub_macro(b, "ChapterHead", chap, 4); b = c.sub_macro(b, "SectionHead", sec, 4)
    b = common_body(b, lang)
    t = (c.B / d / {"en": "tables_en.tex", "zh": "tables_zh.tex"}[lang]).read_text(encoding="utf-8"); t = common_body(t, lang)
    t = re.sub(r"\\newcolumntype.*\n", "", t)
    t = re.sub(r"\\clearpage\\pdfbookmark\[0\]\{(.*?)\}\{tables\}\{\\Large\\bfseries (.*?)\\par\}\\medskip", lambda m: r"\PartTitle{tab}{%s}{%s}" % (m.group(2), c.pdfstr(m.group(1))), t)
    t = re.sub(r"\\pdfbookmark\[1\]\{(.*?)\}\{(tab-[a-z0-9-]+)\}\{\\large\\bfseries (.*?)\\par\}", lambda m: r"\TabHead{%s}{%s}{%s}" % (m.group(2), m.group(3), c.pdfstr(m.group(1))), t)
    if lang == "zh": b, t = chinese(b), chinese(t)
    t = re.sub(r"(\\begin\{landscape\}.*?\\end\{landscape\})", lambda m: m.group(1).replace(r"\needspace{6\baselineskip}", r"\needspace{7\baselineskip}"), t, flags=re.S).replace(r"\needspace{6\baselineskip}", r"\needspace{11\baselineskip}")          # no title of a table without its first rows
    i = t.find(r"\TabHead{tab-astrological}")                      # the figure's table and its notes stand on one page
    if i > 0:
        j = t.index(r"\end{longtable}", i); h, x, y = t[i:j].partition(r"\endhead"); a = r"{\footnotesize\setlength{\tabcolsep}{2.5pt}\begin{longtable}"; assert a in h
        h = re.sub(r"\\textbf\{(\w+)\}", lambda m: r"{\scriptsize\textbf{%s}}" % m.group(1), h.replace(a, r"{\footnotesize\renewcommand{\arraystretch}{0.88}" + a[len(r"{\footnotesize"):])); t = t[:i] + h + x + y + t[j:]
    b = re.sub(r"\\begin\{landscape\}(\\begin\{center\}.*?)\\begin\{tabular\}(.*?)\\end\{tabular\}(.*?)\\end\{landscape\}", lambda m: m.group(1) + r"\adjustbox{max width=\linewidth}{\begin{tabular}" + m.group(2) + r"\end{tabular}}" + m.group(3), b, flags=re.S)   # the two tables of orders stand upright
    (c.UP / ("zij-%s.tex" % lang)).write_bytes(b.encode("utf-8")); (c.UP / ("zijtab-%s.tex" % lang)).write_bytes(t.encode("utf-8"))
    return heads
if __name__ == "__main__":
    for l in ("en", "zh"): h = build(l); print(l, len(h), "heads", len(FIRST[l]), "Arabic pages marked")
    t = (c.UP / "zijtab-en.tex").read_text(encoding="utf-8"); print(re.findall(r"\\pdfbookmark.{0,80}", t)[:5]); print(sorted(set(re.findall(r"\\[A-Za-z@]+", "".join((c.UP / f).read_text(encoding="utf-8") for f in ("zij-en.tex", "zij-zh.tex", "zijtab-en.tex", "zijtab-zh.tex"))))))
