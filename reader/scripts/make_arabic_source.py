"""Write the Arabic or Persian words a text uses as LaTeX source: each word shaped beforehand (joined forms, marks) with HarfBuzz,
plus the outlines of the glyph forms used. usage: make_arabic_source.py FACE FONT.ttf OUT.tex LANG(ar|fa) TEXTFILE [...]"""
import sys, io, re, zlib, pathlib
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools import subset
LET = "\u0610-\u061A\u0620-\u065F\u066E-\u06D3\u06D5-\u06ED\u06FA-\u06FF\u0750-\u077F\u08A0-\u08FF\u200C\u200D\uFB50-\uFDFF\uFE70-\uFEFC"
WORD = re.compile("[%s]+" % LET); SINGLE = re.compile("[\u060C\u061B\u061F\u066A-\u066D\u06D4\u00AB\u00BB]"); DIG = re.compile("[\u0660-\u0669\u06F0-\u06F9]+")
def main():
    face, fontfile, out, lang, *files = sys.argv[1:]
    txt = "\n".join(pathlib.Path(f).read_text(encoding="utf-8-sig") for f in files)
    words = sorted(set(WORD.findall(txt)) | set(SINGLE.findall(txt)) | set(DIG.findall(txt)) | set("()[]"))
    hf = hb.Font(hb.Face(hb.Blob.from_file_path(fontfile))); upem = hf.face.upem; K = 1000 / upem
    shaped, gids, uni = {}, set(), {}
    for w in words:
        b = hb.Buffer(); b.add_str(w); b.guess_segment_properties()
        b.script = "arab"; b.language = lang; b.direction = "ltr" if DIG.fullmatch(w) else "rtl"
        hb.shape(hf, b, {"kern": True, "liga": True}); x = 0; run = []
        info, pos = b.glyph_infos, b.glyph_positions; cl = sorted({i.cluster for i in info}) + [len(w)]
        first = set()
        for i, p in zip(info, pos):
            g = i.codepoint
            if g == 0: print("no glyph in", repr(w)); 
            run.append((g, x + p.x_offset, p.y_offset, p.x_advance)); x += p.x_advance; gids.add(g)
            nxt = cl[cl.index(i.cluster) + 1]
            if i.cluster not in first and g not in uni: uni[g] = w[i.cluster:nxt]
            first.add(i.cluster)
        shaped[w] = (x, run)
    f = TTFont(fontfile); order = f.getGlyphOrder(); names = {order[g] for g in gids}
    nm = lambda k: (f["name"].getDebugName(k) or "").replace("\n", " ")
    ps, ver, copy, lic = nm(6), nm(5), nm(0), nm(13); os2, head = f["OS/2"], f["head"]
    adv = {g: f["hmtx"][order[g]][0] for g in gids}
    opt = subset.Options(); opt.layout_features = []; opt.name_IDs = []; opt.notdef_outline = True; opt.hinting = False; opt.glyph_names = True; opt.drop_tables += ["GSUB", "GPOS", "GDEF"]
    sb = subset.Subsetter(opt); sb.populate(glyphs=names); sb.subset(f); new = {n: i for i, n in enumerate(f.getGlyphOrder())}
    for t in ("OS/2", "name", "post", "cmap"):
        if t in f and t != "cmap": pass
    b = io.BytesIO(); f.save(b); s = TTFont(io.BytesIO(b.getvalue()))
    for t in list(s.keys()):
        if t not in ("GlyphOrder", "head", "hhea", "maxp", "hmtx", "loca", "glyf", "cvt ", "fpgm", "prep"): del s[t]
    b = io.BytesIO(); s.save(b); data = b.getvalue(); m = {g: new[order[g]] for g in gids}
    crc = zlib.crc32((ps + "".join(words)).encode()); tag = "".join(chr(65 + (crc >> (5 * i)) % 26) for i in range(6)); fn = tag + "+" + ps
    q = lambda v: ("%.0f" % (v * K))
    items = sorted((m[g], u) for g, u in uni.items()); bl = []
    for i in range(0, len(items), 100):
        p = items[i:i+100]; bl.append("%d beginbfchar\n" % len(p) + "\n".join("<%04X> <%s>" % (c, u.encode("utf-16-be").hex().upper()) for c, u in p) + "\nendbfchar")
    tou = ("/CIDInit /ProcSet findresource begin 12 dict begin begincmap /CIDSystemInfo << /Registry (Adobe) /Ordering (UCS) /Supplement 0 >> def "
           "/CMapName /Adobe-Identity-UCS def /CMapType 2 def 1 begincodespacerange <0000> <FFFF> endcodespacerange\n" + "\n".join(bl) +
           "\nendcmap CMapName currentdict /CMap defineresource pop end end")
    W = " ".join("%d [%s]" % (m[g], q(adv[g])) for g in sorted(gids, key=lambda g: m[g]))
    L = ["%% %s: the words used in this text, joined and placed, with the outlines of their letter forms." % face, "%% Outlines from %s, %s." % (ps, ver), "%% %s" % copy, "%% Licence: %s" % lic,
         "%% %d words. On the page they are ordinary Unicode text." % len(words),
         r"\GlyphSourceBegin{%s}{0}{%s}{%s %s %s %s}{%s}{%s}{%s}" % (face, fn, q(head.xMin), q(head.yMin), q(head.xMax), q(head.yMax), q(os2.sTypoAscender), q(os2.sTypoDescender), W)]
    h = zlib.compress(data, 9).hex().upper()
    L += [r"\GlyphSourceData{%s}" % h[i:i+20000] for i in range(0, len(h), 20000)] + [r"\GlyphSourceMap{%s}" % tou, r"\GlyphSourceEndTrueType{%d}" % len(data)]
    for w in words:
        width, run = shaped[w]; flat = all(y == 0 for _, _, y, _ in run); ops = []; x = 0
        if flat:
            arr = "["; hx = ""
            for g, gx, _, a in run:
                d = gx - x
                if abs(d * K) >= 1: arr += ("<%s>" % hx if hx else "") + q(-d) + " "; hx = ""
                hx += "%04X" % m[g]; x = gx + adv[g]
            arr += "<%s>]TJ" % hx; ops = arr
        else: ops = " ".join("1 0 0 1 %s %s Tm<%04X>Tj" % (q(gx), q(y), m[g]) for g, gx, y, _ in run)
        L.append(r"\GA{%s}{%s}{%s}{%s}" % ("".join("%04X" % ord(c) for c in w), q(width), w.encode("utf-16-be").hex().upper(), ops))
    letters = sorted({c for w in words if WORD.fullmatch(w) for c in w}); digits = sorted({c for w in words if DIG.fullmatch(w) for c in w}); singles = sorted({w for w in words if SINGLE.fullmatch(w)})
    decl = [r"\GL{%04X}" % ord(c) for c in letters] + [r"\GN{%04X}" % ord(c) for c in digits] + [r"\GP{%04X}" % ord(c) for c in singles]
    L += ["".join(decl[i:i+8]) + "%" for i in range(0, len(decl), 8)]
    L.append(r"\endinput"); pathlib.Path(out).write_bytes(("\n".join(L) + "\n").encode("utf-8"))
    print(face, ps, "words", len(words), "glyph forms", len(gids), "| outlines", len(data), "bytes | file", pathlib.Path(out).stat().st_size, "bytes")
main()
