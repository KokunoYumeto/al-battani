"""build.py [PARTS] : the reader. Writes out/*.tex from the repository, the letter forms, and sets the book in build/.
PARTS: en,zh,ar,la,... (default: all that exist).  Options: --passes N, --tex (no compile)."""
import sys, re, subprocess, shutil, time, os; from pathlib import Path
import common as c, glyphs as g
opt = [a for a in sys.argv[1:] if a.startswith("--")]; arg = [a for a in sys.argv[1:] if not a.startswith("--")]
PARTS = arg[0].split(",") if arg else ["en", "zh"]; BUILD = c.HERE / "out/build"; BUILD.mkdir(exist_ok=True)
FONTS = {"SY": ("NotoSansSyriac-Regular.ttf", "syrc", "syr", True), "HE": ("NotoSerifHebrew-Regular.ttf", "hebr", "he", True), "CO": ("NotoSansCoptic-Regular.ttf", "copt", "cop", False), "ET": ("NotoSerifEthiopic-Regular.ttf", "ethi", "am", False)}
CJK = c.font("NotoSerifCJKsc-Regular.otf"); AMIRI = c.HERE / "fonts/Amiri-Regular.ttf"
for f in ("style.tex", "preamble.tex", "glyphsource.sty", "back.tex"): shutil.copyfile(c.HERE.parent / "tex" / f, c.UP / f)   # written by hand
import armilla; armilla.build()
def make():
    files = []
    import zij
    INTRO = {"en": (r"ENGLISH TRANSLATION", r"The Sabian Zīj", r"translated from the Arabic; Nallino's Latin was used as a check on the meaning", "English: the Sabian Zij"),
             "zh": (r"中文译本", r"《萨比积尺》", r"译自阿拉伯文，并以纳利诺的拉丁文译本核对文意", "中文: 《萨比积尺》")}
    body = []
    for l in ("en", "zh"):
        if l not in PARTS: continue
        import nalt; zij.build(l); nalt.alias(l); nalt.build(l); files += ["zij-%s" % l, "zijtab-%s" % l, "tab-%s" % l]; k = INTRO[l]
        body.append("\\Enter{%s}%s\\thispagestyle{zijfirst}\n\\LangTitle{%s}{%s}{%s}{%s}\n\\input{zij-%s}\n\\input{zijtab-%s}\n\\WidePages\\marks\\UnMarks{%s}\\input{tab-%s}\\NormalPages\\PartOne\\pagestyle{zij}" % (l, r"\begingroup\ToChinese" if l == "zh" else "", k[0], k[1], k[2], c.pdfstr(k[3]), l, l, {"en": "Number tables", "zh": "数表"}[l], l) + ("\n\\clearpage\\endgroup" if l == "zh" else ""))
    if "en" in PARTS or "nal" in PARTS:
        import enpart, tnopart; files += enpart.build() + tnopart.build(); k = next((i for i, x in enumerate(body) if x.startswith("\\Enter{en}")), None); q = enpart.order()
        if k is None: body.insert(0, "\\Enter{en}" + q)
        else: body[k] += "\n" + q
    if "la" in PARTS:
        import lapart, laorder; c.LAPARTS = lapart.build(next((o.split('=')[1].split(',') for o in opt if o.startswith('--la=')), None)); files += c.LAPARTS;
        if not any(o.startswith("--la=") for o in opt) or any("tab-la" in o for o in opt): import nalt; nalt.build("la"); c.LAPARTS.append("tab-la"); files.append("tab-la")
        body.insert(0, "\\Enter{la}\\thispagestyle{zijfirst}\\LatinHyphens\n\\LangTitle{VERSIO LATINA}{Opus astronomicum}{%s}{%s}\n%s\\EnglishHyphens" % (r"Latine versum, adnotationibus instructum a Carolo Alphonso Nallino", c.pdfstr("Latin: Opus astronomicum, translated by C. A. Nallino"), laorder.lain(c.LAPARTS)))
    if "ar" in PARTS:
        import arabic; ends, _ = arabic.build(); files += ["zij-ar", "zijtab-ar"]; import artab; artab.build(); print("Arabic: pages", len(arabic.FIRST), {k: len(v) for k, v in arabic.REPORT.items()}); import artnotes, arkey; artnotes.build(); arkey.build(); files += ["key-ar", "corr-ar", "art-en"]
        body.insert(0, "\\Enter{ar}\\thispagestyle{zijfirst}\n\\begin{RightToLeft}{AR}\\ArText\n\\ArTitle{النصّ العربيّ}{كتاب الزيج الصابئ}{تاليف ابي عبد اللّٰه محمّد بن سنان بن جابر الحرّانيّ المعروف بالبَتّانيّ}{%s}\n\\input{key-ar}\n\\input{zij-ar}\n\\end{RightToLeft}\n\\marks\\UnMarks{\\unexpanded{\\AR{الجداول}}}\n\\input{zijtab-ar}\n\\input{corr-ar}" % c.pdfstr("Arabic: كتاب الزيج الصابئ"))
    import anchors; anchors.run([l for l in ("ar", "en", "zh", "la") if l in PARTS])
    if "--front" in opt:
        import front; front.build(); files += ["cover", "contents", "glossary", "glossary-zh", "names-zh", "english-made", "back"]
        body.insert(0, "\\Enter{en}\\pagestyle{guide}\\input{cover}\n\\input{contents}\\pagestyle{zij}"); body.append("\\Enter{en}\\pagestyle{guide}\\input{back}")
    texts = [c.UP / (f + ".tex") for f in files]
    (BUILD / "mainbody.txt").write_text("\n".join(body), encoding="utf-8")
    (c.UP / "chars.tex").write_bytes(c.chars_tex().encode()); (c.UP / "zero.tex").write_bytes(g.zero_tex().encode())
    g.emit("AR", AMIRI, c.UP / "ar-glyphs.tex", "arab", "ar", True, None, texts + [c.UP / "style.tex"] + [BUILD / "mainbody.txt"])
    forms = []
    for f, (font, scr, lang, rtl) in FONTS.items():
        if c.WORDS[f]: g.emit(f, c.HERE / "fonts" / font, c.UP / f"{f.lower()}-glyphs.tex", scr, lang, rtl, c.WORDS[f]); forms.append(r"\input{%s-glyphs}" % f.lower())
    g.emit("SI", c.HERE / "fonts/NotoSerif-Regular.ttf", c.UP / "si-glyphs.tex", "latn", "en", False, set(c.RARE) - {"✜"}); forms.append(r"\input{si-glyphs}")
    g.emit("SX", c.HERE / "fonts/NotoSansSymbols2-Regular.ttf", c.UP / "sx-glyphs.tex", "zsym", "en", False, {"✜"}); forms.append(r"\input{sx-glyphs}")
    main = "\n".join(body)
    if any(f.endswith("-zh") for f in files) or "--front" in opt:
        (BUILD / "zhmain.txt").write_text(main, encoding="utf-8"); S = (c.ROUTE / "make_glyph_source.py").read_text(encoding="utf-8").rstrip(); assert S.endswith("\nmain()")
        d = {"__name__": "x"}; exec(S[:-len("main()")], d); old = d["needed"]; d["needed"] = lambda fs: old(fs) | set("“”—…·")
        sys.argv = ["x", "SC", CJK, str(c.UP / "zh-glyphs.tex"), "-"] + [str(t) for t in texts if t.stem.endswith("-zh") or t.stem in ("cover", "contents", "english-made", "back")] + [str(BUILD / "zhmain.txt")]; d["main"]()
        z = (c.UP / "zh-glyphs.tex").read_text(encoding="utf-8")
        z = re.sub(r"\\GC\{(201C|201D|2014|2026|00B7)\}", r"\\GW{\1}", z); (c.UP / "zh-glyphs.tex").write_bytes(z.encode()); forms.append(r"\input{zh-glyphs}")
    for f in sorted(c.UP.glob("*-glyphs.tex")): c.ofl().put(f)                 # the licence of the font data stands in each file that holds it
    (c.UP / "forms.tex").write_bytes(("\n".join(forms) + "\n").encode())
    (c.UP / "main.tex").write_bytes((r"""%% al-Battani, al-Zij al-Sabi'. Compile with pdfLaTeX until the references settle.
\pdfminorversion=7
\documentclass[11pt]{article}
\usepackage[a4paper,left=26mm,right=26mm,top=21.5mm,bottom=20.5mm,headheight=16pt,headsep=11pt,footskip=25pt]{geometry}
\input{preamble}
\begin{document}
\pagestyle{zij}
""" + main + "\n\\end{document}\n").replace("%%", "%").encode("utf-8"))
def run(n):
    for f in c.UP.iterdir():
        if f.suffix in (".tex", ".sty"): shutil.copyfile(f, BUILD / f.name)
    for i in range(n):
        t = time.time(); r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "main.tex"], cwd=BUILD, capture_output=True); log = (BUILD / "main.log").read_text(encoding="utf-8", errors="replace")
        out = re.findall(r"Output written on main.pdf \((\d+) pages?, (\d+) bytes", log); print("pass", i + 1, out, "%.0f s" % (time.time() - t), "errors", len(re.findall(r"^!", log, re.M)), "overfull", len(re.findall(r"^Overfull \\hbox", log, re.M)), "undefined links", len(re.findall(r"has been referenced but does not exist", log)))
        if i == n - 1:
            for m in list(re.finditer(r"^!.*(?:\n.*){0,6}", log, re.M))[:6]: print(m.group(0)[:420]); print("--")
            mc = re.findall(r"Missing character.*", log); print("missing characters", len(mc), mc[:4])
if __name__ == "__main__":
    make()
    if "--tex" not in opt: run(int(next((o.split("=")[1] for o in opt if o.startswith("--passes=")), "2")))
