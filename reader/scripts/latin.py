"""latin.py : Nallino's Latin, transcribed line by line in S01-S05, S07 and S09, as running text for the reader.
Printed lines are joined to paragraphs, his notes set at their marks, the page and line numbers of the print put into the margins."""
import re, json, csv, collections, importlib.util, sys
from pathlib import Path
import common as c
B = Path(c.B); HERE = Path(c.HERE)
def mod(name, p):
    s = importlib.util.spec_from_file_location(name, B / p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
SRC = [('S02', 'S02/versio/build_versio.py'), ('S03', 'S03/versio/build_versio.py'), ('S04', 'S04/versio/build_versio.py'), ('S05', 'S05/versio/build_versio.py'),
       ('S07', 'S07/adnotationes/build_adnotationes.py'), ('S09g', 'S09/glossarium/build_glossarium.py'), ('S09i', 'S09/indices/build_indices.py')]
MODS = {k: mod(k, p) for k, p in SRC}
PAGES = {}                                      # PDF page -> (module, file)
for k, p in SRC:
    for f in sorted((B / p).parent.glob('pages/*.txt')): PAGES[int(f.stem[-4:])] = (MODS[k], f)
JS = {}
for d in ('S01/transcription/pages', 'S02/candidate_v009_print001-053/transcription/pages'):
    for f in sorted((B / d).glob('*.json')): JS[int(f.stem[-4:])] = f
IND = json.load(open(HERE / 'la_indents.json')); LNS = json.load(open(HERE / 'la_lines.json'))
SPECIAL = {'cols', 'colpad', 'hrow', 'row', 'rowrule', 'rowgap', 'rowsep', 'hrule', 'rule2', 'hspan', 'spanbrace', 'cellrule', 'brace', 'calc', 'calcrule', 'calcset', 'pos', 'posrule',
           'posbrace', 'figl', 'mcols', 'mcnext', 'mcend', 'chead', 'skip', 'raw'}
SOFT = {'vspace', 'fontsize', 'small', 'normal', 'baselines', 'numgap', 'lc', 'rulec', 'noterule'}
REPORT = collections.defaultdict(list)
def roman(n): return ''.join(a * (n // v) or '' for a, v in []) or _rom(n)
def _rom(n):
    o = ''
    for v, s in ((1000, 'M'), (900, 'CM'), (500, 'D'), (400, 'CD'), (100, 'C'), (90, 'XC'), (50, 'L'), (40, 'XL'), (10, 'X'), (9, 'IX'), (5, 'V'), (4, 'IV'), (1, 'I')):
        while n >= v: o += s; n -= v
    return o
# ---------------------------------------------------------------- the older pages: tags to the marks of the page files
def tags(t):
    def m2(m):
        x = m.group(1)
        if re.fullmatch(r"[\d°′″‴., \-–']+", x): return x.replace("''", '″').replace("'", '′')
        x = re.sub(r'\{\}\^(\d+)\\!/_\{?(\d+)\}?', r'\\tfrac{\1}{\2}', x); x = x.replace('°', r'^{\circ}').replace('′', "'").replace('″', "''")
        x = re.sub(r"\^\{\\circ\}(\\,)?(\d+)''", r"^{\\circ}\\,\2''", x); return '$' + x + '$'
    t = re.sub(r'<m>\s*</m>', '', t); t = re.sub(r'<m>(.*?)</m>', m2, t); t = re.sub(r'<display>(.*?)</display>', lambda m: '$' + m.group(1) + '$', t)
    t = re.sub(r'<ar>(.*?)</ar>', r'{ar:\1}', t); t = re.sub(r'<(?:n|sp)>(.*?)</(?:n|sp)>', r'{sp:\1}', t); t = re.sub(r'<sup>(.*?)</sup>', r'{sup:\1}', t); t = re.sub(r'<small>(.*?)</small>', r'{sm:\1}', t)
    t = re.sub(r'<b>(.*?)</b>', r'**\1**', t); t = re.sub(r'<sy>(.*?)</sy>', r'{syr:\1}', t); t = re.sub(r'</?gr>', '', t); t = t.replace('*', '\uE00A') if False else t
    return re.sub(r'<i>(.*?)</i>', lambda m: '*' + m.group(1).replace('*', '') + '*' if m.group(1).strip() else m.group(1), t)
ASTART = {}
def jpage(n):
    """a page kept as JSON, brought into the form that parse() of the builders gives, with the TeX of every line"""
    J = json.load(open(JS[n], encoding='utf-8')); r = {'pdf': n, 'pp': str(J.get('printed_page')), 'body': [], 'notes': [], 'mod': MODS['S03'], 'nonum': False, 'kind': J.get('kind')}
    pp = r['pp']; r['pp'] = pp if n >= 90 else _rom(n - 9)
    locs = {l: p for p, l in LNS.get(str(n), {}).get('loc', [])}; nums = {l: k for k, l in LNS.get(str(n), {}).get('num', [])}
    for a in J.get('margin_locators', []) or []:
        q = re.search(r'p\. (\d+)', a['text']); locs[a.get('line_anchor') or f"AB01-PDF{n:04d}-body-L{a['line']:03d}"] = q.group(1)
    figs = {f['start_line']: f['id'] for f in J.get('figures', []) or []}
    for s in J['sections']:
        role = s['role']; part = 'body' if role == 'body' else 'notes'
        if role == 'margins': continue
        op = []                                   # a mark that runs on over the line end is closed and opened again
        for l in s['lines']:
            if 'text' not in l or not l['text'].strip(): continue
            x = ''.join('<%s>' % o for o in op) + l['text']; op = []
            for m in re.finditer(r'<(/?)(i|n|ar|sp|b|sy|gr)>', x):
                if m.group(1): op.remove(m.group(2)) if m.group(2) in op else REPORT['closing mark'].append((l['id'], m.group(0)))
                else: op.append(m.group(2))
            l['text'] = x + ''.join('</%s>' % o for o in reversed(op))
        if op: REPORT['mark left open'].append((n, role, op))
        for i, l in enumerate(s['lines']):
            lid = l['id']; prev = s['lines'][i - 1] if i else None
            if 'tex' in l:
                x = l['tex']; num = l.get('source_line_no'); kind = 'line'
                if part == 'body' and num in figs: r['body'].append(('wrap', '.5 ' + figs[num], lid, None, None, None))
                m = re.fullmatch(r'\\CenterLine\{(.*)\}', x.strip()); par = x.startswith(r'\Indent')
                x = x.replace(r'\Indent ', '').replace(r'\Indent', ''); x = m.group(1) if m else x; x = re.sub(r'\{\\itshape ([^{}]*)\}', r'\\textit{\1}', x)
                r[part].append(('center' if m else 'line', x, lid, par, num if part == 'body' and num and num % 5 == 0 else None, locs.get(lid))); continue
            t = re.sub(r'<endfigure(?:left|right)/>', '', l['text'])
            if not t.strip() and l['text'].strip(): continue
            m = re.fullmatch(r'<center>(.*)</center>', t.strip())
            f = re.search(r'<figure(?:left|right)>(.*?)</figure', t)
            if f: r['body'].append(('wrap', '.5 ' + f.group(1), lid, None, None, None)); continue
            f = re.search(r'<table>(.*?)</table>', t)
            if f: r['body'].append(('oldtable', f.group(1), lid, None, nums.get(lid), locs.get(lid))); continue
            if not t.strip(): r[part].append(('gap', '', lid, None, None, None)); continue
            v = IND.get(lid); pt = prev.get('text', '') if prev else ''; pl = re.sub(r'<[^>]*>', '', t).strip()
            if v is not None and v > 100 and n in (113, 115, 127, 128):
                vs = [IND[q['id']] for q in s['lines'] if IND.get(q['id']) and abs(IND[q['id']] - v) < 45]; v -= min(vs)
            par = v is not None and (17 <= v < 30 or 12 <= v < 17 and not pl.startswith('«') and (pl[:1].isupper() or pl[:1] == '—') and re.search(r'[.»:)\]]$', re.sub(r'<[^>]*>', '', pt).strip()) is not None)
            if n <= 93 and n >= 90 and part == 'body': par = re.match(r'[IVXL]+\. ', pl) is not None or n > 90 and par or pl.startswith('Summa rerum')
            if 90 <= n <= 142 and part == 'body' and par and pl[:1].islower() and not re.match(r'[a-z]\)', pl): par = False
            if 94 <= n <= 142 and part == 'body' and par and pt and not re.search(r'<(?:center|figure|table|endfigure)', pt) and not re.search(r'[.:;»)?!\]—]$', re.sub(r'<[^>]*>', '', pt).strip()): par = False; REPORT['no paragraph'].append((lid[8:], re.sub(r'<[^>]*>', '', pt)[-24:], pl[:20]))
            if n < 90 and part == 'body':
                s0 = ASTART.get(lid)
                par = ('+' if s0 == 'e' else bool(s0)) if n >= 74 else '+' if n in (72, 73) and s0 and (v is None or v < 8) else (par and not pl.startswith('«')) or bool(s0)
            if part == 'notes': q = re.match(r'\((\d+)\) ', pl); par = q is not None and int(q.group(1)) < 40 or not q and par
            ce = m is not None or n < 90 and part == 'body' and v is not None and v > 30 and re.match(r'(?:§ \d|[a-z]\) |PRAEF|ADDENDA|⁂)', pl) is not None
            ce = ce or re.fullmatch(r'(?:<m>.*?</m>|<gr>.*?</gr>|\s|\(\d+\)|[.,;:«»])+', t) is not None and '=' in t
            r[part].append(('center' if ce else 'line', r['mod'].markup(tags(m.group(1) if m else t)), lid, par, nums.get(lid) if part == 'body' else None, locs.get(lid)))
    return r
def tpage(n):
    M, f = PAGES[n]; q = M.parse(f); r = {'pdf': n, 'pp': str(q['pp']).strip('[]'), 'body': [], 'notes': [], 'mod': M, 'nonum': q.get('nonum', False), 'blank': q.get('blank', False), 'kind': None}
    for part, roles in (('body', ('body',)), ('notes', ('notes', 'notes_left', 'notes_right')), ('cols', ('col_left', 'col_right'))):
        k = 0; out = r.setdefault(part, [])
        for ro in roles:
            k = 0; cnt = 0
            for it in q.get(ro, []):
                kind, text = it[0], it[1]
                if kind == 'lineno': k = int(text) - 1; continue
                if kind == 'numgap': k = int(text); continue
                if kind in SOFT or kind in SPECIAL and kind not in ('calc', 'row', 'chead', 'pos', 'hrow', 'hspan') or kind in ('wrap', 'wrapr', 'endwrap', 'figc', 'rule', 'rulel', 'innotes'):
                    out.append((kind, text, None, None, None, None)); continue
                cnt += 1; k += 1; lid = f'AB01-PDF{n:04d}-{ro}-L{cnt:03d}'; loc = None; nonum = False
                if kind in ('line', 'center', 'title', 'at'):
                    m = re.search(r' ?\{loc:([^}]*)\}', text)
                    if m: loc = re.search(r'\d+', m.group(1)); loc = {218: '194', 237: '223'}.get(n) if n in (218, 237) and (not loc or loc.group(0) == '191') else loc and loc.group(0); text = text[:m.start()] + text[m.end():]   # both after Nallino's Addenda, p. LXXII
                    if '{nonum}' in text: nonum = True; text = text.replace(' {nonum}', '').replace('{nonum}', '')
                num = k if ro == 'body' and not q.get('nonum') and k % 5 == 0 and not nonum else None; par = None; hang = None
                if kind == 'line':
                    if text.startswith('>^ '): out.append(('line', M.markup(text[3:]), lid, '>^', num, loc, it[1])); continue
                    m = re.match(r'(\^\^|\^\+|\^|>|\+\+|\+) ' if M in (MODS['S09g'], MODS['S09i']) else r'(\^\^|\^\+|\^|>) ', text)
                    if m: text = text[m.end():]; par = m.group(1) if m.group(1) not in ('>',) else None; hang = m.group(1) == '>'
                    out.append(('hang' if hang else 'line', M.markup(text), lid, par, num, loc, it[1]))
                elif kind in ('center', 'title'): out.append((kind, M.markup(text), lid, None, num, loc, it[1]))
                else: out.append((kind, text, lid, None, num, loc))
    return r
def load(n): return jpage(n) if n in JS else tpage(n) if n in PAGES else None
# ---------------------------------------------------------------- joining lines
ART = {'al', 'as', 'aš', 'ash', 'ar', 'an', 'at', 'az', 'ad', 'aḍ', 'aṣ', 'aṭ', 'aẓ', 'adh', 'ath', 'ul', 'ur', 'ud', 'us', 'el', 'ed', 'et', 'er', 'es', 'wa', 'bi', 'li', 'fī', 'abū', 'aḏ', 'aṯ', 'il', 'in', 'l'}
W = r"A-Za-zÀ-ɏḀ-ỿʿʾ’‘\u0300-\u036f"
def plain(t):
    t = re.sub(r'\\hypertarget\{[^}]*\}\{\}', '', t); t = re.sub(r'\\(?:fontsize)\{[^}]*\}\{[^}]*\}', '', t); t = re.sub(r'\\[A-Za-z]+\*?', '', t); return re.sub(r'[{}$\\]', '', t).replace('~', ' ')
LEX = collections.Counter()
def learn(items):
    for it in items:
        if it[0] in ('line', 'hang', 'center'):
            for w in re.findall(f'[{W}]+(?:[-–][{W}]+)*', plain(it[1]))[1:-1]: LEX[w.lower()] += 1
HY = collections.OrderedDict(); JOIN = {'andromedae', 'asseclis', 'attigerint', 'altertumskunde', 'illic', 'archo', 'alkalçàdì', 'addendam', 'albategnj', 'libere', 'liberis', 'alveari', 'alchoarism', 'arzila', 'addiscas', 'armenische'}
def joinl(a, b, mark=''):
    """line b after text a; mark = the marginal numbers that belong to the beginning of b"""
    a = a.rstrip(); b = b.lstrip(); mm = re.search(r'((?:\\(?:Ln|Nal|NalOnly|Ar)\{[^}]*\}\s*)+)$', a)
    if mm and re.search(r'[-–]\}*$', a[:mm.start()].rstrip()): mark = mm.group(1).strip() + mark; a = a[:mm.start()].rstrip()
    gr = re.search(r'\\textgreek\{([^{}]*)-\}$', a)
    if gr and re.match(r'\\textgreek\{[α-ωἀ-῾]', b):
        k = c.close(b, len(r'\textgreek')); return a[:-2] + b[len(r'\textgreek{'):k] + mark + b[k:]
    m = re.search(f'([{W}]+(?:[-–][{W}]+)*|\\d)([-–—])((?:\\}}|\\\\/)*)$', a)
    def after(b):                                # the marks go behind the word that begins b
        if not mark: return b
        d, i = 0, 0
        while i < len(b):
            ch = b[i]
            if ch == '\\' and i + 1 < len(b) and not b[i + 1].isalpha(): i += 2; continue
            if ch in '{$' and (ch == '{' or d == 0): d += 1
            elif ch in '}$': d -= 1
            elif ch == ' ' and d == 0: return b[:i] + mark + b[i:]
            i += 1
        return b + mark
    if m and m.group(2) in '-–':
        w1, h, cl = m.groups(); pb = plain(b); w2 = re.match(f'[{W}]+(?:[-–][{W}]+)*', pb); w2 = w2.group(0) if w2 else ''
        head = a[:m.start(2)]; last = re.split('[-–]', w1)[-1].lower()
        if (w1 + w2).lower() in JOIN: keep = False; why = 'list'
        elif (w1, w2) == ('Arabica', 'orientali'): keep = True; why = 'list'
        elif w1.isdigit() or not w2: keep = True; why = 'no word'
        elif last in ART and (len(w1) <= 4 or '-' in w1) and (not w2[:1].islower() or LEX[(w1 + w2).lower()] == 0 and last not in ('in', 'es', 'et', 'er', 'ed')): keep = True; why = 'article'
        else:
            jo, hy = LEX[(w1 + w2).lower()], LEX[(w1 + '-' + w2).lower()]
            keep = hy > 0 and jo == 0 or w2[:1].isupper() and jo == 0; why = 'lexicon' if jo or hy else 'unknown'
        if h == '–' and why in ('no word',) and not w1.isdigit(): return a + ' ' + mark + b
        HY[(w1, h, w2)] = (keep, why); mid = h if keep else ''
        if cl:                                   # the same macro goes on in the next line
            o = re.match(r'((?:\\(?:textit|textbf|Name|textsc)\{)+)', b); n = cl.count('}')
            if o and o.group(1).count('{') == n: return head + mid + after(b[o.end():])
        return head + mid + cl + after(b)
    if a.endswith('—') and b[:1].isdigit() and re.search(r'\d—$', a): return a + after(b)
    m = re.search(r'\\(ArabicRun|textsyriac|texthebrew)\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}$', a)
    if m and b.startswith('\\' + m.group(1) + '{'): j = c.close(b, len(m.group(1)) + 1); return a[:-1] + ' ' + b[len(m.group(1)) + 2:j - 1] + '}' + (mark and mark) + b[j:]
    return a + ' ' + mark + b
class Text:
    """a run of paragraphs and blocks: out = [(kind, TeX, first line)]"""
    def __init__(s, where): s.out = []; s.cur = None; s.q = 0; s.where = where; s.hang = False; s.first = None; s.style = 'p'
    def marks(s, num, loc, page): return (r'\Nal{%s}' % page if page else '') + (r'\Ar{%s}' % loc if loc else '') + (r'\Ln{%s}' % num if num else '')
    def end(s):
        if s.cur is not None:
            s.out.append((s.style, s.cur, s.first)); t = plain(s.cur)
            if s.q: REPORT['open quotation'].append((s.first, s.q, t[-40:]))
        s.cur = None
    def line(s, t, par, lid, mark='', style=None):
        qb = t.count('«') - t.count('»')
        if par or s.cur is None:
            q0 = s.q; s.end(); s.style = style or ('p' if par else 'c'); s.first = lid; s.cur = mark + t
            if plain(t).lstrip().startswith('«') and q0 == 1: s.q = q0 + qb - 1; REPORT['quotation goes on in a new paragraph'].append((lid, plain(t)[:40]))
            else: s.q = qb
            s.q = max(s.q, 0); return
        m = re.match(r'((?:\\(?:textit|textbf|Name)\{)*)« ?', t)
        if m and s.q > 0: t = m.group(1) + t[m.end():]; qb -= 1; REPORT['running guillemet'].append(lid)
        s.cur = joinl(s.cur, t, mark); s.q = max(0, s.q + qb)
    def block(s, tex, lid, kind='b'): s.end(); s.out.append((kind, tex, lid))
# ---------------------------------------------------------------- formulas and placed lines
def est(t):
    """a rough width in mm (type of 11.1 pt)"""
    if t.startswith('$') and t.endswith('$'):
        x = t; f = lambda m: max(m.group(1), m.group(2), key=len)
        for _ in range(4): x = re.sub(r'\\[dt]?frac\{([^{}]*)\}\{([^{}]*)\}', f, x); x = re.sub(r'\\(?:text|mathrm|mathit|operatorname|sqrt|overline|left|right)\{([^{}]*)\}', r'\1', x)
        return 2.0 * len(re.sub(r'\\[A-Za-z]+|[{}$ ^_]', '', x)) + 1.2 * x.count('=')
    return 1.85 * len(plain(re.sub(r'\{\w+:', '', t)))
def at_line(M, src):
    P = []
    for it in src.split(' | '):
        m = re.match(r'([\d.]+)([>^]?):(.*)$', it.strip()); x = float(m.group(1)); t = m.group(3).strip(); w = est(t); P.append([x - (w if m.group(2) == '>' else w / 2 if m.group(2) == '^' else 0), w, t])
    form = lambda t: t.startswith('$') and re.search(r'\$[ ,;.]*$', t)
    txt = lambda t: not form(t) and len(re.findall(f'[{W}]{{2,}}', re.sub(r'\$[^$]*\$', ' ', plain(re.sub(r'\{\w+:', '', t))))) >= 3
    if len(P) == 1:
        if txt(P[0][2]) and '=' not in P[0][2] and P[0][0] < 12: return ('hang' if 7.3 < P[0][0] < 7.45 else 'text', M.markup(P[0][2]), 4 < P[0][0] < 9.5)
        return ('disp', '', [M.markup(P[0][2])])
    gaps = [P[i + 1][0] - P[i][0] - P[i][1] for i in range(len(P) - 1)]; first = re.sub(r'[*{}]', '', P[0][2]).strip()
    if 7.3 < P[0][0] < 7.45: return ('hang', M.markup(P[0][2]) + r'\EndVal{' + ' '.join(M.markup(p[2]) for p in P[1:]) + '}', False)
    lab = ''
    if P[0][0] < 9 and (re.fullmatch(r'\(?[α-ωϑa-z]\)?[.)]?', first) or len(P) == 2 and re.fullmatch(r"(?:Sed|sed|At|at|vel|unde|ergo|et|seu|id est|ubi|quia|Hinc|hinc|sive|nempe|scilicet)", first) and form(P[1][2])): lab = M.markup(P[0][2]); P = P[1:]; gaps = gaps[1:]
    elif P[0][2] == '$=$': pass
    elif max(gaps) < 9 and P[0][0] < 9.5 and any(txt(p[2]) or not form(p[2]) and len(p[2]) > 4 for p in P): return ('text', ' '.join(M.markup(p[2]) for p in P), 4 < P[0][0] < 9.5)
    elif not form(P[0][2]) and P[0][0] < 9 and est(P[0][2]) < 60 and '=' not in P[0][2]: lab = M.markup(P[0][2]); P = P[1:]; gaps = gaps[1:]
    parts = [M.markup(P[0][2])]
    for g, q in zip(gaps, P[1:]):
        if g < 7: parts[-1] += ' ' + M.markup(q[2])
        else: parts.append(M.markup(q[2]))
    return ('disp', lab, parts)
def disp(lab, parts):
    x = r'\qquad '.join(parts); x = x.replace(r'\frac', r'\dfrac').replace(r'\ddfrac', r'\dfrac').replace(r'\tdfrac', r'\tfrac')
    return r'\LDisp{%s}{%s}' % (lab, x)
def inline(t):
    """a figure or other input, written out"""
    def r(m):
        n = m.group(1).split('/')[-1]; n = n[:-4] if n.endswith('.tex') else n
        for d in (HERE / 'lafigs', B / 'S02/versio/figures', B / 'S03/versio/figures', B / 'S04/versio/figures', B / 'S05/versio/figures', B / 'S07/adnotationes/figures', B / 'S09/glossarium/figures', B / 'S09/indices/figures'):
            p = d / (n + '.tex')
            if p.exists() and n == 'AB01-PDF0409-F01': import armilla; return armilla.figure('\n'.join(l for l in p.read_text(encoding='utf-8').split('\n') if not l.lstrip().startswith('%'))).strip().rstrip('%').rstrip()
            if p.exists(): return '\n'.join(l for l in p.read_text(encoding='utf-8').split('\n') if not l.lstrip().startswith('%')).strip().rstrip('%').rstrip()
        REPORT['no figure'].append(n); return ''
    return re.sub(r'\\addfontfeatures\{[^}]*\}', '', re.sub(r'\\input\{([^}]*)\}', r, t))
def oldtable(n):
    t = (B / 'S02/candidate_v009_print001-053/tex/tables' / (n + '.tex')).read_text(encoding='utf-8'); t = re.sub(r'\\hypertarget\{[^}]*\}\{\}', '', t)
    i = t.index('{\\fontsize'); j = t.index('\\end{center}'); return re.sub(r'\\sourceglyph\{[^}]*\}', '12', t[i:j].strip())
def extent(M, items):
    L, R = 188., 0.
    for k, t in items:
        if k == 'cols': M.set_cols(t); a = M.COLS['indent']; b = a + sum(M.sep_width(x) if x in M.SEPS else x[0] for x in M.COLS['cols'])
        elif k in ('pos', 'at'):
            a, b = 188., 0.
            for q in t.split(' | '):
                m = re.match(r'([\d.]+)([>^_]*):(.*)$', q.strip())
                if not m: return 0, 188
                x, w = float(m.group(1)), 1.12 * est(m.group(3).strip()); x0 = x - (w if '>' in m.group(2) else w / 2 if '^' in m.group(2) else 0); a = min(a, x0); b = max(b, x0 + w)
        elif k == 'raw' and t.startswith(r'\CenterLine{'): w = 1.1 * est(t); a, b = 94 - w / 2, 94 + w / 2
        elif k == 'posrule': v = [float(x) for x in re.findall(r'[\d.]+', t)]; a, b = min(v), max(v)
        elif k in SOFT or k in ('row', 'hrow', 'rowrule', 'rowgap', 'rowsep', 'hrule', 'rule2', 'hspan', 'spanbrace', 'cellrule', 'brace', 'colpad', 'skip', 'posbrace'): continue
        else: return 0, 188
        L = min(L, a); R = max(R, b)
    return (max(0, L - 2), min(188, R + 2)) if R > L else (0, 188)
def special(M, items, prefix, role):
    out, _ = M.section([(k, t) for k, t in items], prefix, role, False); t = re.sub(r'\\fontsize\{([\d.]+)\}', lambda m: r'\fontsize{%.4g}' % (float(m.group(1)) * .92), '\n'.join(out)); t = re.sub(r'\\hypertarget\{[^}]*\}\{\}', '', t); t = re.sub(r'\\DLine' + r'\{[^}]*\}' * (2 if M in (MODS['S07'], MODS['S09g'], MODS['S09i']) else 3), r'\\DL', t)
    return inline(t)
def attable(M, rows):
    """lines whose pieces stand in the same columns, as a small table"""
    R = [[re.match(r'([\d.]+)([>^]?):(.*)$', q.strip()).groups() for q in s.split(' | ')] for s in rows]; xs = sorted({float(x) for w in R for x, _, _ in w}); al = {}
    for w in R:
        for x, a, _ in w: al.setdefault(float(x), {'': 'l', '>': 'r', '^': 'c'}[a])
    L = []
    for w in R: d = {float(x): M.markup(q.strip()) for x, _, q in w}; L.append(' & '.join(d.get(x, '') for x in xs) + r' \\')
    return r'\LTab{%s}{%s}' % ('@{}' + '@{\\hskip .75em}'.join(al[x] for x in xs) + '@{}', '\n'.join(L))
AL = list(csv.DictReader(open(B / 'EN/nallino/alignment.tsv', encoding='utf-8'), delimiter='\t')); HL = {}; UNIT = {}
def lids(rng):
    if not rng.strip(): return []
    out = []
    for g in rng.split(' + '):
        a, b = (g.split('..') + [g])[:2]; s = a.rsplit('-L', 1)[0]
        if not a[-3:].isdigit() or not b[-3:].isdigit(): out += [a, b]; continue
        out += [f'{s}-L{k:03d}' for k in range(int(a[-3:]), int(b[-3:]) + 1)] if b.rsplit('-L', 1)[0] == s else [a, b]
    return out
for _r in AL:
    if _r['unit'][0] == 'P' and _r['kind'] in 'pe' and lids(_r['lines']): ASTART[lids(_r['lines'])[0]] = _r['kind']
    if _r['kind'] in ('h', 'part'):
        for _l in lids(_r['lines']): HL[_l] = _r['block']
for _u in csv.DictReader(open(B / 'EN/nallino/units.tsv', encoding='utf-8'), delimiter='\t'): UNIT.setdefault(_u['lines'].split('..')[0].split(' + ')[0], _u['unit'])
VALS = []
def flow(items, T, M, page, first_mark='', role='body', prefix='X'):
    """the items of one page (body or notes) into the text T"""
    group = []; carry = {}; big = False; pend = first_mark; figs = []
    def flush():
        nonlocal group
        while group and group[-1][0] in SOFT: group.pop()
        if any(k not in SOFT for k, _ in group):
            pre = [(k, carry[k]) for k in ('cols', 'colpad', 'rowsep') if k in carry and not any(g[0] == k for g in group)]
            a_, b_ = extent(M, pre + group); T.block(r'\begin{LBlock}{%.1fmm}{%.1fmm}' % (a_, 188 - b_) + '\n' + special(M, pre + group, prefix, role) + '\n' + r'\end{LBlock}', None)
            for k, t in group:
                if k in ('cols', 'colpad', 'rowsep'): carry[k] = t
        group = []
    i = 0; ar = []
    while i < len(items):
        kind, t, lid, par, num, loc = items[i][:6]; i += 1; mk = pend + T.marks(num, loc, None)
        if kind == 'mcols':
            flush(); g = [('mcols', t)]
            while items[i][0] != 'mcend': x = items[i]; g.append(('line' if x[0] == 'hang' else x[0], x[6] if len(x) > 6 else x[1])); i += 1
            i += 1; group = g + [('mcend', '')]; flush(); continue
        if kind != 'ar' and ar: T.block(r'\LArab{' + ' '.join(ar) + '}', lid); ar = []
        vm = re.match(r'(\d{1,2}(?:\.\d+)?):([^|]*)((?: \| 1\d\d(?:\.\d+)?[>^]?:[^|]+)+)$', t) if kind == 'pos' else None; vw = vm and len(re.findall(f'[{W}]{{3,}}', plain(re.sub(r'\{\w+:', '', vm.group(2)))))
        if vm and not (float(vm.group(1)) in (0, 7.43, 7.47) or float(vm.group(1)) < 45 and T.cur and vw and VALS and VALS[-1][:12] == lid[:12] or float(vm.group(1)) < 45 and T.cur and vw and VALS and int(lid[8:12]) - int(VALS[-1][8:12]) == 1): vm = None
        if vm and (vw >= 3 or T.cur and vw and float(vm.group(1)) > 0 or T.cur and re.search(r'[-,]\}*$', T.cur)) and not any(g[0] in ('cols', 'mcols', 'row') for g in group):
            flush(); VALS.append(lid); T.line(M.markup(vm.group(2).strip()) + r'\EndVal{' + ' '.join(M.markup(re.sub(r'[~ ]+(?=[°′″‴])', '', x.split(':', 1)[1].strip())) for x in vm.group(3).split(' | ')[1:]) + '}', vm.group(1) == '0' or T.cur is None, lid, mk, 'h'); T.end(); T.hang = False; pend = ''; continue
        if kind == 'row' and T.cur and re.search(r'[-–]$', T.cur.rstrip()) and re.match(r'[a-z]+ \|', t): T.line(t.split(' |')[0], False, lid, mk); t = t[t.index(' |'):]; mk = pend = ''
        if kind in SPECIAL:
            if group and group[0][0] == 'at': T.block(attable(M, [g[1] for g in group if g[0] == 'at']), lid); group = []
            mk = pend + T.marks(None, loc, None)
            if mk: T.block(r'\LMark{' + mk + '}', lid, 'm'); pend = ''
            group.append((kind, t)); continue
        if kind in SOFT:
            if kind == 'fontsize' and not group and role == 'body': big = float(t.split()[0]) > 13
            if kind in ('normal', 'small'): big = False
            if group and group[0][0] != 'at': group.append((kind, t))
            continue
        if big and kind in ('line', 'center', 'title', 'at'):
            flush(); a = at_line(M, t) if kind == 'at' else None; T.block(mk + (a[1] if a and a[0] == 'text' else disp(a[1], a[2]) if a else t), lid, 'H'); pend = ''; continue
        if group and kind in ('center',) and any(k in ('cols', 'mcols') for k, _ in group) and i < len(items) and any(x[0] in SPECIAL for x in items[i:i + 3]): group.append((kind, None)); group[-1] = ('raw', r'\CenterLine{' + t + '}'); continue
        if kind == 'at' and t.count(' | ') > 1:     # lines whose pieces stand in the same columns: kept as printed
            xs = lambda s: [q.split(':')[0] for q in s.split(' | ')][:3]; near = [x[1] for x in items[max(0, i - 3):i + 2] if x[0] == 'at' and x[1] is not t]
            if any(xs(x) == xs(t) for x in near if x.count(' | ') > 1) and not re.match(r'0(\.0+)?:', t):
                if group and group[-1][0] != 'at': flush()
                group.append((kind, t)); continue
        if group and group[0][0] == 'at': T.block(attable(M, [g[1] for g in group if g[0] == 'at']), lid); group = []
        if kind in ('line', 'center', 'title', 'hang') and lid in HL and role == 'body' and int(lid[8:12]) not in range(90, 417):
            flush()
            if T.cur is None and T.out and T.out[-1][0] == 'H' and HL.get(T.out[-1][2]) == HL[lid]: k_, t_, l_ = T.out[-1]; T.out[-1] = (k_, joinl(t_, t, mk), l_)
            else: T.block(mk + t, lid, 'H')
            pend = ''; T.hang = False; continue
        flush()
        m = re.match(r'[\d.]+\^:(\{bi:[a-z]\}\) .*)$', t) if kind == 'at' else None
        if m: kind = 'center'; t = M.markup(m.group(1))
        n_ = int(lid[8:12]) if role == 'body' and lid else 0
        if 733 <= n_ <= 735:      # Part II, pp. 284-286: what each source says of a red star, one paragraph to a source; the further lines stand at 7.6 mm
            m = re.match(r'7\.6:(.*)$', t) if kind == 'at' else None
            if m and re.match(r'\*\w+\*, [α-ω] ', m.group(1)): T.block((mk and r'\LMark{' + mk + '}') + r'\LStarHead{' + M.markup(m.group(1)) + '}', lid); T.star = True; pend = ''; continue
            if m: T.line(M.markup(m.group(1)), False, lid, mk); pend = ''; continue
            if kind == 'line' and par: T.star = False
            if kind == 'line' and T.__dict__.get('star'): T.line(t, True, lid, mk, 'h'); pend = ''; continue
        if n_ == 743 and kind == 'at' and re.match(r'(?:0:nr\.|7\.5:)', t): T.line(' '.join(M.markup(x.split(':', 1)[1].strip()) for x in t.split(' | ')), t[0] == '0', lid, mk, 'h'); pend = ''; continue      # p. 294: one paragraph to a star
        if kind in ('line', 'hang'):
            if kind == 'hang': T.line(t, False, lid, mk)
            else:
                nxt = next((x for x in items[i:] if x[0] not in SOFT), None); hp = nxt is not None and (nxt[0] == 'hang' or nxt[0] == 'at' and re.match(r'7\.4\d?:', nxt[1]) is not None)
                new = bool(par) or (hp and T.cur is not None and (T.hang or re.search(r'[.:;»)]$', plain(T.cur).strip()))) or (T.hang and not hp and T.cur is not None)
                if par == '>^': T.line(t, True, lid, mk, 'i'); T.hang = True; pend = ''; continue
                if par in ('+', '++'): T.line(t, True, lid, mk, 'e'); T.hang = True; pend = ''; continue
                T.line(t, new, lid, mk, 'h' if hp and not par else None if par != '^^' else 'pp'); T.hang = hp or (T.hang and new and not par)
            if kind == 'line' and par: T.hang = False
            pend = ''
        elif kind == 'at':
            a = at_line(M, t)
            if a[0] == 'hang':
                if T.cur is not None and not T.hang: T.style = 'h'
                T.hang = True; T.line(a[1], False, lid, mk); pend = ''; continue
            if a[0] == 'text': T.line(a[1], a[2], lid, mk); pend = ''
            else: T.block(disp(a[1], a[2]), lid, 'd'); pend = mk
        elif kind in ('center', 'title'):
            pl = plain(t).strip()
            if re.match(r'\$.*\$', t.strip()) and len(re.findall(f'[{W}]{{4,}}', re.sub(r'\$[^$]*\$', '', t))) < 3: T.block(disp('', [t]), lid, 'd'); pend = mk
            else: T.block((mk + t) if mk else t, lid, 'H' if kind == 'title' or re.match(r'(?:CAPUT|Caput|A[dD] ?(?:CAPUT|caput)|[A-H]\.$|PRAEF|ADNOT|ADDENDA|§ \d)', pl) else 'C'); pend = ''
        elif kind in ('wrap', 'wrapr'):
            f = t.split()[1]; T.fig = (f, len(T.out), T.cur is not None and len(plain(T.cur)) or 0); T.pending = T.__dict__.setdefault('pending', [])
            tex = r'\LFig{' + inline(r'\input{%s}' % f) + '}'
            if T.cur is None: T.out.append(('f', tex, lid))
            elif len(plain(T.cur)) < 900: T.out.append(('f', tex, lid))
            else: T.pending.append(tex)
        elif kind == 'endwrap': pass
        elif kind == 'innotes': T.block(r'\LRule', lid, 'r')
        elif kind == 'figc': T.block(r'\LFig{' + inline(r'\input{%s}' % t.strip()) + '}', lid, 'f')
        elif kind in ('rule', 'rulel'): T.block(r'\LRule', lid, 'r')
        elif kind == 'ar': ar.append(re.sub(r'\{sup:([^}]*)\}', r'\\LR{\\textsuperscript{\1}}', re.sub(r'^(?:R=[\d.]+ |END )', '', t)))
        elif kind == 'verse': h = [x.strip() for x in t.split('|')]; T.block(r'\LVerse{\ArabicRun{%s}}{\ArabicRun{%s}}' % (h[0], h[1]), lid)
        elif kind == 'oldtable': T.block((mk and r'\LMark{' + mk + '}') + r'\LOldTable{' + oldtable(t) + '}', lid); pend = ''
        elif kind == 'gap': T.end()
        else: REPORT['unknown kind'].append((page, kind, t[:40]))
        if T.__dict__.get('pending') and (T.cur is None or kind == 'line' and par): T.out[len(T.out):] = [('f', x, None) for x in T.pending]; T.pending = []
    if ar: T.block(r'\LArab{' + ' '.join(ar) + '}', None)
    if group and group[0][0] == 'at': T.block(attable(M, [g[1] for g in group if g[0] == 'at']), None); group = []
    flush(); return pend
# ---------------------------------------------------------------- notes
MARK = r'\((\d+|\*+)\)'
def notes_of(r):
    """the notes of one page: {number: TeX}, and what goes on from the page before"""
    N = collections.OrderedDict(); seg = [('', [])]
    for it in r['notes']:
        lastk = seg[-1][0]
        m = re.match(r'((?:\{\\fontsize\{[^}]*\}\{[^}]*\}\\selectfont )?)' + MARK + r'(?:\} ?| )', it[1]) if it[0] in ('line', 'at') and (it[3] or it[0] == 'at' or r['pdf'] in JS) else None
        if it[0] == 'at':
            m = re.match(r'[\d.]+:' + MARK + r'(?: \| | )', it[1])
            if m: seg.append((m.group(1), [(it[0], '0:' + it[1][m.end():] if not re.match(r'[\d.]+[>^]?:', it[1][m.end():]) else it[1][m.end():], it[2], True, None, None)])); continue
        elif m and m.group(2).isdigit() and int(m.group(2)) > 36: pass   # p. 125 of Part I has 36 notes; a line that begins with a larger number goes on with the note
        elif m: seg.append((m.group(2), [(it[0], it[1][m.end():], it[2], True, None, None)])); continue
        seg[-1][1].append(it)
    for k, its in seg:
        if not its: continue
        T = Text('note'); T.q = 0; flow(its, T, r['mod'], r['pp'], role='notes', prefix=f"AB01-PDF{r['pdf']:04d}"); T.end(); N[k] = render(T.out, True)
    return N
def ar_marks(t):
    """a note mark inside a phrase that runs from right to left stays there; the text of the note follows the phrase"""
    out, i = [], 0
    for m in re.finditer(r'\\(ArabicRun|textsyriac|texthebrew)\{', t):
        if m.start() < i: continue
        k = c.close(t, m.end() - 1); x = t[m.start():k]; ks = re.findall('\uE010([^\uE011]*)\uE011', x)
        if ks: out.append(t[i:m.start()] + re.sub(' ?\uE010([^\uE011]*)\uE011', lambda q: r'\textlatin{\PrMark{%s}}' % q.group(1).split('.')[1], x) + ''.join('\uE012%s\uE013' % q for q in ks)); i = k
    return ''.join(out) + t[i:]
def render(out, note=False):
    L = []
    for i, (k, t, lid) in enumerate(out):
        if k in ('p', 'pp', 'c', 'h', 'i', 'e', 'C', 'H', 'U') and '\uE010' in t: t = ar_marks(t)
        if k == 'p' or k == 'pp': L.append(('' if i == 0 and note else '\n\n') + t)
        elif k == 'c': L.append(('' if i == 0 and note else '\n\n' + (r'\noindent ' if i else '')) + t)
        elif k == 'h': L.append('\n\n' + r'\LHang ' + t)
        elif k == 'i': L.append('\n\n' + r'\LIn ' + t)
        elif k == 'e': L.append('\n\n' + r'\LEnt ' + t)
        elif k == 'C': L.append('\n' + r'\LCenter{' + t + '}')
        elif k == 'H': L.append('\n' + r'\LHead{' + t + '}')
        else:                                     # inside a box a note leaves only its mark; the text of the note follows the box
            ks = re.findall('\uE010([^\uE011]*)\uE011', t); L.append('\n' + re.sub('\uE010([^\uE011]*)\uE011', lambda m: r'\PrMark{%s}' % m.group(1).split('.')[1], t) + ''.join('\uE012%s\uE013' % x for x in ks))
    return ''.join(L)
FORCE = {(258, '5'): ('Taprobanam | 63.41>:59', '')}
def attach(body, notes, pp, pdf):
    """the marks (1), (2) ... of a page, in their order, become notes"""
    want = [k for k in notes if k]; pos = 0; miss = []
    for (n, k), (a, b) in FORCE.items():          # a note without a mark in the print: at the place it speaks of
        if n == pdf and k in want:
            j = next(j for j, it in enumerate(body) if it[1] and a in it[1]); it = body[j]; body[j] = (it[0], it[1].replace(a, a + '\uE010%d.%s\uE011' % (n, k) + b, 1)) + tuple(it[2:]); want.remove(k)
    for k in want:
        found = None
        for j in range(pos, len(body)):
            it = body[j]
            if it[0] in ('vspace', 'fontsize') or it[1] is None: continue
            for m in re.finditer(r'(?:\\textit\{\(%s\)\}|\{\\fontsize\{[^}]*\}\{[^}]*\}\\selectfont \(%s\)\}|\(%s\))' % ((re.escape(k),) * 3), it[1]):
                if it[0] == 'at' and False: continue
                found = (j, m); break
            if found: break
        if not found and k.isdigit():             # the print repeats the number before or gives the number after: taken by the order
            occ = [(j, m) for j, it in enumerate(body) if it[1] and it[0] not in ('vspace', 'fontsize') for m in re.finditer(r'\((\d+)\)', it[1])]
            for q in (str(int(k) - 1), str(int(k) + 1)):
                O = [x for x in occ if x[1].group(1) == q and x[0] >= pos]
                if q == str(int(k) + 1): O = O[:1] if len(O) > 1 else []
                if O and not found: found = O[0]; notes[k] = r'\Sic{(%s)}' % q + notes[k]; REPORT['mark misprinted'].append((pp, k, q))
        if not found: miss.append(k); continue
        j, m = found; it = body[j]; body[j] = (it[0], re.sub(r'\\$', '', it[1][:m.start()].rstrip(' ')) + '\uE010' + f'{pdf}.{k}' + '\uE011' + it[1][m.end():]) + tuple(it[2:]); pos = j
    if miss: REPORT['mark not found'].append((pp, miss))
UN = re.compile(r'(CAPUT ([IVXL]+)\.|([A-H])\.)$')
VAL = dict(I=1, V=5, X=10, L=50)
def number(s): v = [VAL[x] for x in s]; return sum(-x if i + 1 < len(v) and v[i + 1] > x else x for i, x in enumerate(v))
MK = r'(?:\\(?:Nal|Ar|Ln)\{[^{}]*\})'
def bare(t): return re.sub(r'\s+', ' ', plain(re.sub('\uE010[^\uE011]*\uE011', '', re.sub(MK, '', t)))).strip()
def small_caps(t): return t
def heads(out):
    """the heads of the chapters with their titles"""
    R = []; i = 0
    while i < len(out):
        k, t, lid = out[i]; m = UN.match(bare(t)) if k in 'HC' else None
        if not m: R.append(out[i]); i += 1; continue
        ti = ''; j = i + 1
        while j < len(out) and out[j][0] in ('H', 'C') and not UN.match(bare(out[j][1])) and (out[j][0] == 'H' or out[i][2] and int(out[i][2][8:12]) < 143): ti = joinl(ti, out[j][1]) if ti else out[j][1]; j += 1
        mk = ''.join(re.findall(MK, t)); key = '%02d' % number(m.group(2)) if m.group(2) else '57' + m.group(3); lab = 'Caput ' + m.group(2) if m.group(2) else 'Caput ' + m.group(3)
        ti = re.sub(r'^(' + MK + r'*)\\textit\{(.*)\}$', r'\1\2', ti) if ti.count(r'\textit{') == 1 else ti
        nt = ''.join(re.findall('\uE010[^\uE011]*\uE011', t)); R.append(('U', r'\UnitHead{%s}{%s}{%s}{%s}{%s}' % (lab, key, mk + ti + nt, '', c.pdfstr(lab + '. ' + bare(ti))), lid)); i = j
    return R
def heads_com(out):
    """the heads of the commentary: Ad caput VIII, and the paragraphs a), b) ... with the page of the translation"""
    R = []; key = None; seen = collections.Counter()
    for k, t, lid in out:
        x = bare(t); m = re.match(r'Ad (?:caput ([IVXL]+)|adpendicem ([A-H]))\.$', x) if k in 'HC' else None; s = re.match(r'([a-z])\) ?[—–-] ?(.*)$', x) if k == 'C' else None
        if m:
            key = 'A%02d' % number(m.group(1)) if m.group(1) else 'A' + m.group(2); mk = ''.join(re.findall(MK, t))
            R.append(('U', r'\ComHead{%s}{%s}{%s}{%s}' % (x.rstrip('.'), key, mk, c.pdfstr(x)), lid))
        elif s and key:
            u = key + s.group(1); seen[u] += 1; p = re.search(r'Pag\. (\d+)', x); mk = ''.join(re.findall(MK, t)); nt = ''.join(re.findall('\uE010[^\uE011]*\uE011', t)); COMKEYS.setdefault(u, lid)
            R.append(('U', r'\ComPar{%s}{%s}{%s}{%s}' % (u if seen[u] == 1 else '', s.group(1), (r'\Go{la-n%s}{%s}' % (p.group(1), s.group(2).rstrip('.')) if p else s.group(2).rstrip('.')) + '.', mk) + nt, lid))
        else: R.append((k, t, lid))
    return R
def trim(out):
    i = 0; mk = ''
    while i < len(out) and (out[i][0] in ('b', 'r', 'f', 'm') or out[i][0] in 'HC' and bare(out[i][1]).upper().strip('.') in ('ADNOTATIONES', 'GLOSSARIUM', 'INDICES', 'PRAEFATIO')):
        mk += ''.join(re.findall(MK, out[i][1])) if out[i][0] != 'b' else ''; i += 1
    if mk and i < len(out): k, t, lid = out[i]; out[i] = (k, mk + t, lid)
    out = out[i:]
    while out and out[-1][0] in ('b', 'r', 'f') and not bare(out[-1][1] if out[-1][0] != 'f' else '') and not re.search(MK, out[-1][1]): out.pop()   # the tailpiece
    return out
def heads_gen(out):
    """the heads of the other parts of Nallino's book"""
    R = []
    for k, t, lid in out:
        if k != 'H': R.append((k, t, lid)); continue
        u = UNIT.get(lid, ''); mk = ''.join(re.findall(MK, t)); x = re.sub(MK, '', t); x = re.sub(r'^\\textbf\{(.*)\}$', r'\1', x) if x.count(r'\textbf{') == 1 else x
        R.append(('U', r'\NHead{%s}{%s}{%s}' % (u, mk + x, c.pdfstr(bare(t))), lid))
    return R
COMKEYS = collections.OrderedDict()
def to_com(tex):
    """in the translation: the letters (a), (b) ... lead to the commentary"""
    out = []; key = None; n = 0; miss = []
    for part in re.split(r'(?=\\UnitHead\{)', tex):
        m = re.match(r'\\UnitHead\{[^{}]*\}\{(\d\d)([A-H]?)\}', part); key = 'A' + (m.group(2) or m.group(1)) if m else None
        def r(q):
            nonlocal n
            l = next(g for g in q.groups() if g); u = (key or '') + l
            if u not in COMKEYS: miss.append(u); return q.group(0)
            n += 1; return r'(\Go{la-%s}{\textit{%s}})' % (u, l)
        out.append(re.sub(r'\\textit\{\(([a-z])\)\}|\(\\textit\{([a-z])\}\)|\(\\textbf\{\\textit\{([a-z])\}\}\)|\\textbf\{\\textit\{\(([a-z])\)\}\}', r, part))
    print('letters to the commentary', n, 'without a paragraph', len(miss), miss[:20]); return ''.join(out)
def finish(tex):
    tex = re.sub(r'\\LDisp\{\}\{(\\textbf\{[^{}]*:\})\}', r'\\LStarHead{\1}', tex)
    tex = re.sub(r'(?:\\Nal\{[^{}]*\}\s*)+(?=\\Nal\{)', lambda m: m.group(0).replace(r'\Nal{', r'\NalOnly{'), tex)
    tex = re.sub(r'\\textsyriac\{([^{}]*)\}([\u0300-\u036f]+)(?:\\textsyriac\{([^{}]*)\})?', lambda m: r'\textsyriac{%s%s%s}' % (m.group(1), m.group(2), m.group(3) or ''), tex); tex = tex.replace('κ\u0301', r'\AcK{}'); tex = re.sub(r'\\textgreek\{([^{}]*)([^{}])\}\u0304', r'\\textgreek{\1}\\Over{\\textgreek{\2}}', tex).replace(r'\textgreek{}', '')
    for a, b in ((r'\MoonSym{}', '{\\MoonFont ☾}'), (r'\SunSym{}', '{\\MoonFont ⊙}')): tex = tex.replace(a, b.replace('\\\\', '\\'))
    tex = re.sub(r'\\fontsize\{11\.1\}\{13\.8\}\\selectfont ', '', tex)
    tex = re.sub('« (?=\\S)', '«~', tex); tex = re.sub('(?<=\\S) »', '~»', tex)       # a quotation mark is not torn from its words at the end of a line
    tex = c.scripts(tex); return re.sub(r'\n{3,}', '\n\n', tex).strip() + '\n'
def put_notes(tex, ALL):
    def r(m): pdf, k = m.group(1).split('.'); return r'\PrNote{%s}{%s}{%s}' % (k, PP[int(pdf)], ALL[int(pdf)][k])
    tex = re.sub('\uE012([^\uE013]*)\uE013', lambda m: r(m).replace(r'\PrNote', r'\PrText', 1), tex); return re.sub('\uE010([^\uE011]*)\uE011', r, tex)
PP = {}
def run(lo, hi):
    """the pages lo..hi-1: the list of blocks with the notes set in"""
    R = {n: load(n) for n in range(lo, hi)}; R = {n: r for n, r in R.items() if r}
    for r in R.values(): learn(r['body']); learn(r['notes'])
    ALL = {}; T = Text('body'); pend = ''; last = None
    for n, r in R.items(): PP[n] = r['pp']; ALL[n] = notes_of(r)
    for n, r in R.items():
        if '' in ALL[n]:                          # a note that goes on from the page before
            k = [x for x in ALL[last] if x] if last else []
            if k: ALL[last][k[-1]] = joinl(ALL[last][k[-1]], ALL[n]['']) if True else ''
            else: REPORT['no note before'].append((r['pp'], ALL[n][''][:60]))
        last = n if any(ALL[n]) else last
    for n, r in R.items():
        both = r['body'] + r.get('cols', []); attach(both, ALL[n], r['pp'], n); r['body'], r['cols'] = both, []
        if r.get('blank') or not (r['body'] or r.get('cols')): continue
        pend = flow(r['body'] + r.get('cols', []), T, r['mod'], r['pp'], (pend or '') + r'\Nal{%s}' % r['pp'], prefix=f'AB01-PDF{n:04d}')
    T.end(); return T.out, ALL
