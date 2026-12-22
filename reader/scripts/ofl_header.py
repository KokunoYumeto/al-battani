# -*- coding: utf-8 -*-
"""ofl_header.py FILE.tex [FILE.tex ...] [--check]: the notice and the complete text of the SIL Open Font License 1.1, as comment lines, at the top of a file that holds
letter shapes (font data) written into LaTeX source. Hexagon asked for it on 22 Dec 2026 (hexagon:2612.05812v1, 2612.05885v1), and the licence itself demands it:
a copy of the font data is always accompanied by the copyright notice and the licence, also on GitHub. The rest of the file stays byte for byte; a second run changes nothing.
The fonts and their notices are read from the lines "% Outlines from NAME, VERSION" / "% <copyright notice>" that make_glyph_source.py and make_arabic_source.py write.
As a module: block(text) gives the comment block for the text of such a file, put(path) writes it. Claude Opus 5.6 at effort max."""
import pathlib, re, sys
HERE = pathlib.Path(__file__).parent
BEGIN, END = "% ==== Licence of the font data in this file ====", "% ==== End of the licence of the font data ===="
SOURCE = {"Serif": "Copyright 2017-2022 Adobe (http://www.adobe.com/), with Reserved Font Name 'Source'. Source is a trademark of Adobe in the United States and/or other countries.",
          "Sans": "Copyright 2014-2025 Adobe (http://www.adobe.com/), with Reserved Font Name 'Source'. Source is a trademark of Adobe in the United States and/or other countries."}


def strip(t):
    while BEGIN in t:                                  # a file put together from several parts may have it more than once
        a, b = t.find(BEGIN), t.find(END); assert 0 <= a < b, "half a licence block"
        t = t[:a] + t[b + len(END) + 1:]
    return t


def block(t):
    t = strip(t); lines = t.split("\n"); fonts = {}
    for i, l in enumerate(lines):
        m = re.match(r"% Outlines from ([^,]+), (Version \d+(?:\.\d+)*)", l)
        if m:
            fonts.setdefault(lines[i + 1][2:].strip(), []).append((m.group(1), m.group(2)))
        assert not (m and not re.search("©|Copyright", lines[i + 1])), lines[i + 1][:200]
    assert fonts, "no font is named in this file"
    out = [BEGIN, "%", "% The letter shapes in this file are data of the fonts named here. They are distributed under the SIL Open Font License, Version 1.1,",
           "% and not under the licence chosen for our own contributions to this edition (CC0 1.0). They remain under the SIL Open Font License",
           "% wherever this file is passed on; the complete text of that licence follows. The file holds only the characters used in the edition.", "%"]
    for notice, names in fonts.items():
        seen = []; [seen.append(n) for n in names if n not in seen]
        out += ["%% %s" % ", ".join("%s (%s)" % n for n in seen) + ":", "%   " + notice]
        if "CJK" in seen[0][0]:
            k = "Serif" if "Serif" in seen[0][0] else "Sans"
            out += ["%   Noto is a trademark of Google Inc.", "%%   Adobe publishes the same typeface as Source Han %s, with this notice:" % k, "%   " + SOURCE[k]]
    if "Koichi Kamichi" in t:
        out += ["% Jigmo2, for a few rare characters: Koichi Kamichi (https://kamichikoichi.github.io/jigmo/). Its author has dedicated this font to the",
                "%   public domain (CC0 1.0); the licence below does not concern it."]
    lic = (HERE / "OFL.txt").read_text(encoding="utf-8").rstrip("\n").split("\n")
    return "\n".join(out + ["%"] + [("% " + l).rstrip() for l in lic] + ["%", END]) + "\n"


def put(path, check=False):
    p = pathlib.Path(path); raw = p.read_bytes(); t = raw.decode("utf-8"); new = block(t) + strip(t)
    assert "\r" not in t, "CRLF in " + str(p)
    if new != t and not check:
        q = p.with_suffix(".tmp"); q.write_bytes(new.encode("utf-8")); q.replace(p)
    return "same" if new == t else ("missing or old" if check else "written")


if __name__ == "__main__":
    for f in sys.argv[1:]:
        if not f.startswith("--"):
            print(put(f, "--check" in sys.argv), f)
