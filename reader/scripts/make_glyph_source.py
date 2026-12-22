"""Write the characters a text uses as LaTeX source: outlines (compact font program, in ASCII85) plus a Unicode map.
No font file is needed by the LaTeX run. Font licence and origin go into the head of the file it writes.
usage: make_glyph_source.py FACE FONT.otf OUT.tex LANG(or -) TEXTFILE [TEXTFILE ...]
"""
import sys, io, zlib, base64, unicodedata, pathlib
from fontTools.ttLib import TTFont
from fontTools import subset

def needed(files):
    s = set()
    for f in files:
        for ch in pathlib.Path(f).read_text(encoding="utf-8-sig"):
            o = ord(ch)
            if o >= 0x2E80 and not (0xE000 <= o < 0xF900) and unicodedata.category(ch)[0] != "C": s.add(ch)
    return s

def locl(font, lang):
    """single substitutions of the 'locl' feature for one language (glyph name -> glyph name)"""
    if lang == "-" or "GSUB" not in font: return {}
    g = font["GSUB"].table; out = {}; idx = set()
    for sr in g.ScriptList.ScriptRecord:
        for lr in sr.Script.LangSysRecord:
            if lr.LangSysTag.strip() == lang: idx.update(lr.LangSys.FeatureIndex)
    for i in idx:
        fr = g.FeatureList.FeatureRecord[i]
        if fr.FeatureTag != "locl": continue
        for li in fr.Feature.LookupListIndex:
            for st in g.LookupList.Lookup[li].SubTable:
                st = getattr(st, "ExtSubTable", st)
                if hasattr(st, "mapping"): out.update(st.mapping)
    return out

PART = 450   # characters per font object, so that no single TeX token list or string becomes large

def main():
    face, fontfile, out, lang, *files = sys.argv[1:]
    chars = needed(files); font = TTFont(fontfile); cmap = font.getBestCmap(); loc = locl(font, lang)
    use = {}; missing = []
    for ch in sorted(chars):
        g = cmap.get(ord(ch))
        if g is None: missing.append(ch); continue
        use[ch] = loc.get(g, g)
    nm = lambda k: (font["name"].getDebugName(k) or "").replace("\n", " ")
    name, ver, copy, lic = nm(6), nm(5), nm(0), nm(13)
    hmtx = {g: font["hmtx"][g][0] for g in set(use.values())}
    os2, head = font["OS/2"], font["head"]; box = (head.xMin, head.yMin, head.xMax, head.yMax); asc, desc = os2.sTypoAscender, os2.sTypoDescender
    L = ["%% %s: the characters used in this text, as outlines written into the LaTeX source." % face,
         "%% Outlines from %s, %s." % (name, ver), "%% %s" % copy, "%% Licence: %s" % lic,
         "%% %d characters. On the page they are ordinary Unicode text, which can be searched and copied." % len(use)]
    order = sorted(use.items()); total = 0
    for k in range(0, len(order), PART):
        part = dict(order[k:k+PART]); f = TTFont(fontfile)
        opt = subset.Options(); opt.layout_features = []; opt.name_IDs = []; opt.notdef_outline = True; opt.hinting = False
        sb = subset.Subsetter(opt); sb.populate(glyphs=set(part.values())); sb.subset(f)
        b = io.BytesIO(); f.save(b); cff = TTFont(io.BytesIO(b.getvalue())).reader["CFF "]; total += len(cff)
        cid = lambda g: int(g[3:])
        crc = zlib.crc32((name + "".join(part)).encode()); tag = "".join(chr(65 + (crc >> (5 * i)) % 26) for i in range(6)); ps = tag + "+" + name
        seen = {}
        for ch, g in part.items(): seen.setdefault(cid(g), ch)
        items = sorted(seen.items()); bl = []
        for i in range(0, len(items), 100):
            q = items[i:i+100]
            bl.append("%d beginbfchar\n" % len(q) + "\n".join("<%04X> <%s>" % (c, ch.encode("utf-16-be").hex().upper()) for c, ch in q) + "\nendbfchar")
        tou = ("/CIDInit /ProcSet findresource begin\n12 dict begin\nbegincmap\n/CIDSystemInfo << /Registry (Adobe) /Ordering (UCS) /Supplement 0 >> def\n"
               "/CMapName /Adobe-Identity-UCS def\n/CMapType 2 def\n1 begincodespacerange\n<0000> <FFFF>\nendcodespacerange\n" + "\n".join(bl) +
               "\nendcmap\nCMapName currentdict /CMap defineresource pop\nend\nend")
        W = " ".join("%d [%d]" % (cid(g), hmtx[g]) for g in sorted(set(part.values()), key=cid) if hmtx[g] != 1000)
        L.append(r"\GlyphSourceBegin{%s}{%d}{%s}{%d %d %d %d}{%d}{%d}{%s}" % ((face, k // PART, ps) + box + (asc, desc, W)))
        h = zlib.compress(cff, 9).hex().upper()
        L += [r"\GlyphSourceData{%s}" % h[i:i+20000] for i in range(0, len(h), 20000)]
        L += [r"\GlyphSourceMap{%s}" % tou, r"\GlyphSourceEnd"]
        line = []
        for ch, g in part.items():
            line.append(r"\GC{%04X}{%04X}{%d}" % (ord(ch), cid(g), hmtx[g]))
            if len(line) == 5: L.append("".join(line) + "%"); line = []
        if line: L.append("".join(line) + "%")
    L.append(r"\endinput")
    pathlib.Path(out).write_bytes(("\n".join(L) + "\n").encode("utf-8"))
    print(face, name, "characters", len(use), "| outlines", total, "bytes | file", pathlib.Path(out).stat().st_size, "bytes | missing", "".join(missing) or "none")
main()
