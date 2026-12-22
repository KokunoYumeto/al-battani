"""armilla.py : Schiaparelli's armillary sphere (Nallino, Part I p. 320), the outline of the repository's drawing as one PDF form, used by the Latin and the English"""
import re, common as c
from pathlib import Path
def simplify(P, eps):
    """Douglas-Peucker on a closed line"""
    def dp(a, b):
        st = [(a, b)]; keep = {a, b}
        while st:
            i, j = st.pop(); (x1, y1), (x2, y2) = P[i], P[j]; dx, dy = x2 - x1, y2 - y1; L = (dx * dx + dy * dy) ** .5; m, k = 0, None
            for q in range(i + 1, j):
                x, y = P[q]; d = abs(dy * (x - x1) - dx * (y - y1)) / L if L > 1e-9 else ((x - x1) ** 2 + (y - y1) ** 2) ** .5
                if d > m: m, k = d, q
            if m > eps: keep.add(k); st += [(i, k), (k, j)]
        return keep
    if len(P) < 5: return P
    far = max(range(len(P)), key=lambda q: (P[q][0] - P[0][0]) ** 2 + (P[q][1] - P[0][1]) ** 2); P.append(P[0]); k = dp(0, far) | dp(far, len(P) - 1); return [P[i] for i in sorted(k)][:-1]
def build(eps=.1):
    t = (Path(c.B) / 'S04/versio/figures/AB01-PDF0409-F01.tex').read_text(encoding='utf-8'); W, H = 358.2, 462.; u = .9935 / 1.00375; s = .05; out = []; n0 = n1 = 0
    for f in re.findall(r'\\fill\[even odd rule\](.*?);', t, re.S):
        path = []
        for sub in f.split('cycle'):
            P = [(float(a), float(b)) for a, b in re.findall(r'\(([\d.]+),([\d.]+)\)', sub)]
            if len(P) < 3: continue
            n0 += len(P); Q = simplify(P, eps); n1 += len(Q); Z = [(round(x * u / s), round((H - y) * u / s)) for x, y in Q]; path.append(' '.join('%d %d %s' % (x, y, 'l' if i else 'm') for i, (x, y) in enumerate(Z)) + ' h')
        if path: out.append(' '.join(path) + ' f*')
    L = []; cur = ''
    for w in '\n'.join(out).split(' '):
        if len(cur) + len(w) > 110: L.append(cur); cur = ''
        cur += (' ' if cur else '') + w
    L.append(cur); body = '\n'.join(L); pieces = []; k = 0; B_ = re.split(r'(?<=f\*)\n', body.replace('f*\n', 'f*\n'))
    tex = '%% Schiaparelli\'s armillary sphere, the traced outline of the print as one PDF form; the letters are set as text beside it.\n\\begingroup\\setbox0\\hbox to 0pt{\\pdfliteral{q %.4f 0 0 %.4f 0 0 cm}%%\n' % (s, s) + '\n'.join('\\pdfliteral{%s}%%' % x for x in B_) + '\n\\pdfliteral{Q}\\hss}\\wd0=%.3fpt \\ht0=%.3fpt \\dp0=0pt \\immediate\\pdfxform0 \\xdef\\Armilla{\\pdfrefxform\\the\\pdflastxform\\relax}\\endgroup\n' % (W * .9935, H * .9935)
    (c.UP / 'armilla.tex').write_text(tex, encoding='utf-8', newline='\n'); print('armilla points', n0, '->', n1, 'pieces', len(B_), 'bytes', len(tex))
def figure(t):
    """the drawing's TikZ with the outline replaced by the form"""
    return re.sub(r'(\\fill\[even odd rule\].*?;[^\n]*\n)+', lambda m: r'\node[anchor=north west,inner sep=0pt] at (0,0) {\Armilla};' + '\n', t, flags=re.S) if t.count(r'\fill[even odd rule]') > 50 else t
if __name__ == '__main__': build()
