"""rtltab.py : a table of an Arabic page runs from right to left. TeX sets the columns of a tabular from left to right in either direction of text,
so the columns, their rules and the spans are written here in the order in which they stand on the page.   Claude Opus 5.6 at effort max, 27 Dec 2026"""
import re
def close(s, i):
    d = 0
    while True:
        ch = s[i]
        if ch == '\\': i += 2; continue
        d += {'{': 1, '}': -1}.get(ch, 0); i += 1
        if d == 0: return i
def cut(s, sep):
    r"""s cut at every \\ (sep 'row') or & (sep 'cell') that stands outside braces"""
    o = []; d = 0; a = i = 0
    while i < len(s):
        ch = s[i]
        if ch == '\\':
            if sep == 'row' and d == 0 and s[i + 1] == '\\': o.append(s[a:i]); i += 2; a = i; assert s[i:i + 1] not in '*[' or not s[i:i + 1], s[i:i + 20]; continue
            i += 2; continue
        d += {'{': 1, '}': -1}.get(ch, 0)
        if sep == 'cell' and ch == '&' and d == 0: o.append(s[a:i]); a = i + 1
        i += 1
    o.append(s[a:]); return o
def spec(s):
    """the columns and what stands between them (n columns, n + 1 borders)"""
    B = ['']; C = []; pre = ''; i = 0
    while i < len(s):
        ch = s[i]
        if ch == '|': B[-1] += '|'; i += 1
        elif ch in '@!': j = close(s, i + 1); B[-1] += s[i:j]; i = j
        elif ch == '>': j = close(s, i + 1); pre += s[i:j]; i = j
        elif ch == '<': j = close(s, i + 1); C[-1] += s[i:j]; i = j
        elif ch in 'pbm': j = close(s, i + 1); C.append(pre + s[i:j]); pre = ''; B.append(''); i = j
        elif ch in 'clr': C.append(pre + ch); pre = ''; B.append(''); i += 1
        elif ch.isspace(): i += 1
        else: raise ValueError(s[i:i + 30])
    return C, B
MC = re.compile(r'\s*\\multicolumn\{(\d+)\}\{')
def table(sp, body):
    C, B = spec(sp); n = len(C); R = B[::-1]; new = R[0] + ''.join(c + b for c, b in zip(C[::-1], R[1:])); out = []
    for row in cut(body, 'row'):
        m = re.match(r'(?:\s|\\hline|\\cline\{\d+-\d+\})*', row); lead = re.sub(r'\\cline\{(\d+)-(\d+)\}', lambda k: r'\cline{%d-%d}' % (n + 1 - int(k.group(2)), n + 1 - int(k.group(1))), m.group(0)); rest = row[m.end():]
        if not rest.strip(): out.append(lead); continue
        cells = []; a = 1
        for x in cut(rest, 'cell'):
            q = MC.match(x)
            if q:
                k = int(q.group(1)); j = close(x, q.end() - 1); sp1 = x[q.end():j - 1]; al = re.sub(r'\|', '', sp1); b = a + k - 1
                x = r'\multicolumn{%d}{%s%s%s}' % (k, R[0] if b == n else '', al, B[a - 1]) + x[j:]
            else: k = 1; b = a
            x = x.strip()
            if x.startswith(r'\centering') and not x.startswith(r'\centering\arraybackslash'): x = r'\centering\arraybackslash' + x[len(r'\centering'):]   # the cell may now be the last of its row
            cells.append(x); a = b + 1
        assert a <= n + 1, (a, n, rest[:80]); cells += [''] * (n + 1 - a); out.append(lead + ' & '.join(cells[::-1]) + ' ')
    return new, '\\\\'.join(out)
def turn(p):
    """every tabular of p"""
    o = []; i = 0; k = 0
    for m in re.finditer(r'\\begin\{tabular\}\[t\](?=\{)', p):
        if m.start() < i: raise ValueError('a table within a table')
        j = close(p, m.end()); e = p.index(r'\end{tabular}', j); assert r'\begin{tabular}' not in p[j:e]; s, b = table(p[m.end() + 1:j - 1], p[j:e]); o.append(p[i:m.end()] + '{' + s + '}' + b); i = e; k += 1
    return ''.join(o) + p[i:], k
