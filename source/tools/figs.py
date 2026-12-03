"""Render PassOnc flowcharts/tables from bank/figs/*.fig into inline SVG.
Spec lines:
 @G id | Title | topic,ids | written,ids
 C: caption
 H:/B:/D: single full-width box (H heading, B plain, D decision)
 S: a || b || c   split row (fan out from previous box)
 N: a || b || c   continue columns (column i -> column i); '-' leaves a gap
 J: text          join row (all previous boxes -> this)
 cell prefixes: [label] arrow label, !g green, !r red, !d decision, !h heading
 T: h1 | h2 | h3  table header;  R: c1 | c2 | c3  table row
"""
import glob, html, re, textwrap, sys

WID, M, GAP, LH = 680, 8, 12, 15.5

def wrap(t, w, bold=False):
    cpl = max(6, int((w - 14) / (7.3 if bold else 6.75)))
    out = []
    for part in t.split(' // '):
        out += textwrap.wrap(part, cpl) or ['']
    return out

def cell(raw, kind):
    lab, sty = None, {'H': 'bh', 'D': 'bd'}.get(kind, 'bx')
    raw = raw.strip()
    m = re.match(r'\[([^\]]+)\]\s*', raw)
    if m: lab, raw = m.group(1), raw[m.end():]
    for p, s in (('!g ', 'bg'), ('!r ', 'br'), ('!d ', 'bd'), ('!h ', 'bh')):
        if raw.startswith(p): sty, raw = s, raw[len(p):]
    return {'t': raw, 'lab': lab, 'sty': sty, 'empty': raw == '-'}

def render(spec):
    rows, tables, cur = [], [], None
    for l in spec:
        k, _, v = l.partition(':'); v = v.strip()
        if k in ('H', 'B', 'D', 'J'): rows.append(('J' if k == 'J' else '1', [cell(v, k)]))
        elif k in ('S', 'N'): rows.append((k, [cell(x, 'B') for x in v.split('||')]))
        elif k == 'T': cur = {'h': [x.strip() for x in v.split('|')], 'r': []}; tables.append(cur)
        elif k == 'R': cur['r'].append([x.strip() for x in v.split('|')])
    out, y, prev = [], M, None
    colhist = {}
    for kind, cells in rows:
        n = len(cells); w = (WID - 2 * M - GAP * (n - 1)) / n
        haslab = any(c['lab'] for c in cells)
        if prev is not None: y += 34 if haslab else 24
        for i, c in enumerate(cells):
            c['x'] = M + i * (w + GAP); c['w'] = w
            c['lines'] = [] if c['empty'] else wrap(c['t'], w, c['sty'] == 'bh')
        h = max([len(c['lines']) for c in cells] + [1]) * LH + 14
        for c in cells:
            c['y'] = y; c['h'] = h
        # arrows
        if prev is not None:
            pv = [p for p in prev if not p['empty']]
            for i, c in enumerate(cells):
                if c['empty']: continue
                if kind == 'N' and len(prev) == n:
                    src = [prev[i]] if not prev[i]['empty'] else ([colhist[i]] if i in colhist else [])
                elif len(pv) == 1 or kind in ('S', '1') and len(pv) <= 1: src = pv
                elif n == 1: src = pv
                elif len(prev) == n: src = [prev[i]] if not prev[i]['empty'] else []
                else: src = [min(pv, key=lambda p: abs(p['x'] + p['w'] / 2 - c['x'] - c['w'] / 2))]
                for p in src:
                    x1, y1 = p['x'] + p['w'] / 2, p['y'] + p['h']
                    x2, y2 = c['x'] + c['w'] / 2, c['y']
                    ym = y2 - (20 if haslab else 11)
                    d = f'M{x1:.0f} {y1:.0f}V{ym:.0f}H{x2:.0f}V{y2 - 5:.0f}' if abs(x1 - x2) > 1 else f'M{x1:.0f} {y1:.0f}V{y2 - 5:.0f}'
                    out.append(f'<path class="ar" d="{d}"/><path class="ah" d="M{x2 - 4.5:.0f} {y2 - 6:.0f}L{x2 + 4.5:.0f} {y2 - 6:.0f}L{x2:.0f} {y2:.0f}Z"/>')
            for c in cells:
                if c['lab'] and not c['empty']:
                    lx = c['x'] + c['w'] / 2 + 6; ln = len(c['lab']) * 6.6
                    if lx + ln > WID - 4: out.append(f'<text class="lb" x="{c["x"] + c["w"] / 2 - 6:.0f}" y="{c["y"] - 9:.0f}" text-anchor="end">{html.escape(c["lab"])}</text>')
                    else: out.append(f'<text class="lb" x="{lx:.0f}" y="{c["y"] - 9:.0f}">{html.escape(c["lab"])}</text>')
        for i, c in enumerate(cells):
            if c['empty']: continue
            colhist[i] = c
            rx = 14 if c['sty'] == 'bd' else 8
            out.append(f'<rect class="{c["sty"]}" x="{c["x"]:.0f}" y="{c["y"]:.0f}" width="{c["w"]:.0f}" height="{c["h"]:.0f}" rx="{rx}"/>')
            ty = c['y'] + 7 + LH - 4
            cls = ' class="th"' if c['sty'] == 'bh' else ''
            for j, ln in enumerate(c['lines']):
                out.append(f'<text{cls} x="{c["x"] + c["w"] / 2:.0f}" y="{ty + j * LH:.1f}" text-anchor="middle">{html.escape(ln)}</text>')
        y += h; prev = cells
    for tb in tables:
        if rows or tb is not tables[0]: y += 16
        n = len(tb['h']); w = (WID - 2 * M) / n
        for ri, r in enumerate([tb['h']] + tb['r']):
            r = (r + [''] * n)[:n]
            k = n
            while k > 1 and not r[k - 1]: k -= 1
            ws = [w] * (k - 1) + [w * (n - k + 1)]
            L = [wrap(x, ws[i], ri == 0) for i, x in enumerate(r[:k])]; h = max(len(x) for x in L) * LH + 10
            for ci, lines in enumerate(L):
                x = M + ci * w
                out.append(f'<rect class="{"bh" if ri == 0 else "bx"}" x="{x:.0f}" y="{y:.0f}" width="{ws[ci]:.0f}" height="{h:.0f}"/>')
                for j, ln in enumerate(lines):
                    cls = ' class="th"' if ri == 0 else (' font-weight="700"' if ci == 0 else '')
                    out.append(f'<text{cls} x="{x + 7:.0f}" y="{y + 5 + LH - 3 + j * LH:.1f}">{html.escape(ln)}</text>')
            y += h
    y += M
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WID} {y:.0f}" role="img">' + ''.join(out) + '</svg>'

def load(root):
    F = []
    for f in sorted(glob.glob(root + '/figs/*.fig')):
        cur = None
        for l in open(f):
            l = l.rstrip('\n')
            if not l.strip() or l.startswith('#'): continue
            if l.startswith('@G '):
                p = [x.strip() for x in l[3:].split('|')] + ['', '', '']
                cur = {'id': p[0], 'title': p[1], 'topics': [x.strip() for x in p[2].split(',') if x.strip()], 'written': [x.strip() for x in p[3].split(',') if x.strip()], 'cap': '', 'spec': []}
                F.append(cur)
            elif l.startswith('C:'): cur['cap'] = l[2:].strip()
            else: cur['spec'].append(l)
    for g in F:
        g['svg'] = render(g.pop('spec'))
    return F

if __name__ == '__main__':
    F = load(sys.argv[1])
    for g in F:
        open(f'/tmp/fig_{g["id"]}.svg', 'w').write(g['svg'].replace('<svg ', '<svg style="background:#fff" ').replace('role="img">', 'role="img"><style>.bx{fill:#efece4;stroke:#ddd8cc}.bd{fill:#fdf1c7;stroke:#f2b705}.bg{fill:#e3f3ea;stroke:#1f7a4d}.br{fill:#f9e4e1;stroke:#b23a2e}.bh{fill:#131e3e}text{font:13px sans-serif;fill:#1d2321}.th{fill:#fff;font-weight:700}.lb{fill:#5f6a66;font-size:11.5px;font-weight:700}.ar{stroke:#5f6a66;stroke-width:1.4;fill:none}.ah{fill:#5f6a66}</style>'))
    print(len(F), 'figs')
