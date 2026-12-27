"""tnopart.py : Nallino's notes under the tables of places and stars (Part II, pp. 33-54 and 144-186) in English, a part of its own after his preface to Part II.
Text: EN/nallino/notes_under_tables.tsv (item, page, kind, Latin, English; the notes of the translation stand in it as \\footnote).
Every note and its row in the English tables lead to each other; the star rows get Nallino's numbers.   Claude Opus 5.6 at effort max, 23 Dec 2026"""
import re, csv, collections; import common as c, latin as L
D = c.B / "EN/nallino/notes_under_tables.tsv"; S13 = c.B / "S13"; GRE = "\u0370-\u03FF\u1F00-\u1FFF"
TITLE = "Nallino's notes under the tables"
CON = {"Boötes": "Bootes", "Ursa Major": "UrsaMajor", "Cassiopeia": "Cassiopea", "Canis Major": "CanisMaior", "Piscis Austrinus": "PiscisAustralis"}
def gr(m):
    s = m.group(0).replace("θ", "ϑ"); x = ""
    while s.endswith(")") and s.count(")") > s.count("("): s = s[:-1]; x = ")" + x
    return r"\Gr{%s}" % s + x
def tex(r):
    t = r["final"]; A = []
    def keep(m): A.append(m.group(0)); return "\uE0F2" + str(len(A) - 1) + "\uE0F3"
    out = []; i = 0   # the notes of the translation are set aside, and so is the Arabic
    for m in re.finditer(r"\\footnote\{", t):
        k = c.close(t, m.end() - 1); NOTE.append(re.sub("[%s]+" % GRE, gr, t[m.end():k - 1])); out.append(t[i:m.start()] + "\uE0F0" + str(len(NOTE) - 1) + "\uE0F1"); i = k
    t = "".join(out) + t[i:]; t = c.sub_macro(t, "AR", lambda a: keep(re.match(r"[\s\S]*", r"\AR{%s}" % a)))
    t = re.sub(r"\.\.\.\.\.+", ".....", t); t = re.sub(r"[&%#_]", lambda m: "\\" + m.group(0), t)
    t = re.sub("(?<![%s])[%s]+[\u0300-\u036f]*(?:[ ,]*(?:\\(?[%s]+\\)?))*" % (GRE, GRE, GRE), gr, t)
    t = re.sub(r"\\Pg\{(\d+)\} ?", r"\\TnPage{\1}", t); t = re.sub(r"(?<=\d) (?=\$\\tfrac)", r"\\,", t); t = re.sub(r"(?<=\bno\.) (?=\d)|(?<=\bnos\.) (?=\d)|(?<=\bp\.) (?=\d)|(?<=\bpp\.) (?=\d)|(?<=\bf\.) (?=\d)|(?<=\bvol\.) (?=[IVXL\d])|(?<=\d°) (?=\d)", "~", t)
    return re.sub("\uE0F2(\\d+)\uE0F3", lambda m: A[int(m.group(1))], t)
NOTE = []; ROW = collections.defaultdict(set)
def numbers(t):
    """the numbers a note begins with: (what is printed, the rows it belongs to, the rest)"""
    m = re.match(r"(?:Nos?\. )?(\d+(?:(?:, | and |–)\d+)*)(?: (\(1\)))?\. ", t); assert m, t[:60]
    q = [int(x) for x in re.findall(r"\d+", m.group(1))]; rows = list(range(q[0], q[1] + 1)) if "–" in m.group(1) else q
    return m.group(1), rows, (m.group(2) or ""), t[m.end():]
def build():
    N = [{"id": int(r["item"]), "p": r["page"], "k": r["kind"], "final": r["english"]} for r in csv.DictReader(open(D, encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE)]; NOTE.clear(); ROW.clear()
    foot = {}; page = lambda r: str(r["p"])
    for r in N:
        if r["k"] == "foot": foot.setdefault(page(r), []).append(r)
    O = []; last = ""; con = ""; CONS = []; used = set(); kind = ""
    def notes(t, r):
        """the calls (1), (2) of Nallino's own notes; a call after a page mark inside the note belongs to the next page"""
        out = []; pos = 0; pg = page(r)
        for m in re.finditer(r"\\TnPage\{(\d+)\}| ?\((\d)\)(?=[.,;: »)\uE0F4]|$)", t):
            if m.group(1): pg = m.group(1); continue
            k = int(m.group(2)); L1 = foot.get(pg, []); q = L1[k - 1] if k <= len(L1) else None
            if q is None or q["id"] in used: continue
            used.add(q["id"]); out.append(t[pos:m.start()] + r"\PrNote{%d}{%s}{%s}" % (k, pg, tex(q))); pos = m.end()
        return "".join(out) + t[pos:]
    HEAD = {"p": ("tno-places", "On pp. 33–54: the geographical tables"), "s": ("tno-stars", "On pp. 144–177: the star catalogue"), "q": ("tno-1211", "On pp. 178–186: the stars for the year 1211")}
    INTRO = {"p": r"The number of a note opens its row in the \Go{en-tab-geography}{English table}. After a Greek name stand the book, chapter and section of Ptolemy’s \emph{Geography}, with his longitude and latitude. Nallino’s remarks on these tables as a whole are on \Go{en-T09}{pp.~210–220}, and his later corrections on \Go{en-nII.XXVIII}{pp.~XXVIII–XXIX} and \Go{en-nII.215}{pp.~215–217}.",
             "s": r"The number of a note opens the row of the star in the \Go{en-tab-stars}{English catalogue}. B. is Baily, H. Halma, L. Liechtenstein’s Almagest of 1515, Pt. the reading in which these three agree, S. al-Ṣūfī, Pts. the magnitudes in al-Ṣūfī’s copies of the Almagest, Arg. Argelander, cod. the codex of the Escorial. Nallino explains them on \Go{en-nII.273}{p.~273}; his remarks on the catalogue begin on \Go{en-T30}{p.~269}, and his supplement to these notes is on \Go{en-nII.278}{pp.~278–283}.",
             "q": r"The number of a note opens the row of the star in the \Go{en-tab-status1211}{English table}. Nallino’s remarks on this table are on \Go{en-T31}{pp.~289–294}."}
    pend = ""; NAMED = set()
    for r in N:
        k = "p" if r["id"] <= 236 else "s" if r["id"] <= 620 else "q"
        if r["k"] == "foot": continue
        if k != kind:
            kind = k; key, h = HEAD[k]; O.append(r"\setcounter{footnote}{0}\NHead{%s}{%s}{%s}" % (key, h, c.pdfstr(h))); O.append(r"{\small\noindent " + INTRO[k] + r"\par}\medskip")
            if k == "s": O.append("@@CONS@@")
        mark = ""
        if page(r) != last: mark = r"\TnPage{%s}" % page(r); last = page(r)
        t = tex(r)
        if r["k"] == "head":
            name = re.sub(r"\\footnote\{.*$", "", r["final"]); con = CON.get(name, name.replace(" ", "")); CONS.append((con, name)); O.append(r"\TnHead{%s}{%s%s}" % (con, mark, t)); continue
        n, rows, call, rest = numbers(t); q = {"p": "p", "s": con + "-", "q": "q"}[k]; keys = [q + str(x) for x in rows]
        for x in rows: ROW[k if k != "s" else con].add(x)
        lab = re.sub(r"\d+", lambda m: r"\Go{en-row-%s%s}{%s}" % (q, m.group(0), m.group(0)), n)
        if call: rest = "(1)\uE0F4" + rest
        rest = notes(rest, r); rest = rest.replace("\uE0F4", " ")
        O.append(r"\TnNote{%s}{%s%s}{%s}" % ("".join(r"\TnKey{en-tn-%s}" % x for x in keys if x not in NAMED), mark, lab, rest)); NAMED.update(keys)      # two notes on one star: its row leads to the first
        for m in re.finditer(r"\\TnPage\{(\d+)\}", rest): last = m.group(1)
    left = [(r["id"], page(r)) for L1 in foot.values() for r in L1 if r["id"] not in used]
    t = "\n\n".join(O); t = t.replace("@@CONS@@", r"{\small\noindent\raggedright " + r" \textperiodcentered{} ".join(r"\Go{en-tc-%s}{%s}" % (x[0], x[1].replace(" ", "~")) for x in CONS) + r"\par}")
    # three notes hang on the title of a page or of a constellation, not on a word of a note
    T = {id(r): r for L1 in foot.values() for r in L1}; by = {r["id"]: r for r in T.values()}
    if 244 not in used: t = t.replace(r"{On pp. 144–177: the star catalogue}{", r"{On pp. 144–177: the star catalogue\PrNote{1}{144}{%s}}{" % tex(by[244]), 1); used.add(244)
    if 606 not in used: a = r"\TnHead{CoronaAustralis}{"; i = t.index(a) + len(a); j = t.index("}\n", i); t = t[:j] + r"\PrNote{1}{175}{%s}" % tex(by[606]) + t[j:]; used.add(606)
    left = [x for x in left if x[0] not in used]
    t = re.sub("\uE0F0(\\d+)\uE0F1", lambda m: r"\footnote{%s}" % NOTE[int(m.group(1))], t)
    (c.UP / "tno-en.tex").write_bytes(L.finish(t).encode()); rows_en(); print("notes under the tables", len(O), "own notes", len(NOTE), "| Nallino's footnotes without a call", left, "| rows with a note", sum(len(v) for v in ROW.values())); return ["tno-en"]
def rows_en():
    """the English tables: a number that has a note becomes a link; the stars get Nallino's numbers in the margin of the table"""
    f = c.UP / "zijtab-en.tex"; t = f.read_text(encoding="utf-8"); assert r"\TnRow" not in t
    cutp = lambda a, b: (t.index(r"\TabHead{%s}" % a), t.index(r"\TabHead{%s}" % b) if b else len(t)); done = collections.Counter()
    a, b = cutp("tab-status1211", None); q = re.sub(r"(?m)^((?:\\NalAt\{\d+\})?)(\d+)(?= & )", lambda m: m.group(1) + (r"\TnRow{q%s}{%s}" % (m.group(2), m.group(2)) if int(m.group(2)) in ROW["q"] and not done.update(["q"]) else m.group(2)), t[a:b]); t = t[:a] + q + t[b:]
    a, b = cutp("tab-stars", "tab-status1211"); R = list(csv.DictReader(open(S13 / "star_catalogue/star_catalogue_joined.tsv", encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE)); it = iter(R)
    def star(m):
        if "textbf" in m.group(2) or "multicolumn" in m.group(2) or not m.group(2).strip(): return m.group(0)
        s = next(it)["part2_star"].replace("PiscisAustralis 2", "PiscisAustralis 1"); done.update(["stars"])   # the codex gives the first star the numbers of the second (Nallino, p. 176)
        if " " not in s: return m.group(1) + r"\TnNone{}" + m.group(2)
        n, k = s.split(" "); on = int(k) in ROW[n]; done.update(["s"] if on else []); return m.group(1) + (r"\TnStar{%s-%s}{%s}" % (n, k, k) if on else r"\TnPlain{%s}" % k) + m.group(2)
    q = re.sub(r"(?m)^((?:\\NalAt\{\d+\})?)([^&\n\\]*(?:\\(?!NalAt|begin|end|par|hline|multicolumn|textbf)[a-zA-Z]+[^&\n\\]*)*)(?= & [^&\n]* & )", star, t[a:b]); t = t[:a] + q + t[b:]; assert next(it, None) is None, "star rows left"
    a, b = cutp("tab-geography", "tab-climes"); q = re.sub(r"(?m)^((?:\\NalAt\{\d+\})?)(\d+)(?= & )", lambda m: m.group(1) + (r"\TnRow{p%s}{%s}" % (m.group(2), m.group(2)) if int(m.group(2)) in ROW["p"] and not done.update(["p"]) else m.group(2)), t[a:b]); t = t[:a] + q + t[b:]
    f.write_bytes(t.encode()); want = {"p": len(ROW["p"]), "q": len(ROW["q"]), "s": sum(len(v) for k, v in ROW.items() if k not in "pq")}; print("rows linked", dict(done), "wanted", want); have = {(k, int(x)) for k, x in (r["part2_star"].replace("PiscisAustralis 2", "PiscisAustralis 1").split(" ") for r in R if " " in r["part2_star"])}; print("notes to stars without a row in the English", [(k, x) for k, v in ROW.items() if k not in "pq" for x in v if (k, x) not in have])
