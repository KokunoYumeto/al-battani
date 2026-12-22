"""freeze.py : after build.py --passes=3, writes ../tex: the same LaTeX, with the page numbers, links and bookmarks frozen,
so that one run of pdfLaTeX sets the book (onepass.sty reads the two frozen files)."""
import re, shutil, common as c, fitz
O = c.UP; Bd = O / 'build'; T = c.HERE.parent / 'tex'
def inputs(f, seen):
    for m in re.finditer(r'\\(?:input|usepackage)\{([^}]*)\}', (O / f).read_text(encoding='utf-8')):
        for n in m.group(1).split(','):
            for x in (n, n + '.tex', n + '.sty'):
                if (O / x).is_file() and x not in seen: seen.append(x); inputs(x, seen)
    return seen
F = [f for f in inputs('main.tex', []) if f != 'main.tex']
for f in F: shutil.copyfile(O / f, T / f)
aux = (Bd / 'main.aux').read_text(encoding='utf-8'); (T / 'frozen-aux.tex').write_bytes(aux.encode()); toc = fitz.open(str(Bd / 'main.pdf')).get_toc()
E = re.findall(r'\\BKM@entry\{id=(\d+)(,open)?,dest=\{([0-9A-F]+)\}[^}]*(?:\}[^{}]*)?\}\{([0-9A-F]+)\}', aux); assert len(E) == len(toc)
kids = [sum(1 for j in range(i + 1, next((k for k in range(i + 1, len(toc)) if toc[k][0] <= toc[i][0]), len(toc))) if toc[j][0] == toc[i][0] + 1) for i in range(len(toc))]
(T / 'frozen-bookmarks.tex').write_bytes(('% the bookmarks of the edition, read by onepass.sty\n' + ''.join('\\OnePassBookmark{%s}{%s%d}{%s}%%\n' % (bytes.fromhex(d).decode(), '' if o else '-', k, h) for (i, o, d, h), k in zip(E, kids))).encode())
m = (O / 'main.tex').read_text(encoding='utf-8'); b = '\\begin{document}\n'; assert m.count(b) == 1
m = '% al-Battani, al-Zij al-Sabi. One run of pdfLaTeX on main.tex sets the book: onepass.sty takes the page numbers, links and bookmarks from the two frozen files.\n% After a change of the text, take out the line \\usepackage{onepass} and run pdfLaTeX until the references settle.\n' + m.split('\n', 1)[1].replace(b, '\\usepackage{onepass}\n' + b)
(T / 'main.tex').write_bytes(m.encode()); print('frozen:', len(F) + 3, 'files,', len(toc), 'bookmarks')
