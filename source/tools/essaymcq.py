import glob,random,re
random.seed(11)
ess=[]
for f in sorted(glob.glob('/home/claude/work/bank/written/*.txt')):
    cur=None
    for l in open(f):
        l=l.rstrip('\n')
        if l.startswith('@W '):
            p=[x.strip() for x in l[3:].split('|')]; cur={'id':p[0],'group':p[1],'q':'','o':[]}; ess.append(cur)
        elif l.startswith('Q:') and cur: cur['q']=l[2:].strip()
        elif l.startswith('O:') and cur: cur['o'].append(l[2:].strip())
def trim(s,n=230): return s if len(s)<=n else s[:n].rsplit(' ',1)[0]+'…'
out=[];groups={}
for e in ess: groups.setdefault(e['group'],[]).append(e)
n=0
for g,es in groups.items():
    gid=re.sub(r'[^a-z]+','-',g.lower()).strip('-')
    out.append(f'@T essaydrill-{gid} | Essay drills | {g} essays — key-point matching | easy | Built from past NCI Cairo MSc essay questions')
    out.append(f'R: Drill built from the Written-mode essays in "{g}". Each question shows a past essay title and asks which key point belongs in its answer; the other options are key points from different essays. Use it to rehearse answer outlines, then practise the full essay in Written mode.')
    for e in es:
        if len(e['o'])<2: continue
        pts=e['o'][1:3] if len(e['o'])>2 else e['o'][:1]
        for k,pt in enumerate(pts[:1] if len(es)<4 else pts):
            others=[o for x in ess if x is not e for o in x['o']]
            same=[o for x in es if x is not e for o in x['o']]
            pool=same if len(same)>=4 else others
            ds=random.sample(pool,4)
            out += [f'Q: Which key point belongs in an answer to: "{trim(e["q"],200)}"', f'* {trim(pt)}'] + [f'- {trim(d)}' for d in ds] + [f'E: From the model outline for this essay. Full outline: {" | ".join(trim(o,160) for o in e["o"])}']
            n+=1
    out.append('')
open('/home/claude/work/bank/zz_essaydrills.txt','w').write('\n'.join(out))
print(n)
