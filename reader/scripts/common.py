"""common.py : what all parts of the reader share: paths, the special characters, the runs of other scripts, small TeX helpers."""
import re, json, collections
from pathlib import Path
HERE = Path(__file__).resolve().parent; B = HERE.parents[1]; ROUTE = HERE   # B = the repository
UP = HERE / "out"; UP.mkdir(exist_ok=True)
def font(name):
    """a font file of the TeX distribution"""
    import subprocess
    p = subprocess.run(["kpsewhich", name], capture_output=True, text=True).stdout.strip()
    if not p: raise SystemExit("font not found by kpsewhich: " + name)
    return p
def ofl():
    import ofl_header
    return ofl_header
AR = "\u0600-\u06FF\u0750-\u077F\uFB50-\uFDFF\uFE70-\uFEFF"; GR = "\u0370-\u03FF\u1F00-\u1FFF"; HE = "\u0590-\u05FF"; SY = "\u0700-\u074F"; CO = "\u2C80-\u2CFF"; ET = "\u1200-\u137F"
# ---- characters that pdfLaTeX's fonts build from parts (or lack): Unicode -> drawing
MAC = {c: r"\=" + (r"\i" if c == "ī" else b) for c, b in zip("āīūōēĀĪŪŌĒ", "aiuoeAIUOE")}
C = {}
for c, b in zip("āūōēĀĪŪŌĒ", "auoeAIUOE"): C[c] = r"\={%s}" % b
C["ī"] = r"\=\i"
for c, b in zip("ḥḤṣṢṭṬḍḌẓẒṇḳḲṛẸọḅạ", "hHsStTdDzZnkKrEoba"): C[c] = r"\DotB{%s}" % b
for c, b in zip("ǵǴ", "gG"): C[c] = r"\'{%s}" % b
for c, b in zip("ĕĔŏŭ", "eEou"): C[c] = r"\u{%s}" % b
C["ĭ"] = r"\u{\i}"
for c, b in zip("ṅṡġ", "nsg"): C[c] = r"\.{%s}" % b
for c, b in zip("ṯḏḎ", "tdD"): C[c] = r"\b{%s}" % b
C["ḫ"] = r"\BrB{h}"; C["Ḫ"] = r"\BrB{H}"; C["ǹ"] = r"\`{n}"; C["ǧ"] = r"\v{g}"; C["ı"] = r"\i"; C["ŋ"] = r"\ng"
C["ʿ"] = r"\textquoteleft"; C["ʾ"] = r"\textquoteright"; C["‛"] = r"\textquoteleft"; C["ʹ"] = r"\ensuremath{'}"
for c, b in zip("′″‴⁗", ("'", "''", "'''", "''''")): C[c] = r"\ensuremath{%s}" % b
C["°"] = r"\textdegree"; C["−"] = r"\ensuremath{-}"; C["×"] = r"\ensuremath{\times}"; C["±"] = r"\ensuremath{\pm}"; C["∓"] = r"\ensuremath{\mp}"; C["÷"] = r"\ensuremath{\div}"
C["·"] = r"\textperiodcentered"; C["∗"] = r"\ensuremath{\ast}"; C["†"] = r"\textdagger"; C["…"] = r"\ldots"; C["√"] = r"\ensuremath{\surd}"; C["≈"] = r"\ensuremath{\approx}"; C["≥"] = r"\ensuremath{\geq}"; C["≤"] = r"\ensuremath{\leq}"
C["⁄"] = r"\textfractionsolidus"; C["⁂"] = r"\Asterism"
for c, b in (("☾", "leftmoon"), ("☽", "rightmoon"), ("⊙", "astrosun"), ("☉", "astrosun"), ("♈", "aries"), ("♉", "taurus"), ("♊", "gemini"), ("♋", "cancer"), ("♌", "leo"), ("♍", "virgo"), ("♎", "libra"), ("♏", "scorpio"), ("♐", "sagittarius"), ("♑", "capricornus"), ("♒", "aquarius"), ("♓", "pisces"),
             ("♀", "female"), ("♂", "male"), ("♃", "jupiter"), ("♄", "saturn"), ("☿", "mercury"), ("☊", "ascnode"), ("☋", "descnode")): C[c] = r"\Ast{\%s}" % b
for c, b in zip("⁰¹²³⁴⁵⁶⁷⁸⁹ᵖᵐᵈʰˢʳᵛᵉᵗⁱⁿᵃᵒ", "0123456789pmdhsrvetinao"): C[c] = r"\textsuperscript{%s}" % b
C["ª"] = r"\textordfeminine"; C["º"] = r"\textordmasculine"
for c, b in zip("₀₁₂₃₄₅₆₇₈₉", "0123456789"): C[c] = r"\textsubscript{%s}" % b
for c, b in {"½": "12", "¼": "14", "¾": "34", "⅓": "13", "⅔": "23", "⅕": "15", "⅖": "25", "⅗": "35", "⅘": "45", "⅙": "16", "⅚": "56", "⅛": "18", "⅜": "38"}.items(): C[c] = r"\Vulg{%s}{%s}" % tuple(b)
SPACES = {"\u00A0": "~", "\u2002": r"\enspace{}", "\u2003": r"\quad{}", "\u2009": r"\,", "\u202F": r"\,"}
RARE = "⸿ꝛʒſəɘɔ✜"          # drawn from outlines (face SI)
def chars_tex():
    L = ["% The letters and signs that pdfLaTeX's fonts build from parts. Each carries its Unicode character, so that the text can be searched and copied."]
    for ch, d in C.items():
        o = ord(ch); L.append(r"\newunicodechar{%s}{\Uni{%04X}{%s}}" % (ch, o, d))
    L.append(r"\newunicodechar{ϑ}{\Uni{03D1}{\ThetaTwo}}"); L.append(r"\newunicodechar{ϰ}{\Uni{03F0}{\ensuremath{\varkappa}}}")
    for ch in RARE: L.append(r"\newunicodechar{%s}{\Wd{%s}{%04X}}" % (ch, "SX" if ch == "✜" else "SI", ord(ch)))
    for ch, d in SPACES.items(): L.append(r"\newunicodechar{%s}{%s}" % (ch, d))
    return "\n".join(L) + "\n"
# ---- braces
def close(s, i):
    """index just after the brace that closes the one at s[i] == '{'"""
    d = 0
    while True:
        ch = s[i]
        if ch == "\\": i += 2; continue
        if ch == "{": d += 1
        elif ch == "}":
            d -= 1
            if d == 0: return i + 1
        i += 1
def sub_macro(s, name, fn, n=1):
    r"""every \name{..}{..} (n arguments) replaced by fn(arg1, ..)"""
    out, i, pat = [], 0, re.compile(re.escape("\\" + name) + r"(?![A-Za-z@])\s*(?=\{)")
    while True:
        m = pat.search(s, i)
        if not m: out.append(s[i:]); return "".join(out)
        out.append(s[i:m.start()]); j = m.end(); a = []
        for _ in range(n): k = close(s, j); a.append(s[j + 1:k - 1]); j = k
        out.append(fn(*a)); i = j
def sub_group(s, head, fn):
    r"""every group {\head text} replaced by fn(text)"""
    out, i, pat = [], 0, re.compile(r"\{" + head + r"(?![A-Za-z@])\s*")
    while True:
        m = pat.search(s, i)
        if not m: out.append(s[i:]); return "".join(out)
        k = close(s, m.start()); out.append(s[i:m.start()]); out.append(fn(s[m.end():k - 1])); i = k
hexw = lambda w: "".join("%04X" % ord(c) for c in w)
WORDS = collections.defaultdict(set)      # face -> words set as one drawn form
def words(face, text, rtl):
    """a phrase in Syriac, Hebrew, Coptic or Ethiopic: every word one drawn form"""
    out = []
    for w in re.findall(r"\\[A-Za-z]+(?:\{[^}]*\})?|\s+|[^\s\\]+", text):
        if w.isspace(): out.append(" ")
        elif w.startswith("\\"): out.append(w)
        else:
            m = re.match(r"^([’‘,.;:()\[\]]*)(.*?)([’‘,.;:()\[\]]*)$", w)
            if m.group(2): WORDS[face].add(m.group(2)); out.append(m.group(1) + r"\Wd{%s}{%s}" % (face, m.group(2)) + m.group(3))
            else: out.append(w)
    t = "".join(out); return (r"\RtoL{%s}" if rtl else "{%s}") % t
SWAP = str.maketrans("()[]«»‹›<>", ")(][»«›‹><")
def mirror(a):
    """brackets inside a run from right to left are written as they look on the page (the pieces in Latin letters keep theirs)"""
    out, i = [], 0
    for m in re.finditer(r"\\(?:LR|textlatin)\{", a):
        if m.start() < i: continue
        k = close(a, m.end() - 1); out.append(a[i:m.start()].translate(SWAP)); out.append(a[m.start():k]); i = k
    return "".join(out) + a[i:].translate(SWAP)
def scripts(s):
    r"""the script commands of the XeLaTeX editions turned into those of the reader"""
    s = s.replace(r"\hspace{0pt}", "").replace(r"\AbjadZero{}", r"\AbjadZero{}")
    def rl(a):
        a = a.strip()
        if a.startswith(r"\syriacfont"): return words("SY", a[len(r"\syriacfont"):].strip(), True)
        if a.startswith(r"\hebrewfont"): return words("HE", a[len(r"\hebrewfont"):].strip(), True)
        if a.startswith(r"\ArNote"): a = a[len(r"\ArNote"):].strip()
        return r"\AR{%s}" % mirror(a)
    s = sub_macro(s, "RL", rl)
    for nm in ("textarabic", "ArabicRun"): s = sub_macro(s, nm, rl)
    s = sub_macro(s, "textsyriac", lambda a: words("SY", a, True)); s = sub_macro(s, "texthebrew", lambda a: words("HE", a, True)); s = sub_macro(s, "textethiopic", lambda a: words("ET", a, False)); s = sub_macro(s, "textcoptic", lambda a: words("CO", a, False))
    s = sub_macro(s, "textgreek", lambda a: r"\Gr{%s}" % a); s = sub_macro(s, "textlatin", lambda a: r"\LR{%s}" % a)
    s = sub_group(s, r"\\greekfont", lambda a: r"\Gr{%s}" % a)
    s = sub_group(s, r"\\CopticFont(?:\\bfseries)?", lambda a: words("CO", a, False)); s = sub_group(s, r"\\EthiopicFont", lambda a: words("ET", a, False))
    s = sub_group(s, r"\\syriacfont", lambda a: words("SY", a, True)); s = sub_group(s, r"\\hebrewfont", lambda a: words("HE", a, True))
    s = sub_group(s, r"\\arabicfont", lambda a: r"\AR{%s}" % a)
    s = sub_group(s, r"\\CapFont", lambda a: a); s = sub_group(s, r"\\MoonFont(?:\\upshape)?", lambda a: "{" + a + "}")
    return s
def pdfstr(s):
    """a bookmark: characters outside ASCII in hyperref's internal notation, so that no macro is expanded in it"""
    out = []
    for ch in s:
        o = ord(ch)
        if 32 <= o < 127 and ch not in "\\{}%#$&_~^": out.append(ch)
        elif o < 256 * 8: out.append("\\8%o\\%03o" % (o >> 8, o & 255))
        else: out.append("\\9%03o\\%03o" % (o >> 8, o & 255))
    return "".join(out)
