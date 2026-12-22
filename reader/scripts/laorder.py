"""laorder.py : the parts of Nallino's Latin book in the order of the print"""
import common as c
LAT = [("pre-la", "Praefatio"), ("zij-la", ""), ("com-la", "Adnotationes ad versionem"), ("int-la", "Praefatio Partis II"), ("tab-la", "Tabulae"), ("not-la", "Adnotationes ad tabulas"), ("glo-la", "Glossarium"), ("ind-la", "Indices")]
def lain(parts):
    o = []
    for f, ti in LAT:
        if f not in parts: continue
        h = r"\clearpage\pagestyle{zij}" if f == "zij-la" else r"\clearpage\pagestyle{nal}\NalPart{%s}{%s}{%s}" % (f[:3], ti, c.pdfstr(ti))
        if f in ("int-la", "not-la", "glo-la", "ind-la"): h = r"\clearpage\PartTwo" + h
        if f == "tab-la": o.append(r"\WidePages\marks\UnMarks{%s}\input{tab-la}\NormalPages" % ti); continue
        if f == "ind-la": o.append(h + r"\begin{multicols}{2}\InCols \input{ind-la}\end{multicols}")
        elif f == "glo-la": o.append(h + r"{\linespread{1.17}\selectfont\input{glo-la}\par}")
        else: o.append(h + r"\input{%s}" % f)
    if o: o[0] = o[0].replace(r"\clearpage", "", 1)
    return "\n".join(o) + r"\clearpage\PartOne\pagestyle{zij}"
