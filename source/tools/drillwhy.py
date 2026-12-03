# auto-generate per-option explanations for collection drills and essay drills
import json
d=json.load(open('/home/claude/work/data.json'))
C={c['title']:c for c in d['collections']}
W=d['written']
def short(s,n=170): s=s.strip(); return s if len(s)<=n else s[:n].rsplit(' ',1)[0]+'…'
out=[]
for q in d['questions']:
    if 'w' in q: continue
    if q['t'].startswith('coldrill'):
        title=q['q'][1:q['q'].index(']')]; c=C.get(title)
        lab={}
        if c:
            for s in c['s']:
                for a,b in s['i']: lab.setdefault(a,b)
        ws=[]
        for i,o in enumerate(q['o']):
            if i==q['a']: continue
            ws.append(f"{o} is described as: {short(lab[o])}" if o in lab else f"{o} matches a different entry in this collection.")
    elif q['t'].startswith('essaydrill'):
        ws=[]
        for i,o in enumerate(q['o']):
            if i==q['a']: continue
            key=o.rstrip('…').strip()[:60]
            hit=[w for w in W if any(key in x for x in w['o'])]
            ws.append(f"This point belongs to the essay on: {short(hit[0]['q'],140)}" if hit else "This point belongs to a different essay.")
    else: continue
    out.append('@W '+q['k']); out+=['- '+x for x in ws]
open('/home/claude/work/hy/w_drills.txt','w').write('\n'.join(out)+'\n')
print(len(out)//5)
