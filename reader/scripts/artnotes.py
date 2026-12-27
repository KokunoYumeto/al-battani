"""artnotes.py : Nallino's Latin notes to the Arabic text and tables (Part III) in English, with the title pages and the list of corrections of that part -> upload/art-en.tex
The Latin is read from the Arabic pages of the reader (zij-ar.tex, zijtab-ar.tex). The fixed formulas are put into English by rule; the other notes stand in EN/nallino/arabic_notes.tsv,
translated by Claude Opus 5.6 at effort max, 27 Dec 2026. The Arabic readings, the page numbers and the links are put in by program, and nothing of them may be left over.
{1} an Arabic reading, {0} the zero sign, {p1} a page of the Arabic text, {n1} a page of another book, {P25} page 25, {L1} the letters of a figure in Latin script"""
import re, csv, common as c
AR = r"\\AR\{((?:[^{}]|\{[^{}]*\})*)\}"; Z = r"\\AbjadZero\{\}"; DIGIT = str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789"); REPORT = {}
LET = dict(zip("ابجدهوزحطيكلمنسعفصقرشتثخذضظغ", "A B G D H W Z Ḥ Ṭ Y K L M N S ʿ F Ṣ Q R Sh T Th Kh Dh Ḍ Ẓ Gh".split()))
FORM = [(r"(?:Cod|God)[.,] ((?:%s )?)%s\.?" % (Z, AR), lambda m: r"Codex: %s\AR{%s}" % (m[1], m[2])), (r"Cod\. sine articulo\.?", lambda m: "Codex: without the article"), (r"Cod\. (?:sine punctis|s\. p)\.?", lambda m: "Codex: without the dots"),
        (r"Deest in cod(?:ice)?\.", lambda m: "Missing in the codex"), (r"(?:Cod\. )?(?:addit|add\.) %s\.?" % AR, lambda m: r"The codex adds \AR{%s}" % m[1]), (r"Sic\.?", lambda m: "Sic"),
        (r"Inc(?:\.|ipit) f(?:ol)?\. (\d+),([rv])\.", lambda m: "F. %s%s begins" % (m[1], m[2])), (r"Sic; \\Name\{al-Bīr(?:ūnī|\.)\} %s" % AR, lambda m: r"Sic; al-Bīrūnī: \AR{%s}" % m[1])]
def source():
    """every note: (page, number, Latin), in the order of the book"""
    o = []; s = (c.UP / "zij-ar.tex").read_text(encoding="utf-8"); t = (c.UP / "zijtab-ar.tex").read_text(encoding="utf-8")
    c.sub_macro(s, "PrNote", lambda n, p, x: o.append(("text", p, n, x)) or "", 3)
    for p in re.split(r"(?=\\begin\{TablePage\}\{\d+\})", t)[1:]:
        pg = re.match(r"\\begin\{TablePage\}\{(\d+)\}", p)[1]; i = p.find(r"\rule{40mm}{.4pt}")
        if i < 0: continue
        j = p.index(r"{\small ", i); f = p[j + 8:c.close(p, j) - 1]
        for q in re.split(r" --- (?=\\ArFtA?\{)", f): m = re.match(r"\\ArFt\{(\d+)\}\{(\d+)\}(.*)$|\\ArFtA\{(\d+)\}(.*)$", q.strip(), re.S); assert m, q[:80]; o.append(("table", pg, m[2] or m[4], (m[3] or m[5]).strip())); assert m[1] in (None, pg)
    return o
def items(x): return [m[1] for m in re.finditer(AR, x)]
def english():
    hand = {tuple(l[:2]): l[2] for l in csv.reader(open(c.B / "EN/nallino/arabic_notes.tsv", encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE) if l[0].isdigit()}; out = []; used = set(); num = lambda x: x.translate(DIGIT)
    for part, p, n, x in source():
        x = re.sub(r"\s+", " ", x).strip(); I = items(x); k = (p, n)
        if k in hand:
            used.add(k); have = []; e = hand[k]
            def put(m):
                a, b = m[1], m[2]
                if a + b == "0": assert r"\AbjadZero{}" in x, k; have.append(0); return r"\AbjadZero{}"
                if a == "P": have.append(b); return r"\Go{ar-a%s}{%s}" % (b, b)
                v = I[int(b) - 1]
                if a != "L": have.append(int(b))
                if a in ("p", "n"): assert num(v).isdigit(), (k, v); return r"\Go{ar-a%s}{%s}" % (num(v), num(v)) if a == "p" else num(v)
                if a == "L": return "".join(LET[y] for y in v if y in LET)
                return r"\AR{%s}" % v
            e = re.sub(r"\{([pnPL]?)(\d+)\}", put, e)
            if set(range(1, len(I) + 1)) - set(have): REPORT.setdefault("reading not used", []).append((k, I, have))
        else:
            e = next((f(m) for r, f in FORM if (m := re.fullmatch(r, x))), None)
            if e is None: REPORT.setdefault("no translation", []).append((k, x)); e = "???"
        if not re.search(r"[.?!][”\]]*$", e): e += "."
        la = re.findall(r"\d+", re.sub(AR, "", x)); en = re.findall(r"\d+", re.sub(AR, "", e))
        if [d for d in la if d not in en]: REPORT.setdefault("number not in the English", []).append((k, x, e))
        out.append((part, p, n, x, e))
    left = [k for k in hand if k not in used]; assert not left, left
    return out
def corrections():
    """the page Corrigenda of Part III: as printed, and in English"""
    L = [re.sub(r"^@l[lc](?: [\d.]+)? ", "", l) for l in (c.B / "S10/textus/pages/AB01-PDF0872.txt").read_text(encoding="utf-8").split("\n") if l.startswith("@l")]; assert L[0] == "CORRIGENDA."; import arabic
    t = " ".join(L[1:]); la = arabic.latin(t).replace("—", "---"); E = []; N = re.compile("[%s]+(?: [%s]+)*" % (c.AR, c.AR))
    for q in re.sub(r"^Pag\. (\S+), lin\. (\d+), lege ", r"\1,\2, ", t.rstrip(".")).split(" — "):
        m = re.fullmatch(r"([٠-٩]+), ?(adn\.(?: \d+)?|\d+(?: et (?:[٠-٩]+,)?\d+)*(?: a f\.)?),? ?(.*)", q.strip()); assert m, q; pg = m[1].translate(DIGIT); w = m[2]; go = lambda a: r"\Go{ar-a%s}{%s}" % (a.translate(DIGIT), a.translate(DIGIT))
        if w.startswith("adn."): head = "p.~%s, note%s: " % (go(m[1]), w[4:].replace(" ", "~") or "s")
        elif "a f." in w: head = "p.~%s, l.~%s from the foot: " % (go(m[1]), w.split()[0])
        else: head = "p.~%s, l%s.~%s: " % (go(m[1]), "l" if "et" in w and "," not in w else "", re.sub(r" et ([٠-٩]+),(\d+)", lambda z: r" and p.~%s, l.~%s" % (go(z[1]), z[2]), w).replace(" et ", " and "))
        b = m[3]
        if b.startswith("adde:"): b = "add «cf. also " + re.sub(r"([٠-٩]+),(\d+)", lambda z: r"p.~%s, l.~%s" % (go(z[1]), z[2]), b[b.index("«") + 1:b.index("»")].strip().replace("cfr. quoque ", "").replace("cfr. ", "").replace(" et ", " and ")).rstrip(".") + "»"
        else: b = "read " + N.sub(lambda z: r"\AR{%s}" % z[0], b).replace(" et ", " and ")
        E.append(head + b)
    assert len(re.findall("[%s]{2,}" % c.AR, re.sub("[٠-٩]", "", t))) == len(re.findall("[%s]{2,}" % c.AR, " ".join(E))); return la, "; ".join(E) + "."
TITLE = "Nallino's notes to the Arabic text"
def build():
    T = english(); o = []; last = None; n = len(T); la, en = corrections()
    o.append(r"""\noindent Under the Arabic text and the Arabic tables of his third part Nallino set %d notes in Latin. Most of them give the reading of the codex, the manuscript of the Escorial, where he changed it. Here they are in English. The number in the margin is the page of the Arabic; the bold number of a note leads to its place there, and the number under the Arabic page leads back. “Plato” is the Latin translation of Plato of Tivoli. What stands in square brackets is ours: the meaning of an Arabic reading where the note turns on it, or a word on the print.\par
\Subhead{The title pages}
\noindent \emph{In Arabic:} The Sabian Zīj. Composed by Abū ʿAbd Allāh Muḥammad ibn Sinān ibn Jābir al-Ḥarrānī, known as al-Battānī. Copied from the manuscript that is kept in the library of the town of the Escorial, in the land of al-Andalus. Dr. Carlo Nallino, teacher at the School of Oriental Languages in Naples, saw to its printing and its correction, translated it into Latin and added its notes. Printed in the great city of Rome, in the year 1899 of the Christian era.\par
\noindent \emph{In Latin:} Publications of the Royal Observatory of Brera in Milan, no. XL, part III. The Astronomical Work of al-Battānī, or Albatenius, edited in Arabic on the authority of the Escorial codex, translated into Latin and furnished with notes by Carlo Alfonso Nallino. Part Three, containing the Arabic text. Milan: on sale at Ulrico Hoepli's, bookseller to the King, in the Galleria De Cristoforis, nos. 58–63. 1899. Rome 1899. Printed by C. De Luigi.\par""".replace("%d", str(n)))
    for part in ("text", "table"):
        o.append(r"\Subhead{%s}" % {"text": "Under the text", "table": "Under the tables"}[part] + "\n{\\small\\parskip=2.5pt plus 1pt")
        for q, p, k, x, e in T:
            if q != part: continue
            if p != last: o.append(r"\ArtPage{%s}" % p); last = p
            o[-1] += r"\ArtNote{%s}{%s}{%s}" % (p, k, e) + "%\n"
        o.append(r"\par}")
    o.append(r"""\Subhead{Corrections}
\noindent The list on the last page of the print; the text above stands as printed, without them. Nallino's later corrections to this part are in the preface to his Part~II, p.~\Go{en-nII.XXX}{XXX}.\par\smallskip
{\small\noindent %s\par}""" % en)
    (c.UP / "art-en.tex").write_bytes(("\n".join(o) + "\n").replace("%\n\\Art", "%\n\\Art").encode()); (c.UP / "corr-ar.tex").write_bytes((r"""\clearpage\marks\UnMarks{\unexpanded{\AR{تصحيحات}}}\Drop{ar-corr}{2}{%s}
\begin{center}CORRIGENDA.\end{center}
\noindent %s\par
\vspace{14mm}\Rule\vspace{6mm}
{\small\noindent PUBBLICAZIONI DEL REALE OSSERVATORIO DI BRERA IN MILANO. N. XL. Parte III. AL-BATTĀNĪ {\footnotesize SIVE} ALBATENII OPUS ASTRONOMICUM. AD FIDEM CODICIS ESCURIALENSIS ARABICE EDITUM LATINE VERSUM, ADNOTATIONIBUS INSTRUCTUM A CAROLO ALPHONSO NALLINO. PARS TERTIA TEXTUM ARABICUM CONTINENS. MEDIOLANI INSUBRUM PROSTAT APUD ULRICHUM HOEPLIUM REGIUM BIBLIOPOLAM IN XYSTO CHRISTOPHORIANO, NN. 58-63. 1899. ROMAE MDCCCXCIX. — Excudebat C. DE LUIGI.\par}
""" % (c.pdfstr("تصحيحات"), la)).encode())
    plain = lambda s: re.sub(r"\s+", " ", re.sub(r"\\(?:AR|Name|textit|emph|Gr|LR|Over)\{", "{", re.sub(r"\\Go\{[^{}]*\}", "", s)).replace(r"\AbjadZero{}", "0").replace("{", "").replace("}", "").replace("~", " ").replace("---", "—")).strip()
    print("notes to the Arabic text", n, {k: len(v) for k, v in REPORT.items()}); return [(p, k, plain(x), plain(e)) for _, p, k, x, e in T]
if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8"); R = build()
    for k, v in REPORT.items():
        print("==", k)
        for z in v: print("  ", z)
    print(corrections()[1])
