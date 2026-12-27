"""arabic.py : the Arabic text of Nallino's Part III (S10-S12), its printed lines joined to paragraphs."""
import re, json, csv, collections, onerun, common as c
PAGES = sorted((f for s in ("S10", "S11", "S12") for f in (c.B / s / "textus/pages").glob("*.txt")), key=lambda f: -int(f.stem[-4:]))
DIGIT = str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789")
RUN = re.compile("([%s]+(?:[ ][%s]+)*)" % (c.AR, c.AR)); LAT = re.compile(r"[A-Za-z][A-Za-z.]*(?: [A-Za-z][A-Za-z.]*)*")
# paragraphs that end without a full stop, before a figure
CLOSE = {("95", "ذكَرْنا أنَّنا نرسُمها"), ("207", "الباقِيَيْن{n:2} ان شاء اللّٰه"), ("214", "وهذه صُورة اللّبْنَة"), ("216", "وهذه صورة العِضادة الطويلة")}
REPORT = collections.defaultdict(list); FIRST = []
ABJAD = dict(zip("ABCDEFGH", "ابجدهوزح"))      # the eight short chapters after the last, which have no number
def inline(s, page, notes, used):
    """a line of the Arabic text: marks -> commands"""
    s = s.replace("{0}", "\uE000")
    s = re.sub(r"\{ov:([^}]*)\}", lambda m: "\uE001" + m.group(1) + "\uE002", s)
    s = re.sub(r"\{m[LR]:(5|10|15|20|25)\}", lambda m: "\uE003" + m.group(1) + "\uE002", s)
    fo = re.findall(r"\{m[LR](?:@[\d.]+)*:([^}]*)\}", s); s = re.sub(r"\{m[LR](?:@[\d.]+)*:([^}]*)\}", "", s)
    ns = []
    def note(m): ns.append(m.group(1)); return "\uE004%d\uE002" % (len(ns) - 1)
    s = re.sub(r"\{n:([^}]*)\}", note, s); left = re.findall(r"\{[a-zA-Z0-9]*:", s)
    if left: REPORT["marks left"].append((page, left))
    s = s.translate(c.SWAP); s = LAT.sub(lambda m: r"\LR{%s}" % m.group(0), s)
    if fo:
        lab = [x.replace(",", "") for x in fo]
        if s.count("*") == len(lab): it = iter(lab); s = re.sub(r"\*", lambda m: r"\Fo{%s}" % next(it), s)
        else: REPORT["folio without asterisk"].append((page, lab, s.count("*"))); s = s.replace("*", r"\Fo{%s}" % " ".join(lab), 1) if "*" in s else s + "".join(r"\FoOnly{%s}" % x for x in lab)
    s = s.replace("\uE000", r"\AbjadZero{}").replace("\uE001", r"\Over{").replace("\uE003", r"\Ln{")
    s = re.sub("\uE004(\\d+)\uE002", lambda m: notes(ns[int(m.group(1))]), s)
    return s.replace("\uE002", "}")
def latin(s):
    """a note of Nallino's: Latin with Arabic words"""
    keep = []; s = re.sub(r"(?<=[A-Za-zāīū])- (?=[a-zāīū])", "", s)      # a word divided at the end of a printed line
    def st(x): keep.append(x); return "\uE010%d\uE011" % (len(keep) - 1)
    s = s.replace("{0}", st(r"\AbjadZero{}")); s = s.replace("&", r"\&").replace("%", r"\%")
    s = re.sub(r"\{ov:([^}]*)\}", lambda m: st(r"\AR{\Over{%s}}" % m.group(1)), s)
    s = re.sub(r"\{ar:([^}]*)\}", lambda m: st(r"\AR{%s}" % c.mirror(re.sub(r"[A-Za-z][A-Za-z.]*", lambda k: r"\LR{%s}" % k.group(0), m.group(1)))), s)
    s = re.sub(r"\{sc:([^}]*)\}", r"\\textsc{\1}", s); s = re.sub(r"\{sp:([^}]*)\}", r"\\Name{\1}", s); s = re.sub(r"\{b:([^}]*)\}", r"\\textbf{\1}", s); s = re.sub(r"\{n:([^}]*)\}", r"\\textsuperscript{\1}", s)
    s = re.sub(r"\*([^*]+)\*", r"\\emph{\1}", s)
    s = RUN.sub(lambda m: r"\AR{%s}" % m.group(1), s)
    s = re.sub(r"\\AR\{([^{}]*)\}(\u200d?)((?:\. ?){3})\\AR\{([^{}]*)\}", r"\\AR{\1\2\3\4}", s)      # what is left of a worn place is one piece from right to left
    return onerun.notes(re.sub("\uE010(\\d+)\uE011", lambda m: keep[int(m.group(1))], s))
def parse(f):
    pdf = int(f.stem[-4:]); L = [l.rstrip("\n") for l in f.read_text(encoding="utf-8").split("\n") if l.strip() and not l.startswith(("%", "@obs"))]
    pr = L[0].split()[2].translate(DIGIT); L = L[1:]; k = L.index("@notes") if "@notes" in L else len(L); body, nt = L[:k], [x for x in L[k + 1:] if not x.startswith("@")]
    geo = json.loads((f.parents[1] / "geometry" / ("PDF%04d.json" % pdf)).read_text(encoding="utf-8")); g = iter(geo.get("lines", [])); it = []; i = 0
    while i < len(body):
        l = body[i]; cmd, _, a = l.partition(" ")
        if cmd in ("@h1", "@h2"): it.append((cmd[1:], a, next(g)))
        elif cmd in ("@c", "@ll"): it.append((cmd[1:], a.partition(" ")[2], next(g)))
        elif cmd == "@lc": it.append(("lc", a, next(g)))
        elif cmd == "@fig":
            j = body.index("@endfig", i); it.append(("fig", a, [x[4:] for x in body[i + 1:j] if x.startswith("@ft ")])); i = j
        elif cmd == "@table":
            j = body.index("@endtable", i); it.append(("table", a, [[y.strip() for y in x[4:].split("|")] for x in body[i + 1:j]])); i = j
        elif cmd in ("@rule", "@orn", "@sig", "@kind", "@lab"): it.append((cmd[1:], a, None))
        elif cmd.startswith("@"): raise SystemExit((f.name, l))
        else: it.append(("text", l, next(g)))
        i += 1
    return pdf, pr, it, " ".join(nt), geo
def heads():
    """anchor of the first line of each unit -> (unit, number of lines)"""
    H = {}
    for n in range(1, 58):
        t = (c.B / "EN/text" / ("C%02d.txt" % n)).read_text(encoding="utf-8")
        for m in re.finditer(r"^@([hs]) (AB01-PDF\d+-L\d+)\.\.(AB01-PDF\d+-L\d+)(?: \| ([A-H]))?", t, re.M): H[m.group(2)] = ("%02d" % n if m.group(1) == "h" else "57" + m.group(4), m.group(3))
    return H
def figures():
    """the drawings of the English book, in order, with the Arabic letters put in"""
    t = (c.UP / "zij-en.tex").read_text(encoding="utf-8"); return re.findall(r"\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}", t, re.S)
def build():
    H = heads(); figs = iter(figures()); rows = collections.defaultdict(list)
    for s in ("S10", "S11", "S12"):
        for r in csv.DictReader(open(c.B / s / "textus/anchors.tsv", encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE): rows[int(r["pdf"])].append(r)
    out, par, ends = [], [], []; state = {"unit": None, "until": None}; num = 0
    def flush():
        if par: s = " ".join(par); out.append(s + (r"\ArItemEnd" if r"\ArItem{" in s else "")); par.clear()
    for f in PAGES:
        pdf, pr, it, nt, geo = parse(f)
        if pdf in (1153, 870, 871, 872, 868, 1152): continue
        FIRST.append(pr)
        if pdf == 1147: nt = re.sub(r"^1 Pro", "1) Pro", nt).replace("— 2 Cod.", "— 2) Cod.")
        N = [(m.group(1), m.end()) for m in re.finditer(r"(?:^|(?<=\s))(\d+)\)\s", nt)]; T = {}
        for a, (n, e) in enumerate(N): T[n] = re.sub(r"\s*—\s*$", "", nt[e:(N[a + 1][1] - len(N[a + 1][0]) - 2 if a + 1 < len(N) else len(nt))].strip())
        refs = [x for k in it if isinstance(k[1], str) for x in re.findall(r"\{n:([^}]*)\}", k[1])]; seq = iter([n for n, _ in N]) if len(refs) == len(N) else None; done = set()
        def note(n):
            n = next(seq) if seq else n
            if n in done: return r"\PrMark{%s}" % n
            done.add(n)
            if n not in T: REPORT["note without text"].append((pr, n)); return r"\PrMark{%s}" % n
            return r"\PrNote{%s}{%s}{%s}" % (n, pr, latin(T[n]))
        A = [r for r in rows[pdf] if r["kind"] not in ("note", "notes", "cell", "figure", "label", "fig")]; ai = 0; fresh = r"\Ar{%s}" % pr
        left, right = geo["block"] if geo.get("block") else (79, 506)
        for q, (k, a, g) in enumerate(it):
            anchor = None
            if k in ("h1", "h2", "text", "c", "ll", "lc"): anchor = A[ai]["anchor"]; ai += 1
            if anchor in H:
                flush(); state["unit"], state["until"] = H[anchor]; state["head"] = []; state["label"] = ""
            if state["until"]:
                t = inline(a, pr, note, done)
                if k == "h1": state["label"] = t
                else: state["head"].append(t)
                if anchor == state["until"]:
                    u = state["unit"]; ti = " ".join(state["head"])
                    out.append(r"\ArHead{%s}{%s}{%s}{%s}{%s}" % (state["label"] or ABJAD[u[-1]], u, ti + fresh, c.pdfstr(bookmark(u, H, rows)), r"\ArChap{%d}" % int(u) if u.isdigit() else r"\AR{باب %s}" % ABJAD[u[-1]])); fresh = ""; state["until"] = None
                continue
            if k == "text":
                m = re.match(r"\{num:([^}]*)\}(.*)", a, re.S)
                if m:
                    flush(); num += 1; par.append(r"\ArItem{%02d}{%s}" % (num, m.group(1))); a = m.group(2)
                t = inline(a, pr, note, done)
                if fresh: t = fresh + t; fresh = ""
                par.append(t); nx = next((z for z in it[q + 1:] if z[0] == "text"), None)
                short = g["x0"] > left + 14; beside = nx is not None and nx[2]["x0"] > left + 14 and abs(nx[2]["x0"] - g["x0"]) < 12
                dot = re.search(r"[.؟!﴾:»]\s*(?:\{m[LR]:[^}]*\}|\{n:\d+\})*\s*$", a)
                if (pr, a[-24:]) in CLOSE or any(pr == x and y in a for x, y in CLOSE): flush()
                elif short and dot and not (beside and not re.search(r"\.\s*(?:\{[^}]*\})*\s*$", a)): flush(); ends.append((pr, a[-40:]))
                elif short and not beside: REPORT["short line without a full stop"].append((pr, round(g["x0"] - left), a[-60:]))
            elif k == "c": flush(); out.append(r"\ArCenter{%s}" % (fresh + inline(a, pr, note, done))); fresh = ""
            elif k == "fig":
                t = next(figs); labs = iter(a and it[q][2]); cnt = len(re.findall(r"\\node\[", t))
                if cnt != len(it[q][2]): REPORT["figure labels"].append((pr, cnt, len(it[q][2])))
                def lab(m):
                    x = next(labs, "?"); return m.group(1) + (r"\ArLab{%s}" % inline(x, pr, note, done)) + m.group(3)
                fig, nf = re.subn(r"(\\node\[[^\]]*\] at \([^)]*\) \{\\[A-Za-z]+ ?)((?:[^{}]|\{[^{}]*\})*)(\};)", lab, t); assert nf == cnt == len(it[q][2]), ("figure labels", pr, nf, cnt, len(it[q][2])); fig = fig.replace(r"\LARGE", r"\normalsize"); flushfig = r"\ArFig{%s}" % fig
                if par: state.setdefault("figs", []).append(flushfig)
                else: out.append(flushfig)
            elif k == "table": flush(); out.append(table(a, it[q][2]))
            elif k in ("rule", "orn", "sig", "kind", "lab"): pass
            else: REPORT["other"].append((pr, k, a[:50]))
            if not par and state.get("figs"): out += state.pop("figs")
        miss = [n for n in T if n not in done]
        if miss: REPORT["notes not attached"].append((pr, miss))
        if fresh: par.append(fresh)
    flush(); t = "\n\n".join(out)
    t = re.sub(r"(\\Fo\{[^}]*\})", r"\1", t)
    (c.UP / "zij-ar.tex").write_bytes((t + "\n").encode("utf-8")); return ends, num
def bookmark(u, H, rows):
    a, (uu, b) = next((k, v) for k, v in H.items() if v[0] == u); R = [r for d in sorted({int(a[8:12]), int(b[8:12])}, reverse=True) for r in rows[d] if r["kind"] in ("h1", "h2", "text", "display")]; i = next(k for k, r in enumerate(R) if r["anchor"] == a); j = next(k for k, r in enumerate(R) if r["anchor"] == b)
    return ". ".join(filter(None, [" ".join(r["text"] for r in R[i:j + 1] if r["kind"] == "h1") or ABJAD[u[-1]], " ".join(r["text"] for r in R[i:j + 1] if r["kind"] != "h1")]))
def table(name, R):
    w = max(len(r) for r in R); rows = []
    for r in R: rows.append(" & ".join(r"\AR{%s}" % x.lstrip("=") for x in reversed(r)) + r" \\\hline")
    return "\\ArFig{\\adjustbox{max width=\\linewidth}{\\normalsize\\renewcommand{\\arraystretch}{1.5}\\setlength{\\tabcolsep}{3.2pt}\\begin{tabular}{|%s}\\hline\n%s\n\\end{tabular}}}" % ("c|" * w, "\n".join(rows))
if __name__ == "__main__":
    ends, num = build(); print(len(FIRST), "pages", FIRST[0], FIRST[-1], "| list items", num, "| paragraphs end at", len(ends))
    for k, v in REPORT.items(): print(k, len(v), v[:12])
