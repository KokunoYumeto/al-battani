"""glyphs.py : the outlines of the letter forms as LaTeX source, for every word of a script that the reader uses.
Built on scripts_route/make_arabic_source.py (which shapes the words with HarfBuzz); here the words are given, and other scripts than Arabic are allowed."""
import re, sys, io, zlib
import common as c
SRC = (c.ROUTE / "make_arabic_source.py").read_text(encoding="utf-8").rstrip(); assert SRC.endswith("\nmain()"); SRC = SRC[:-len("main()")]
def patch(a, b):
    global SRC; assert SRC.count(a) == 1, (SRC.count(a), a[:60]); SRC = SRC.replace(a, b)
patch('words = sorted(set(WORD.findall(txt)) | set(SINGLE.findall(txt)) | set(DIG.findall(txt)) | set("()[]"))', 'words = sorted(set(WORD.findall(txt)) | set(SINGLE.findall(txt)) | set(DIG.findall(txt)) | set("()[]")) if GIVEN is None else sorted(GIVEN)')
patch('b.script = "arab"; b.language = lang; b.direction = "ltr" if DIG.fullmatch(w) else "rtl"', 'b.script = SCR; b.language = lang; b.direction = "ltr" if DIG.fullmatch(w) or not RTL else "rtl"')
patch('L += ["".join(decl[i:i+8]) + "%" for i in range(0, len(decl), 8)]', 'L += ["".join(decl[i:i+8]) + "%" for i in range(0, len(decl), 8)] if GIVEN is None else [r"\\WK{%s}{%s}{%s}" % (face, w, "".join("%04X" % ord(ch) for ch in w)) for w in words]')
patch(r'\uFB50-\uFDFF', r'\uFB50-\uFD3D\uFD40-\uFDFF'); patch(r'\u06D4\u00AB\u00BB]', r'\u06D4\uFD3E\uFD3F]')   # the angle quotation marks stay those of the Latin font
def emit(face, font, out, scr, lang, rtl, given=None, files=()):
    g = {"GIVEN": given, "SCR": scr, "RTL": rtl, "__name__": "x"}; exec(SRC, g); sys.argv = ["x", face, str(font), str(out), lang] + [str(f) for f in files]; g["main"]()
def zero_tex():
    """the zero sign of the codex, from the project's own font, as a drawing"""
    from fontTools.ttLib import TTFont; from fontTools.pens.basePen import BasePen
    f = TTFont(c.B / "S04/versio/fonts/NallinoSigns.otf"); gs = f.getGlyphSet(); n = f.getBestCmap()[0xE000]; ops = []
    class P(BasePen):
        def _moveTo(s, p): ops.append("%d %d m" % p)
        def _lineTo(s, p): ops.append("%d %d l" % p)
        def _curveToOne(s, a, b, d): ops.append("%d %d %d %d %d %d c" % (a + b + d))
        def _closePath(s): ops.append("h")
    gs[n].draw(P(gs)); w = f["hmtx"][n][0]; k = 1000 / f["head"].unitsPerEm
    return (r"\makeatletter\newcommand{\AbjadZero}{\leavevmode\hbox to\dimexpr\f@size\p@*%d/1000\relax{\beginL\pdfliteral{q /Span<</ActualText<FEFF0660>>>BDC \strip@pt\dimexpr\f@size\p@*996/1000000\relax\space 0 0 \strip@pt\dimexpr\f@size\p@*996/1000000\relax\space 0 0 cm %s f EMC Q}\hss\endL}}\makeatother" % (round(w * k), " ".join(ops))) + "\n"
