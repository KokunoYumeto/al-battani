"""enpart.py : the English of Nallino's prefaces, notes, commentary, glossary and indexes, from the unit files in EN/nallino/text.
His page numbers stand in the margin at the place that answers the lines of his pages (to the nearest sentence or word)."""
import importlib.util, re, collections, common as c, onerun, latin as L
from pathlib import Path
E = Path(c.B) / "EN/nallino"
_s = importlib.util.spec_from_file_location("build_nallino", E / "build_nallino.py"); N = importlib.util.module_from_spec(_s); _s.loader.exec_module(N)
PARTS = [("pre-en", "P1", "Nallino's preface"), ("nte-en", "N", "Nallino's notes to his translation"), ("com-en", "A", "Nallino's commentary"), ("int-en", "P2", "Nallino's preface to Part II"),
         ("not-en", "T", "Nallino's notes on the tables"), ("glo-en", "G", "Nallino's glossary"), ("ind-en", "I", "Nallino's indexes")]
A0, A1 = "\uF8F0", "\uF8F1"; REP = collections.defaultdict(list); ANCH = collections.defaultdict(list)
ROWS, WHERE = N.load_sources(); PG = {}
def roman(n):
    o = ""
    for v, x in ((50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")):
        while n >= v: o += x; n -= v
    return o
for _r in ROWS:
    if 10 <= int(_r["pdf"]) <= 89 and not _r["page"].strip("[]"): _r["page"] = roman(int(_r["pdf"]) - 9)
    if _r["page"]: PG.setdefault(int(_r["pdf"]), _r["page"].strip("[]"))
MASK = re.compile(r"\\\[.*?\\\]|\$[^$]+\$|\[\^[^\]]+\]|\{[^{}]*\}|[\u0590-\u074F\u0750-\u077F\uFB50-\uFEFF][\u0590-\u077F\uFB50-\uFEFF\s«».…]*", re.S)
def place(text, cuts):
    """the page marks put into the text: each before the sentence or the word nearest to its share of the lines"""
    if not cuts: return text
    bad = set()
    for m in MASK.finditer(text): bad.update(range(m.start(), m.end() + 1))
    sp = [i + 1 for i, ch in enumerate(text) if ch == " " and i not in bad and i + 1 not in bad and i + 1 < len(text)]; st = [i for i in sp if text[i - 2] in ".;:»" and not re.search(r"\b(?:p|pp|l|ll|n|nn|f|ff|vol|ch|chs|t|ed|cf|cfr|cod|vers|no|nr|sqq|sq)\.$", text[max(0, i - 7):i - 1])]
    ins = []
    for fr, p in cuts:
        q = fr * len(text)
        if fr <= 0 or not sp: ins.append((0, p)); continue
        a = min(sp, key=lambda i: abs(i - q)); b = min(st, key=lambda i: abs(i - q)) if st else None; ins.append((b if b is not None and abs(b - q) <= 130 else a, p))
    o = []; k = 0
    for i, p in sorted(ins, key=lambda x: x[0]): o.append(text[k:i]); o.append(A0 + p + A1); k = i
    return "".join(o) + text[k:]
def note(key, NT): p, k = key.split("."); return k, PG[int(p)], NT[key]
def disp(lab, math, NT, tn):
    after = []
    def mk(m):
        if m.group(1) == "n": after.append(r"\footnotetext{%s}" % tn.pop(0)); return r"\mbox{\footnotemark{}}"
        k, p, t = note(m.group(1), NT); after.append(r"\PrText{%s}{%s}{%s}" % (k, p, t)); return r"\mbox{\PrMark{%s}}" % k
    math = re.sub(r"\[\^([^\]]+)\]", mk, math.strip()); return r"\LDisp{%s}{$\displaystyle %s$}" % (lab, math) + "".join(after)
def inl(s, NT=None, tn=None):
    out = []; NT = NT or {}; tn = [] if tn is None else tn
    s = re.sub(r"\{syr:[^{}]*\}|[\u0700-\u074f](?:[\u0700-\u074f\u0300-\u036f\s]*[\u0700-\u074f\u0300-\u036f])?", lambda m: m.group(0) if m.group(0)[0] == "{" else "{syr:" + m.group(0) + "}", s)
    P = re.split(r"(\\\[.*?\\\]|\$[^$]+\$|\[\^[^\]]+\])", s)
    for i, part in enumerate(P):
        if part == "[^n]": out.append(r"\footnote{" + tn.pop(0) + "}")
        elif part.startswith("[^"): out.append(r"\PrNote{%s}{%s}{%s}" % note(part[2:-1], NT))
        elif part.startswith(r"\["):
            m = re.match(N.LABEL, part[2:-2].strip()); out.append(disp(inl(m.group(1), NT, tn) if m else "", m.group(2) if m else part[2:-2], NT, tn))
            rest = "".join(P[i + 1:]).strip()
            if rest and not rest.startswith(r"\["): out.append(r"\noindent{}"); P[i + 1] = P[i + 1].lstrip()
        elif part.startswith("$"): out.append(part)
        else: out.append(N.plain(part))
    return re.sub(r"\{\\greekfont ([^{}]*)([^{}])\}\u0304", lambda m: (r"{\greekfont %s}" % m.group(1) if m.group(1) else "") + r"\Over{{\greekfont %s}}" % m.group(2), "".join(out))
def table(b, NT, tn):
    span = lambda x: (int(m.group(1)), x[m.end():]) if (m := re.match(r"<(\d+)>\s*", x)) else (1, x)
    R = [r for r in b["text"]]; after = []
    n = max(sum(span(x)[0] for x in re.split(r"\s*\|\s*", r[2:] if r.startswith("! ") else r)) for r in R if r.strip() != "---"); spec = b.get("spec") or "l" * n; size = b.get("size") or "small"
    def cell(x):
        o = []
        for p in re.split(r"(\[\^[^\]]+\])", x):
            if p == "[^n]": o.append(r"\footnotemark{}"); after.append(r"\footnotetext{%s}" % tn.pop(0))
            elif p.startswith("[^"): k, pg, t = note(p[2:-1], NT); o.append(r"\PrMark{%s}" % k); after.append(r"\PrText{%s}{%s}{%s}" % (k, pg, t))
            else: o.append(inl(p))
        return "".join(o)
    def lines(x, h):
        q = [(r"\emph{%s}" % cell(p)) if h and p.strip() else cell(p) for p in x.split(" // ")]; return q[0] if len(q) == 1 else r"\begin{tabular}[b]{@{}c@{}}" + r"\\".join(q) + r"\end{tabular}"
    out = []
    for r in R:
        if r.strip() == "---": out.append(r"\midrule"); continue
        h = r.startswith("! "); C = [span(x) for x in re.split(r"\s*\|\s*", r[2:] if h else r)]; C += [(1, "")] * (n - sum(k for k, _ in C))
        out.append(" & ".join(lines(x, h) if k == 1 else r"\multicolumn{%d}{c}{%s}" % (k, lines(x, h)) for k, x in C) + r" \\")
    return "{\\" + size + r"\LTab{" + spec + "}{" + "\n".join(out) + "}}" + "".join(after)
def grid(b, tn):
    M = L.MODS["S07"]; M.COLS.update({"indent": 0, "cols": [], "pad": (3.0, 2.0)}); I = [(m.group(1), m.group(2)) if (m := re.match(r"\.(\w+)\s?(.*)$", l)) else ("row", l) for l in b["text"]]
    pad = next(t for k, t in I if k == "colpad"); M.COLS["pad"] = tuple(float(x) for x in pad.split()); a, z = L.extent(M, I); M.COLS.update({"indent": 0, "cols": [], "pad": (3.0, 2.0)})
    return r"\begin{LBlock}{%.1fmm}{%.1fmm}" % (a, 188 - z) + "\n" + figs(L.special(M, I, "EN", "grid")) + "\n" + r"\end{LBlock}"
def figs(t): return t
def figure(b):
    n = b["file"]; p = E / "figures" / (n + ".tex"); cap = r"\LCenter{\footnotesize %s}" % inl(" ".join(b["text"])) if b["text"] else ""
    if n == "AB01-PDF0409-F01": t = r"\Armilla"
    elif p.exists(): t = "\n".join(l for l in p.read_text(encoding="utf-8").split("\n") if not l.lstrip().startswith("%")).strip().rstrip("%").rstrip()
    else: t = L.inline(r"\input{%s}" % n)
    return r"\LFig{%s}" % t + cap
def arabic(b, idx):
    t = " ".join(b["text"]) if b["text"] else " ".join(ROWS[x]["text"] for x in idx); t = re.sub(r"\{ar:([^{}]*)\}", r"\1", t); t = c.mirror(t); t = re.sub(r"\{sup:\*?([^{}]*)\}", lambda m: "@@" + m.group(1) + "@@", t)
    return r"\LArab{%s}" % re.sub(r"@@([^@]*)@@", r"\\textsuperscript{\1}", N.tex_escape(t))
def build():
    units = N.read_tsv(E / "units.tsv"); done = []
    for f, part, title in PARTS:
        O = []; last = None; SEEN = set()
        for u in units:
            if u["part"] != part: continue
            un, B = N.parse(E / "text" / (u["unit"] + ".txt")); NT = {}; nh = 0
            for b in B:
                if b["kind"] == "f": NT[b["key"]] = inl(" ".join(b["text"])) + "".join(r" [\emph{Translator:} %s]" % inl(x) for x in b["notes"])
            for b in B:
                k = b["kind"]
                if k == "f": continue
                idx = [x for a, z in b["ranges"] for x in range(WHERE[a], WHERE[z] + 1)]; P = [ROWS[x]["page"].strip("[]") for x in idx if ROWS[x]["section"] == "body" or part in "NI"]; cuts = []; text = " ".join(b["text"])
                if part == "N": m = re.match(r"p\. (\d+), n", text); P = [m.group(1)] if m else []
                for i, p in enumerate(P):
                    if p and p != last and p not in SEEN: SEEN.add(p); cuts.append((i / len(P), p))
                if P: last = cuts[-1][1] if cuts else last
                for _, p in cuts: ANCH[part].append(p)
                tn = [inl(x) for x in b["notes"]]; lead = "".join(A0 + p + A1 for _, p in cuts)
                if k in "pec" and b["cont"] is not None:
                    t = inl(place(text, cuts), NT, tn) + "".join(r"\footnote{%s}" % x for x in tn)
                if k == "part": lead and O.append("KEEP" + lead); continue
                if k == "h":
                    h = inl(text, NT, tn); x = "".join(r"\footnote{%s}" % q for q in tn); bm = c.pdfstr(re.sub(r"\[\^[^\]]*\]|\*", "", text))
                    O.append(r"\setcounter{footnote}{0}" + (r"\ComHead{%s}{%s}{%s}{%s}" % (h, un, lead, bm) if part == "A" and "footnote" not in h + x else r"\NHead{%s}{%s%s%s}{%s}" % (un + ("" if nh == 0 else chr(96 + nh)), lead, h, x, bm))); nh += 1
                elif k == "c":
                    m = re.match(r"\*\*(\w)\*\*\) — (.*)$", text) if part == "A" else None
                    if m:
                        t = inl(m.group(2), NT, tn := [inl(x) for x in b["notes"]]) + "".join(r"\footnote{%s}" % x for x in tn); q = re.match(r"(?:App\. \w, )?pp?\. (\d+)(?:[–-]\d+)?(?:, ll?\. [\d–\-, ]+\d)?", t)
                        if q: t = r"\Go{la-n%s}{%s}" % (q.group(1), q.group(0)) + t[q.end():]
                        O.append(r"\ComPar{%s%s}{%s}{%s}{%s}" % (un, m.group(1), m.group(1), t, lead))
                    else: O.append(r"\LCenter{%s}" % t)
                elif k == "p" and b["cont"] and O and O[-1].startswith("\uF8F2"): O[-1] += " " + t
                elif k == "p": O.append("\uF8F2" + t)
                elif k == "e" and b["cont"] and O and O[-1].startswith(r"\LEnt "): O[-1] += " " + t
                elif k == "e": O.append(r"\LEnt " + t)
                elif k == "m":
                    for l in b["text"]: m = re.match(N.LABEL, l.strip()); O.append(lead + disp(inl(m.group(1), NT, tn) if m else "", m.group(2) if m else l.strip(), NT, tn)); lead = ""
                    O[-1] += "".join(r"\footnotetext{%s}" % x for x in tn)
                elif k == "t": O.append(lead + table(b, NT, tn) + "".join(r"\footnotetext{%s}" % x for x in tn))
                elif k == "fig": O.append(lead + figure(b))
                elif k == "grid": O.append((r"\LMark{%s}" % lead if lead else "") + grid(b, tn))
                elif k == "ar": O.append((r"\LMark{%s}" % lead if lead else "") + arabic(b, idx) + "".join(r"\noindent\footnote{%s}" % x for x in tn))
        i = 0
        while i < len(O):   # a page mark that stood on a title goes to the next piece
            if O[i].startswith("KEEP"): O[i + 1 if i + 1 < len(O) else i - 1] = (O[i][4:] + O[i + 1].replace("\uF8F2", "")) if i + 1 < len(O) else O[i - 1]; del O[i]
            else: i += 1
        if part == "N":   # pages of the translation without notes lead to the next note
            have = [int(x) for x in ANCH["N"]]
            for q in range(1, 151):
                if q not in have: nx = min([x for x in have if x > q] or [max(have)]); i = next(i for i, x in enumerate(O) if A0 + str(nx) + A1 in x); O[i] = O[i].replace(A0 + str(nx) + A1, r"\NalHid{%d}" % q + A0 + str(nx) + A1, 1)
        t = "\n\n".join(O).replace("\uF8F2", ""); t = re.sub(A0 + "([^" + A1 + "]*)" + A1, r"\\Nal{\1}", t); (c.UP / (f + ".tex")).write_bytes(onerun.run(f, L.finish(t)).encode()); done.append(f)
    print("English of Nallino", {k: len(v) for k, v in ANCH.items()}, dict(REP)); return done
def order():
    o = [r"\clearpage\pagestyle{nal}\renewcommand{\thefootnote}{\TNote{footnote}}"]
    for f, part, title in PARTS:
        if part == "N": import artnotes; q = artnotes.TITLE.replace("'", "’"); o.append(r"\clearpage\pagestyle{zij}\PartOne\NalPart{art}{%s}{%s}\input{art-en}\clearpage\pagestyle{nal}" % (q, c.pdfstr(q)))
        if part == "T": import tnopart; o.append(r"\clearpage\PartTwo\NalPart{tno}{%s}{%s}\input{tno-en}" % (tnopart.TITLE.replace("'", "’"), c.pdfstr(tnopart.TITLE.replace("'", "’"))))
        h = (r"\PartTwo" if part in ("P2", "T", "G", "I") else r"\PartOne") + r"\NalPart{%s}{%s}{%s}" % (f[:3], title.replace("'", "’"), c.pdfstr(title.replace("'", "’")))
        if part == "I": o.append(r"\clearpage" + h + r"\begin{multicols}{2}\InCols \input{%s}\end{multicols}" % f)
        elif part == "G": o.append(r"\clearpage" + h + r"{\linespread{1.17}\selectfont\input{%s}\par}" % f)
        else: o.append(r"\clearpage" + h + r"\input{%s}" % f)
    return "\n".join(o) + "\n" + r"\clearpage\PartOne\pagestyle{zij}\renewcommand{\thefootnote}{\arabic{footnote}}"
