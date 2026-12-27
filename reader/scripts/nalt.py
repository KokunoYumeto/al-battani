"""nalt.py : the tables of Nallino's Part II, one printed page after the other: Latin (S06, S13), English and Chinese (tables_part2);
and the anchors of his pages of names and stars in the English and Chinese tables"""
import re, common as c
from pathlib import Path
B = Path(c.B)
S6 = ['signs', 'concordance', 'mean_motions', 'syzygies', 'spherical', 'equations', 'eclipses', 'parallax', 'planets', 'stations', 'latitudes', 'apparitions', 'revolutions']
S13 = ['chronology/p2_chronology', 'geography/p2_geography', 'diagrams/p2_climates', 'star_catalogue/p2_star_catalogue', 'status_1211/p2_status_1211']
TITLE = {  # the groups of tables: first page -> key, English, Latin, Chinese
    1: ('kings', 'Kings and caliphs', 'Reges et khalifae', '诸王与哈里发'), 7: ('signs', 'Weekday marks of the years and months', 'Signa annorum et mensium', '年月的星期数'), 9: ('concordance', 'The years of the Hijra and of the Romans', 'Anni Arabici cum Romanis comparati', '希吉来历与罗马历对照'),
    19: ('motions1', 'Mean motions in Roman years', 'Motus medii ad annos Romanos', '平行度：罗马年'), 29: ('syzygies1', 'Mean syzygies in Roman years', 'Syzygiae mediae ad annos Romanos', '平朔望：罗马年'), 33: ('places', 'Regions and cities', 'Regiones et urbes', '地区与城市'),
    55: ('spherical', 'Sines, declinations, shadows and ascensions', 'Sinus, declinationes, umbrae, ascensiones', '正弦、赤纬、影长与升度'), 72: ('motions2', 'Mean motions in Arabic years', 'Motus medii ad annos Arabicos', '平行度：阿拉伯年'), 78: ('equations', 'Equations of the Sun and the Moon', 'Aequationes Solis et Lunae', '日月的差'),
    84: ('syzygies2', 'Mean syzygies in Arabic years', 'Syzygiae mediae ad annos Arabicos', '平朔望：阿拉伯年'), 88: ('eclipses', 'Eclipses', 'Eclipses', '食'), 92: ('climes', 'The figure of the seven climes', 'Circuli septem climatum', '七气候带图'), 93: ('parallax', 'Parallaxes', 'Parallaxes', '视差'),
    102: ('motions3', 'Mean motions of the planets in Arabic years', 'Motus medii planetarum ad annos Arabicos', '行星平行度：阿拉伯年'), 108: ('planets', 'Equations of the five planets', 'Aequationes quinque planetarum', '五星的差'), 138: ('stations', 'Stations of the planets', 'Stationes planetarum', '行星的留'),
    140: ('latitudes', 'Latitudes of the planets', 'Latitudines planetarum', '行星的黄纬'), 142: ('apparitions', 'Appearances and disappearances of the planets', 'Apparitiones et occultationes planetarum', '行星的见伏'), 144: ('stars', 'The catalogue of the fixed stars', 'Catalogus stellarum fixarum', '恒星表'),
    178: ('status', 'The stars for the year 1211', 'Status stellarum fixarum anno 1211', '1211 年恒星位置表'), 187: ('revolutions', 'Revolutions of the years; altitudes and azimuths of the hours', 'Revolutiones annorum; altitudines et directiones horarum', '岁余；各时刻的高度与方位')}
HEAD = re.compile(r'\\noindent(?:\\makebox\[\\textwidth\]\{| )(.*?)\\par\s*\\vspace\{-1mm\}\\noindent\\rule\{\\textwidth\}\{\.4pt\}\\par(?:\s*\\vspace\{\d+mm\})?', re.S)
def split(f):
    t = f.read_text(encoding='utf-8'); i = t.index(r'\begin{document}'); pre = t[:i]; W = 210 - 2 * int(re.search(r'margin=(\d+)mm', pre).group(1)); lib = 'Linux Libertine' in pre; d = re.search(r'settowidth\{\\Dw\}\{(0+)\}', pre)
    out = []
    for p in re.split(r'\\clearpage\b|\\newpage\b', t[i + len(r'\begin{document}'):t.rindex(r'\end{document}')]):
        if not p.strip(): continue
        m = HEAD.search(p[:900]); n = [int(x) for x in re.findall(r'(?<![\d.])(\d{1,3})(?=[}\\]|$)', m.group(1))] if m else [1]
        out.append((n[0] if n else 0, W, lib, len(d.group(1)) if d else 3, (p[:m.start()] + p[m.end():]) if m else p))
    return out
def fit(t):
    """a cell over two rows of a head is held to the height of the two rows"""
    o = []; i = 0; k = r'\multirow{2}{*}{'
    while True:
        j = t.find(k, i)
        if j < 0: return ''.join(o) + t[i:]
        s = j + len(k); d = 1; e = s
        while d: d += {'{': 1, '}': -1}.get(t[e], 0) if t[e - 1] != '\\' else 0; e += 1
        o.append(t[i:s] + (r'\adjustbox{max totalheight=17.6mm}{' + t[s:e - 1] + '}' if t[s:].startswith(r'\parbox') else t[s:e - 1]) + '}'); i = e
STRETCH = [((9, 18), 1.131), ((29, 30), 1.127), ((32, 32), 1.127), ((84, 86), 1.127), ((55, 56), 1.099), ((57, 57), 1.107), ((65, 65), 1.074), ((66, 66), 1.078), ((67, 67), 1.107), ((78, 83), 1.315), ((108, 137), 1.126), ((141, 141), 1.029)]
def widen(t, n):
    """a table whose title is wider than its columns: all columns are widened evenly, so that the last one is not stretched"""
    f = next((f for (a, b), f in STRETCH if a <= n <= b), None)
    if not f: return t
    o = []; i = 0; k = r'\begin{tabular}'
    while True:
        j = t.find(k, i)
        if j < 0: return ''.join(o) + t[i:]
        s = j + len(k); d = 0; e = s
        while True:
            d += {'{': 1, '}': -1}.get(t[e], 0); e += 1
            if d == 0: break
        spec = t[s:e]; W = re.search(r'\\multicolumn\{\d+\}\{\|*c\|*\}\{\\parbox\{([\d.]+)mm\}', t[e:e + 300]); w = [float(x) for x in re.findall(r'p\{([\d.]+)mm\}', spec)]
        if W and w and float(W.group(1)) > sum(w) + 1.4 * len(w) - 1: spec = re.sub(r'p\{([\d.]+)mm\}', lambda m: 'p{%.2fmm}' % (float(m.group(1)) * f), spec)
        o.append(t[i:s] + spec); i = e
def conv(t, n=0):
    t = widen(fit(t), n)
    if 138 <= n <= 141: t = t.replace(r'\parbox[c][18mm][c]', r'\parbox[c][21mm][c]').replace(r'\parbox[c][14mm][c]', r'\parbox[c][20mm][c]').replace(r'\multirow{3}{*}{', r'\multirow{3}{*}[0.6mm]{')   # room for the first column's head
    if n in (91, 108): t = t.replace(r'[c][22mm][c]', r'[c][26mm][c]').replace(r'[c][16mm][c]', r'[c][19mm][c]')
    t = t.replace(r'r||p{78mm}|', r'r||p{66mm}|'); t = re.sub(r'\\parbox\{9mm\}\{\\centering\\small Plaga Caeli\.\}', lambda m: r'\parbox{9mm}{\centering\small\rule{0pt}{10pt}Plaga Caeli.\rule[-4pt]{0pt}{4pt}}', t)
    if n in (165, 172): t = t.replace(r'r||p{66mm}|', r'r||p{56mm}|')
    t = t.replace(r'\begin{Arabic}', r'\begin{RightToLeft}{AR}').replace(r'\end{Arabic}', r'\end{RightToLeft}').replace(r'\AbjadOver{', r'\Over{').replace(r'\thispagestyle{empty}', '')
    t = re.sub(r'(?:\\vspace\{-?[\d.]+mm\})?\s*\\noindent\\hfill\{\\scriptsize \d+\}(?:\\hspace\{[\d.]+mm\})?\s*$', '', t.rstrip()); t = re.sub(r'\\par\\vfill\\hfill \d+\s*$', '', t.rstrip()); t = re.sub(r'^\s*%.*\n', '', t, flags=re.M); return c.scripts(t).strip()
def build(lang):
    if lang == 'la': F = [B / 'S13' / (x + '.tex') for x in S13] + [B / f'S06/{x}/p2_{x}.tex' for x in S6]
    else: F = [B / {'en': 'EN', 'zh': 'ZH'}[lang] / 'tables_part2' / f'{x}_{lang}.tex' for x in S6]
    P = sorted((q for f in F for q in split(f) if q[0] < 200), key=lambda q: q[0]); L = []; k = {'en': 1, 'la': 2, 'zh': 3}[lang]
    for n, W, lib, d, body in P:
        key = ''
        if n in TITLE: x = TITLE[n]; key = r'\TabKey{tf-%s}{%s}' % (x[0], c.pdfstr(x[k])) + '\n'
        L.append(key + r'\begin{NTab}{%d}{%dmm}{%s}{%s}' % (n, W, 'S' if lib else 'N', '0' * d) + '\n' + conv(body, n) + '\n' + r'\end{NTab}')
    (c.UP / f'tab-{lang}.tex').write_bytes(re.sub('(?<=\\S) »', '~»', re.sub('« (?=\\S)', '«~', '\n'.join(L) + '\n')).encode()); print('tables', lang, len(P), 'pages', P[0][0], '-', P[-1][0]); return [q[0] for q in P]
def rows():
    """how many entries stand on each of Nallino's pages of names, places and stars"""
    R = {}
    for f, k in (('chronology/p2_chronology', 'tab-chronology'), ('geography/p2_geography', 'tab-geography'), ('star_catalogue/p2_star_catalogue', 'tab-stars'), ('status_1211/p2_status_1211', 'tab-status1211')):
        for n, W, lib, d, p in split(B / 'S13' / (f + '.tex')):
            if n > 200: continue
            q = len([l for l in p.split('\n') if '&' in l and 'multicolumn' not in l and 'rotatebox' not in l and r'\centering' not in l[:14] and r'\textbf' not in l]); R.setdefault(k, []).append((n, q))
    return R
def alias(lang):
    """anchors of Nallino's pages 1-6, 33-54, 92, 144-186 at the same entries of the tables after the Arabic"""
    f = c.UP / f'zijtab-{lang}.tex'; t = f.read_text(encoding='utf-8'); R = rows(); out = []; done = 0
    for s in re.split(r'(?=\\TabHead\{)', t):
        m = re.match(r'\\TabHead\{([^}]*)\}', s); k = m and m.group(1)
        if k == 'tab-climes': s = re.sub(r'(\\TabHead\{[^}]*\}\{[^}]*\}\{[^}]*\})', lambda q: q.group(1) + r'\NalAt{92}', s, count=1); done += 1
        if k in R:
            at = {}; a = 0
            for n, q in R[k]: at[a] = n; a += q
            i = 0; o = []
            for x in re.split(r'(\\begin\{longtable\}.*?\\end\{longtable\})', s, flags=re.S):
                if not x.startswith(r'\begin{longtable}'): o.append(x); continue
                h, _, b = x.rpartition(r'\endhead'); z = re.split(r'(\\\\(?:\[[^\]]*\])?\s*)', b); w = []
                for y in z:
                    if '&' in y and 'multicolumn' not in y:
                        if i in at:
                            lead = re.match(r'(\*?\s*(?:\\(?:hline|midrule|toprule|addlinespace)\s*)*)', y); y = lead.group(1) + r'\NalAt{%d}' % at[i] + y[lead.end():]; done += 1
                        i += 1
                    w.append(y)
                o.append(h + r'\endhead' + ''.join(w))
            s = ''.join(o)
            if i < a: print('rows', lang, k, i, 'of', a)
        out.append(s)
    f.write_bytes(''.join(out).encode()); print('anchors of Nallino pages in the tables', lang, done)
