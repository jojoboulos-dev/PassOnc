"""Render PassOnc algorithms/tables from bank/figs/*.fig into responsive HTML (no sideways scrolling).
Spec lines:
 @G id | Title | topic,ids | written,ids
 C: caption
 H:/B:/D: single full-width step (H heading, B plain, D decision)
 S: a || b || c   split into branches (each branch is a column; stacked on phones)
 N: a || b || c   continue each branch ('-' = nothing in that branch)
 J: text          branches rejoin into one step
 cell prefixes: [label] branch label, !g green, !r red, !d decision, !h heading
 T: h1 | h2 | h3  table header;  R: c1 | c2 | c3  table row (trailing empty cells merge)
"""
import glob, html, re, sys

E = html.escape

def cell(raw, kind):
    lab, sty = None, {'H': 'h', 'D': 'd'}.get(kind, 'b')
    raw = raw.strip()
    m = re.match(r'\[([^\]]+)\]\s*', raw)
    if m: lab, raw = m.group(1), raw[m.end():]
    for p, s in (('!g ', 'g'), ('!r ', 'r'), ('!d ', 'd'), ('!h ', 'h')):
        if raw.startswith(p): sty, raw = s, raw[len(p):]
    return {'t': raw, 'lab': lab, 'sty': sty, 'empty': raw == '-'}

def box(c): return f'<div class="fx fb-{c["sty"]}">{E(c["t"]).replace(" // ", "<br>")}</div>'

def render(spec):
    out, br, cur = [], None, None
    def close():
        nonlocal br
        if br:
            cols = ''.join(f'<div class="fl-col">{("<span class=fl-lab>" + E(c["lab"]) + "</span>") if c["lab"] else ""}{"<i class=fl-ar></i>".join(box(x) for x in c["items"])}</div>' for c in br)
            out.append(f'<div class="fl-br n{len(br)}">{cols}</div>')
            br = None
    for l in spec:
        k, _, v = l.partition(':'); v = v.strip()
        if k in ('H', 'B', 'D', 'J'):
            close(); out.append(box(cell(v, k)))
        elif k == 'S':
            close(); cs = [cell(x, 'B') for x in v.split('||')]
            br = [{'lab': c['lab'], 'items': [] if c['empty'] else [c]} for c in cs]
        elif k == 'N':
            cs = [cell(x, 'B') for x in v.split('||')]
            if not br: br = [{'lab': None, 'items': []} for _ in cs]
            for i, c in enumerate(cs):
                if i < len(br) and not c['empty']:
                    if c['lab'] and not br[i]['lab']: br[i]['lab'] = c['lab']
                    br[i]['items'].append(c)
        elif k == 'T':
            close(); cur = {'h': [x.strip() for x in v.split('|')], 'r': []}; out.append(cur)
        elif k == 'R':
            cur['r'].append([x.strip() for x in v.split('|')])
    close()
    parts, prev_tab = [], True
    for o in out:
        if isinstance(o, dict):
            h = o['h']; n = len(h); rows = ''
            for r in o['r']:
                r = (r + [''] * n)[:n]; k = n
                while k > 1 and not r[k - 1]: k -= 1
                tds = ''.join(f'<td data-l="{E(h[j])}"{(" colspan=" + str(n - k + 1)) if j == k - 1 and k < n else ""}>{E(r[j])}</td>' for j in range(k))
                rows += f'<tr>{tds}</tr>'
            parts.append(f'<table class="ft c{n}"><thead><tr>{"".join(f"<th>{E(x)}</th>" for x in h)}</tr></thead><tbody>{rows}</tbody></table>')
            prev_tab = True
        else:
            if not prev_tab: parts.append('<i class="fl-ar"></i>')
            parts.append(o); prev_tab = False
    return '<div class="flow">' + ''.join(parts) + '</div>'

def load(root):
    F = []
    for f in sorted(glob.glob(root + '/figs/*.fig')):
        cur = None
        for l in open(f, encoding='utf8'):
            l = l.rstrip('\n')
            if not l.strip() or l.startswith('#'): continue
            if l.startswith('@G '):
                p = [x.strip() for x in l[3:].split('|')] + ['', '', '']
                cur = {'id': p[0], 'title': p[1], 'topics': [x.strip() for x in p[2].split(',') if x.strip()], 'written': [x.strip() for x in p[3].split(',') if x.strip()], 'cap': '', 'spec': []}
                F.append(cur)
            elif l.startswith('C:'): cur['cap'] = l[2:].strip()
            else: cur['spec'].append(l)
    for g in F:
        g['html'] = render(g.pop('spec'))
    return F

if __name__ == '__main__':
    print(len(load(sys.argv[1])), 'figs')
