"""artab.py : the Arabic tables of Part III (S13), one printed page to a page."""
import re, common as c
FILES = [("notice/p3_note227.tex", "tab-notice", "تنبيه"), ("chronology/p3_chronology.tex", "tab-chronology", "جداول التأريخ"), ("geography/p3_geography.tex", "tab-geography", "جداول البلدان"), ("diagrams/p3_climates.tex", "tab-climes", "دائرة الاقاليم"),
         ("diagrams/p3_rosa.tex", "tab-astrological", "دائرة ارباب الحدود والمثلّثات والوجوه"), ("star_catalogue/p3_star_catalogue.tex", "tab-stars", "جداول الكواكب الثابتة"), ("status_1211/p3_status_1211.tex", "tab-status1211", "حالات الكواكب الثابتة المشهورة")]
DIGIT = str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789"); PAGES = []
def conv(b):
    out = []
    for piece in re.split(r"(\\begin\{Arabic\}.*?\\end\{Arabic\})", b, flags=re.S):
        if piece.startswith(r"\begin{Arabic}"):
            p = re.sub(r"\\textsuperscript\{([^}]*)\}", r"\\LR{\\textsuperscript{\1}}", piece[len(r"\begin{Arabic}"):-len(r"\end{Arabic}")]); p = re.sub(r"(?<![\\A-Za-z{])[()](?![A-Za-z])", lambda m: m.group(0).translate(c.SWAP), p)
            # a turned box stands in a left-to-right piece of its own
            q, i = [], 0
            for m in re.finditer(r"\\rotatebox(?:\[[^\]]*\])?\{-?\d+\}\{", p): k = c.close(p, m.end() - 1); q.append(p[i:m.start()] + r"\LR{" + p[m.start():m.end()] + r"\RtoL{" + p[m.end():k - 1] + "}}}"); i = k
            p = "".join(q) + p[i:]; p = p.replace(r"\begin{center}", r"\begin{center}\leavevmode ").replace(r"\begin{tabular}{", r"\begin{tabular}[t]{")
            # the words of a centred cell that is no paragraph need their own direction
            p = c.sub_macro(p, "multicolumn", lambda n, spec, x: r"\multicolumn{%s}{%s}{%s}" % (n, spec, x if "\\parbox" in x or " " not in re.sub(r"\\[A-Za-z]+|\{[^}]*\}", "", x).strip() else r"\RtoL{%s}" % x), 3)
            piece = r"\begin{RightToLeft}{AR}" + p + r"\end{RightToLeft}"
        out.append(piece)
    s = c.scripts("".join(out)).replace(r"\AbjadOver", r"\Over"); s = re.sub(r"\\Name\{", r"\\Name{", s)
    s = s.replace("|p{84mm}|", "|p{80mm}|").replace("|c|p{36mm}|", "|c|p{30mm}|").replace("}p{6.3mm}", "}p{6.0mm}")
    return s
def build(names=None):
    L = []
    for f, key, title in FILES:
        t = (c.B / "S13" / f).read_text(encoding="utf-8"); b = t[t.index("\\begin{document}") + 16:t.rindex("\\end{document}")].strip(); w = 210 - 2 * int(re.search(r"margin=(\d+)mm", t).group(1))
        b = b.replace(r"\noindent{\large\textarabic{٢٤٣}}\hfill Fol. 196,v.\hfill\mbox{}\par", r"\noindent\mbox{}\hfill Fol. 196,v.\hfill{\large\textarabic{٢٤٣}}\par")
        head = re.compile(r"(?:\\clearpage\s*)?(?:\\noindent\\mbox\{\}\\hfill ?(Fol\.[^\\]*)\\hfill)?\{\\large ?\\textarabic\{([٠-٩]+)\}\}\\par\\vspace\{[^}]*\}\s*")
        P = head.split(b); assert not P[0].strip(), (f, P[0][:80]); first = True
        for i in range(1, len(P), 3):
            fol, pg, body = P[i], P[i + 1].translate(DIGIT), P[i + 2]; PAGES.append(pg)
            if fol: body = r"\begin{center}%s\end{center}" % fol.strip() + "\n" + body
            if L and L[-1][0] == pg: L[-1][1] += "\n\\par\\vspace{6mm}\n" + (r"\TabHere{%s}{%s}" % (key, c.pdfstr(title)) if first else "") + conv(body).strip(); first = False; continue
            L.append([pg, (r"\TabKey{%s}{%s}" % (key, c.pdfstr(title)) if first else "") + "\n\\begin{TablePage}{%s}{%dmm}\n%s" % (pg, w, conv(body).strip())]); first = False
    (c.UP / "zijtab-ar.tex").write_bytes((re.sub(r"\\par\\vfill\\hfill \d+\s*(?=\n\\end\{TablePage\})", "", "\n".join(x + "\n\\end{TablePage}" for _, x in L)).replace(r"\TabKey{tab-chronology}", r"\clearpage\let\Cur\firstmarks\TabKey{tab-chronology}", 1) + "\n\\clearpage\\let\\Cur\\CurMark\n").encode("utf-8"))
if __name__ == "__main__": build(); print(len(PAGES), PAGES)
