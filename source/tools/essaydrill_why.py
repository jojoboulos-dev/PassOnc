import sys,re,glob,collections
p=sys.argv[1]; wdir=sys.argv[2]
own=collections.defaultdict(set); outl={}
for f in glob.glob(wdir+'/*.txt'):
    q=None
    for l in open(f,encoding='utf8'):
        l=l.rstrip('\n')
        if l.startswith('Q: '): q=l[3:].strip().rstrip('.')
        elif l.startswith('O: ') and q: own[l[3:].strip()].add(q)
keys=list(own)
def find(o):
    if o in own: return own[o]
    s=o.rstrip('…').rstrip()
    hits=set()
    for k in keys:
        if k.startswith(s): hits|=own[k]
    if not hits:
        for k in keys:
            if k.startswith(s[:40]): hits|=own[k]
    if not hits and o.startswith('CRAB:'):
        hits={'Recent advances in management of multidrug-resistant gram-negative infections (ESBL, CRE, MDR Pseudomonas, CRAB)'}
    return hits
L=open(p,encoding='utf8').read().split('\n')
out=[];stem=None;opts=[];nf=[];multi=[];clash=[];n=0
for l in L:
    if l.startswith('Q: '):
        stem=re.search(r'"(.*)"',l).group(1).strip().rstrip('.'); opts=[]; wi=0
    elif l.startswith('- ') and stem: opts.append(l[2:])
    if l.startswith('W: '):
        o=opts[wi]; wi+=1; h=find(o)
        if not h: nf.append(o[:60]); out.append(l); continue
        if stem in h: clash.append((stem[:50],o[:60]))
        h=sorted(h-{stem}) or sorted(h)
        if len(h)>1: multi.append(o[:50])
        out.append(f'W: This is not a key point for the essay "{stem}". It belongs to the essay on: {h[0]}.'); n+=1; continue
    out.append(l)
if '--dry' not in sys.argv: open(p,'w',encoding='utf8').write('\n'.join(out))
print('rewrote',n,'notfound',len(nf),nf[:5],'multi',len(multi),'clash',len(clash),clash[:10])
