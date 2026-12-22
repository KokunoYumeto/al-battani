"""anchors.py : one anchor for each page of the Arabic print in each language; a second mention of a page is a link without an anchor.
Nallino's pages of tables in the Latin take the anchors of the Arabic pages from the English tables, where the rows carry both."""
import re, common as c
ORDER = {"ar": ["zij-ar", "zijtab-ar"], "la": ["zij-la", "tab-la", "not-la"], "en": ["zij-en", "zijtab-en"], "zh": ["zij-zh", "zijtab-zh"]}
def latin_tables():
    t = (c.UP / "zijtab-en.tex").read_text(encoding="utf-8"); n = None; M = {}
    for m in re.finditer(r"\\(NalAt|Ar|ArAlso)\{(\d+)\}", t):
        if m.group(1) == "NalAt": n = m.group(2)
        else: M.setdefault(m.group(2), n)
    # a mark of an Arabic page that stands just before the first row of a table belongs to the page that follows
    for m in re.finditer(r"\\Ar(?:Also)?\{(\d+)\}((?:(?!\\NalAt|\\Ar\{|\\ArAlso)[\s\S]){0,1500}?)\\NalAt\{(\d+)\}", t):
        if not re.search(r"&", m.group(2)): M[m.group(1)] = m.group(3)
    f = c.UP / "tab-la.tex"; s = re.sub(r"(?:\\ArHid\{\d+\})+", "", f.read_text(encoding="utf-8")); by = {}
    for a, k in M.items(): by.setdefault("92" if a == "243" else "1" if a in ("227", "228") else k, []).append(a)
    lost = [a for a in map(str, range(227, 280)) if a not in M and a != "244"]
    for k, A in by.items():
        A = [a for a in A if a != "244"]
        if not k or not A: continue
        h = r"\begin{NTab}{%s}" % k
        if h not in s: lost += A; continue
        s = s.replace(h, "".join(r"\ArHid{%s}" % a for a in sorted(A, key=int)) + h, 1)
    f.write_bytes(s.encode()); g = c.UP / "not-la.tex"; u = g.read_text(encoding="utf-8")
    if r"\ArHid{244}" not in u: u = u.replace(r"\Nal{299}", r"\ArHid{244}\Nal{299}", 1); g.write_bytes(u.encode())
    return lost
def run(langs):
    for l in langs:
        F = [c.UP / (f + ".tex") for f in ORDER[l] if (c.UP / (f + ".tex")).exists()]
        if l == "la" and (c.UP / "zijtab-en.tex").exists() and (c.UP / "tab-la.tex").exists(): print("Latin tables without an Arabic page:", latin_tables())
        T = [f.read_text(encoding="utf-8").replace(r"\ArRep{", r"\Ar{").replace(r"\ArSay{", r"\ArAlso{") for f in F]; have = {n for t in T for n in re.findall(r"\\Ar\{(\d+)\}", t)}; seen = set(); rep = 0
        def r(m):
            nonlocal rep
            k, n = m.group(1), m.group(2)
            if k == "Ar" and n not in seen: seen.add(n); return m.group(0)
            if k == "ArAlso" and n not in have and n not in seen: seen.add(n); return m.group(0)
            if k == "ArHid": x = n in seen or n in have; seen.add(n); return "" if x else m.group(0)
            rep += 1; return r"\%s{%s}" % ("ArRep" if k == "Ar" else "ArSay", n)
        for f, t in zip(F, T): f.write_bytes(re.sub(r"\\(Ar|ArAlso|ArHid)\{(\d+)\}", r, t).encode())
        print("Arabic pages in", l, len(seen), "missing", [n for n in range(1, 280) if str(n) not in seen][:20], "mentioned again", rep)
