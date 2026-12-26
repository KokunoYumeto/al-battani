"""Chinese edition of the tables of Part II that Part III does not print in Arabic (S06).

The readers of S06 (S06/FAMILY/p2_FAMILY.tex) reproduce Nallino's pages: the Arabic heads of the codex, his Latin
translation of them and the numbers. This script makes the same pages with Chinese in place of the Latin, as
EN/tables_part2/build_tables_zh.py does with English:

  python build_tables_zh.py list      the text runs that need Chinese and have none in heads_zh.tsv
  python build_tables_zh.py build     writes FAMILY_zh.tex for every family, checks that every run with Latin words
                                      has its Chinese and that every row of heads_zh.tsv is used, compiles each with
                                      XeLaTeX and joins the pages, in Nallino's order, into tables_zh.pdf

heads_zh.tsv has two columns, the run as it stands in the reader (white space collapsed, \\\\ for a line break) and
its Chinese. A run is the visible text between TeX commands; runs of numbers, of transliterated Arabic and Syriac
words and of the folio marks of the codex stand as they are. The numbers, the Arabic and the layout are not touched.
The spurious tables of pp. 297-307 are in English in ../../EN/nallino/ and are not repeated here."""
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
S06 = HERE.parent.parent / "S06"
FAMILIES = ["signs", "concordance", "mean_motions", "syzygies", "spherical", "equations", "eclipses", "parallax",
            "planets", "stations", "latitudes", "apparitions", "revolutions"]
CJKFONT = (r"\usepackage{xeCJK}\setCJKmainfont{NotoSerifCJKsc-Regular.otf}[BoldFont=NotoSerifCJKsc-Bold.otf,ItalicFont=NotoSansCJKsc-Regular.otf]" + "\n")
ARABIC = re.compile("[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF\uFB50-\uFDFF\uFE70-\uFEFF\u200c\u200d]+")
DIM = re.compile(r"^-?[\d.]+(mm|pt|cm|em|ex|in|bp|sp)$")
LAYOUT = {"begin", "end", "setlength", "settowidth", "addtolength", "newlength", "rule", "vspace", "hspace",
          "rotatebox", "multicolumn", "multirow", "parbox", "makebox", "raisebox", "llap", "rlap", "includegraphics",
          "newfontfamily", "setmainfont", "fontsize", "symbol", "kern", "resizebox", "scalebox", "colorbox", "color",
          "textcolor", "arrayrulecolor", "cline", "hhline", "label", "ref", "phantom", "hphantom", "vphantom",
          "renewcommand", "newcommand", "AbjadOver", "setcounter", "fbox", "framebox", "addfontfeatures",
          "extracolsep", "cmidrule", "rotatebox", "rotcell", "Rot", "rot", "vrule", "hrule", "raggedleft",
          "centering", "raggedright", "arraybackslash"}
TEXTARG = {"parbox", "makebox", "multicolumn", "rotatebox", "multirow", "raisebox", "colorbox", "fbox", "framebox",
           "llap", "rlap", "textcolor"}
MARKS = "āīūēōḥṣṭḍẓǵġḫẖḳṯḏšžčćśñàèìòùáéíóúâêîôûäëïöüçÿ‘’ʿʾĀĪŪḤṢṬḌẒǴŠŽČ"
ROMAN = re.compile(r"^(?=[ivxlc]+$)(c{0,3})(xc|xl|l?x{0,3})(ix|iv|v?i{0,3})$", re.I)
KEEP = {"NALLINO", "f", "v", "r", "a", "b", "c", "d", "e", "g", "h", "k", "l", "m", "n", "o", "p", "q", "s", "t",
        "u", "w", "x", "y", "z"}


def runs(tex):
    """(start, end, key) of every visible text run of the document body"""
    start = tex.index(r"\begin{document}") + len(r"\begin{document}")
    body = tex[start:]
    body = re.sub(r"(?<!\\)%.*", lambda m: " " * len(m.group(0)), body)
    body = ARABIC.sub(lambda m: " " * len(m.group(0)), body)
    n, out, i = len(body), [], 0
    cur = []   # (index, char)

    def flush():
        # a run begins and ends with its text: line breaks, spaces and thin spaces at its ends stay outside it
        while cur and (cur[0][1].isspace() or cur[0][1] in "\x00\\"):
            cur.pop(0)
        while cur and (cur[-1][1].isspace() or cur[-1][1] in "\x00\\"):
            cur.pop()
        if not cur:
            return
        a, e = cur[0][0], cur[-1][0] + 1
        raw = body[a:e]
        key = re.sub(r"\s+", " ", raw).strip()
        cur.clear()
        if re.search(r"[^\W\d_]{2,}", key) and not DIM.match(key):
            out.append((start + a, start + e, key))

    def group_end(j):
        op = body[j]
        cl = "}" if op == "{" else "]"
        depth = 0
        while j < n:
            c = body[j]
            if c == "\\":
                j += 2
                continue
            if c == op:
                depth += 1
            elif c == cl:
                depth -= 1
                if depth == 0:
                    return j + 1
            j += 1
        return j

    while i < n:
        c = body[i]
        if c == "\\" and body[i + 1:i + 2] == "\\":
            j = i + 2
            m = re.match(r"\s*\[[^\]]*\]", body[j:])
            if m:   # a spaced line break ends the run: the lines are separate entries of a column
                flush()
                i = j + m.end()
                continue
            cur.append((i, "\\"))
            cur.append((i + 1, "\\"))
            i += 2
            continue
        if c == "\\":
            m = re.match(r"\\([A-Za-z@]+)\*?", body[i:])
            if not m:   # \, \; \& and the like
                if body[i + 1:i + 2] in (",", ";", " ", "!", ":"):
                    cur.append((i, "\x00"))
                    cur.append((i + 1, "\x00"))
                    i += 2
                    continue
                flush()
                i += 2
                continue
            name = m.group(1)
            flush()
            i += m.end()
            if name in LAYOUT:
                args = []
                while i < n and body[i] in "{[":
                    e = group_end(i)
                    args.append((i, e))
                    i = e
                if name in TEXTARG and args and body[args[-1][0]] == "{":
                    i = args[-1][0] + 1
            continue
        if c in "{}&$^_~#":
            flush()
            i += 1
            continue
        cur.append((i, c))
        i += 1
    flush()
    return out


TIKZ = {"circle", "cycle", "at", "align", "center", "rotate", "font", "mm", "pt", "anchor", "left", "right", "above",
        "below", "scale", "inner", "sep", "xshift", "yshift", "draw", "fill", "line", "width", "node"}


def plain(key):
    """a run that stands as it is: numbers, transliterations, Greek, folio marks, Roman numerals, drawing code"""
    toks = re.findall(r"[^\W\d_]+", key)
    if toks and all(t in TIKZ for t in toks) and re.search(r"[()=;\]\[]", key):
        return True
    for word in re.split(r"[\s\\]+", key):
        if any(ch in MARKS for ch in word) or re.search("[Ͱ-Ͽἀ-῿]", word):
            continue   # a transliterated or a Greek word
        for tok in re.findall(r"[^\W\d_]+", word):
            if tok in KEEP or len(tok) == 1 or ROMAN.match(tok):
                continue
            return False
    return True


def load_heads():
    heads = {}
    path = HERE / "heads_zh.tsv"
    for k, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip() or line.startswith("#"):
            continue
        parts = line.split("\t")
        if len(parts) != 2:
            raise SystemExit(f"heads_zh.tsv line {k}: {len(parts)} columns")
        if parts[0] in heads:
            raise SystemExit(f"heads_zh.tsv line {k}: the run is there twice: {parts[0]}")
        heads[parts[0]] = parts[1]
    return heads


def roomy(t):
    """the readers of S06 set the text of the heads flush against the rules; here it keeps a little distance"""
    t = re.sub(r"(\\parbox\[c\]\{[^{}]*\}\{\\centering\\(?:scriptsize|footnotesize|small|tiny)) ?", r"\1\\vspace*{0.7mm}", t)
    return re.sub(r"(\\rotatebox\{90\}\{\\(?:scriptsize|tiny)\\begin\{tabular\})\{@\{\}c@\{\}\}",
                  r"\1{@{\\hspace{0.7mm}}c@{\\hspace{0.7mm}}}", t)


MONTHS = {
    "al-muḥarram": "穆哈兰姆月", "ṣafar": "色法尔月", "rabī‘ I": "赖比尔·敖外鲁月", "rabī‘ II": "赖比尔·阿赫勒月", "ǵumādà I": "主马达·敖外鲁月",
    "ǵumādà II": "主马达·阿赫勒月", "raǵab": "赖哲卜月", "sha‘bān": "舍尔邦月", "ramaḍān": "赖买丹月", "shawwāl": "闪瓦鲁月",
    "dhū ’l-qa‘dah": "都尔喀尔德月", "dhū ’l-ḥiǵǵah": "都尔黑哲月",
    "aylūl": "艾鲁勒月", "tishrīn I": "前提什林月", "tishrīn II": "后提什林月", "kānūn I": "前卡农月", "kānūn II": "后卡农月", "subāṭ": "舒巴特月",
    "ādhār": "阿达尔月", "nīsān": "尼散月", "ayyār": "艾亚尔月", "ḥazīrān": "哈齐兰月", "tammūz": "塔穆兹月", "āb": "阿布月"}


def month(key):
    m = re.fullmatch(r"([^.\\]+?)\.?( \\\\ \d+)?", key)
    name = MONTHS.get(m.group(1).replace("–", "-")) if m else None
    return name + (m.group(2) or "") if name else None


def chinese(fam, tex, heads, used, missing):
    spans = runs(tex)
    out, last = [], 0
    for a, e, key in spans:
        if key in heads:
            out.append(tex[last:a])
            out.append(heads[key])
            last = e
            used.add(key)
        elif month(key):       # the names of the months, which the English leaves in transliteration
            out.append(tex[last:a])
            out.append(month(key))
            last = e
        elif not plain(key):
            missing.append((fam, key))
    out.append(tex[last:])
    t = "".join(out)
    t = t.replace(r"\usepackage{polyglossia}", CJKFONT + r"\usepackage{polyglossia}", 1)
    t = t.replace(r"\setmainlanguage{latin}", r"\setmainlanguage{english}")
    t = t.replace("Path=./fonts/", f"Path=../../S06/{fam}/fonts/")
    t = re.sub(r"(\\textsuperscript\{[a-z]+\})\.(?=[\\} ]|$)", r"\1", t)   # the full stop of the Latin after hours and minutes
    return roomy(t)


HEAD = re.compile(r"\\noindent\\makebox\[\\textwidth\]\{(?:\\rlap\{(\d+)\}\\hfill|\\hfill\{\\scriptsize [^{}]*\}\\hfill"
                  r"\\llap\{(\d+)\}\})")


def page_numbers(tex):
    """Nallino's page number of every page of a reader, from its running head (\\llap on the right-hand pages,
    \\rlap on the left-hand ones)"""
    return [int(m.group(1) or m.group(2)) for m in HEAD.finditer(tex)]


TITLES = {"signs": "阿拉伯与罗马各年各月的标数表", "concordance": "阿拉伯纪年与罗马纪年对照表",
          "mean_motions": "阿拉伯历与罗马历中的平行度", "syzygies": "平朔与平望", "spherical": "正弦、赤纬、影与升度",
          "equations": "太阳与月亮的均差", "eclipses": "日食与月食", "parallax": "视差", "planets": "行星的均差",
          "stations": "行星的留", "latitudes": "行星的黄纬", "apparitions": "行星的出现与隐伏",
          "revolutions": "流年回归与小时表"}


def title_of(fam):
    return TITLES[fam]


def ranges(nums):
    out, a, b = [], nums[0], nums[0]
    for p in nums[1:]:
        if p == b + 1:
            b = p
            continue
        out.append((a, b))
        a = b = p
    out.append((a, b))
    return out


FRONT = r"""\documentclass[11pt]{article}
\usepackage[paperwidth=210mm,paperheight=297mm,margin=25mm]{geometry}
\usepackage{fontspec}
CJKFONT\usepackage{polyglossia}
\setmainlanguage{english}
\setmainfont{Linux Libertine O}[Ligatures=TeX]
\pagestyle{empty}\setlength{\parindent}{0pt}\setlength{\parskip}{0.6em}\linespread{1.12}
\begin{document}
\begin{center}{\LARGE 巴塔尼《萨比积尺》}\\[2mm]
{\Large 纳利诺校订本第二部分的表，中文本}\end{center}
\vspace{6mm}
纳利诺（C. A. Nallino）在 \textit{Al-Battānī sive Albatenii opus astronomicum} 第二部分（米兰，1907年）中，由埃斯科里亚尔抄本印出巴塔尼的各表，
保留抄本的阿拉伯文表头，并附他的拉丁文译文。第三部分也以阿拉伯文印出的表（年代表、地理表、两幅圆图、星表与1211年各星的表），
在中文本《萨比积尺》中由阿拉伯文译出；第297–307页的伪托的表，连同纳利诺的注，见本版的英文部分。本册给出第二部分其余的表，
照本仓库转录的样子（S06），以中文代替纳利诺的拉丁文。各数、阿拉伯文、抄本的叶码与纳利诺的页码都照原书；方括号〔 〕标出纳利诺所补的词。
影表（第60页）的标题，纳利诺的拉丁文两处作“北极出地高度”，而阿拉伯文只说“高度”：各数属于太阳的高度，译文依从阿拉伯文。
术语与中文本《萨比积尺》及其词汇表相同。

\vspace{4mm}
\begin{tabular}{@{}p{100mm}@{\hspace{4mm}}l@{}}
ROWS\end{tabular}

\vfill
{\small\textbf{Generated under the coordination of Floris Alderliefste.} 表格转录由 Anthropic Claude Opus 5.5（effort max）完成；中文表头由 Anthropic Claude Opus 5.6（effort max）AI 译成（2026年12月）。纳利诺的版本在公有领域之中。}
\end{document}
"""


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    mode = sys.argv[1] if len(sys.argv) > 1 else "build"
    heads = load_heads() if (HERE / "heads_zh.tsv").exists() else {}
    used, missing = set(), []
    texts = {}
    for fam in FAMILIES:
        tex = (S06 / fam / f"p2_{fam}.tex").read_text(encoding="utf-8")
        texts[fam] = chinese(fam, tex, heads, used, missing)
    if mode == "list":
        seen = {}
        for fam, key in missing:
            seen.setdefault(key, []).append(fam)
        for key, fams in seen.items():
            print(f"{key}\t{','.join(sorted(set(fams)))}\t{len(fams)}")
        print(f"{len(seen)} runs without Chinese", file=sys.stderr)
        return
    if missing:
        for fam, key in missing[:40]:
            print(f"no Chinese: {fam}: {key}")
        raise SystemExit(f"{len(missing)} runs without Chinese")
    unused = sorted(set(heads) - used)
    if unused:
        raise SystemExit("rows of heads_zh.tsv not used: " + "; ".join(unused[:20]))
    from pypdf import PdfReader, PdfWriter

    def xelatex(name):
        r = subprocess.run(["xelatex", "-interaction=nonstopmode", "-halt-on-error", name], cwd=HERE,
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        stem = name[:-4]
        log = (HERE / f"{stem}.log").read_text(encoding="utf-8", errors="replace")
        if r.returncode != 0:
            raise SystemExit(f"{stem}: XeLaTeX failed:\n" + r.stdout[-2000:])
        for ext in ("aux", "log"):
            (HERE / f"{stem}.{ext}").unlink(missing_ok=True)
        return sorted(set(re.findall(r"Missing character: There is no (.) ", log)))

    pages, bad = [], []
    for fam in FAMILIES:
        texfile = HERE / f"{fam}_zh.tex"
        texfile.write_text(texts[fam], encoding="utf-8", newline="\n")
        miss = xelatex(texfile.name)
        nums = page_numbers(texts[fam])
        count = len(PdfReader(str(HERE / f"{fam}_zh.pdf")).pages)
        if count != len(nums):
            raise SystemExit(f"{fam}: {count} pages in the PDF, {len(nums)} running heads")
        print(f"{fam}: pp. {', '.join(f'{a}-{b}' for a, b in ranges(nums))} ({count}), missing characters: "
              f"{''.join(miss) or 'none'}")
        bad += miss
        pages += [(p, fam, k) for k, p in enumerate(nums, 1)]
    pages.sort()
    if len({p for p, _, _ in pages}) != len(pages):
        raise SystemExit("a page of Part II is in two readers")
    rows = []
    for fam in FAMILIES:
        nums = [p for p, f, _ in pages if f == fam]
        rows.append(title_of(fam) + r" & 第 " + "、".join(f"{a}--{b}" if a != b else str(a) for a, b in ranges(nums))
                    + r" 页 \\")
    (HERE / "front_zh.tex").write_text(FRONT.replace("CJKFONT", CJKFONT).replace("ROWS", "\n".join(rows)), encoding="utf-8", newline="\n")
    bad += xelatex("front_zh.tex")
    if bad:
        raise SystemExit("missing characters: " + "".join(sorted(set(bad))))
    readers = {fam: PdfReader(str(HERE / f"{fam}_zh.pdf")) for fam in FAMILIES}
    w = PdfWriter()
    w.add_page(PdfReader(str(HERE / "front_zh.pdf")).pages[0])
    pos = {}
    for p, fam, k in pages:
        pos[p] = len(w.pages)
        w.add_page(readers[fam].pages[k - 1])
    marks = sorted((a, b, fam) for fam in FAMILIES for a, b in ranges([p for p, f, _ in pages if f == fam]))
    for a, b, fam in marks:
        w.add_outline_item(f"{title_of(fam)}，第{a}-{b}页" if a != b else f"{title_of(fam)}，第{a}页", pos[a])
    w.add_metadata({"/Title": "巴塔尼《萨比积尺》，纳利诺校订本第二部分的表，中文本",
                    "/Creator": "build_tables_zh.py"})
    with open(HERE / "tables_zh.pdf", "wb") as f:
        w.write(f)
    for name in [f"{fam}_zh.pdf" for fam in FAMILIES] + ["front_zh.pdf"]:   # joined into tables_zh.pdf
        (HERE / name).unlink()
    print(f"tables_zh.pdf: {len(pages)} pages of tables and a front page, Part II pp. {pages[0][0]}-{pages[-1][0]}")


main()
