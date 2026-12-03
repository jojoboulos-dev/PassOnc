# usage: essay_audit.py <essay_id> [n]  -> Lanzkowsky sentences relevant to the essay but not covered by its outline/full text
import re,sys,math,json,glob,pickle,os
STOP=set('which their there these those other about after before being between during should would could where while within without patients patient children child years year table figure chapter months weeks associated include including increased decreased however because further therefore usually often common commonly may also have been with from that this than into such more most less least used using use well very many some each both only over under following based recent studies study shown demonstrated reported treatment therapy disease cases case clinical diagnosis management risk factors high low rate rates days dose doses given there when what will they them were has had are and the for not can all any per one two three'.split())
def toks(x): return [w.rstrip('s') if len(w)>5 else w for w in re.findall(r'[a-z0-9]+',x.lower()) if (len(w)>=4 or re.search(r'\d',w)) and w not in STOP]
cache='/tmp/lanz_idx.pkl'
if os.path.exists(cache): S,df=pickle.load(open(cache,'rb'))
else:
    t=open('/home/claude/work/lanz.txt').read()
    t=re.sub(r'-\n(?=[a-z])','',t); t=re.sub(r'\s*\n\s*',' ',t)
    S=[s.strip() for s in re.split(r'(?<=[.;:])\s+(?=[A-Z•])',t) if 60<len(s.strip())<600]
    df={}
    for s in S:
        for w in set(toks(s)): df[w]=df.get(w,0)+1
    pickle.dump((S,df),open(cache,'wb'))
N=len(S)
W={}
for f in sorted(glob.glob('/home/claude/work/bank/written/*.txt')):
    cur=None
    for l in open(f):
        if l.startswith('@W '): cur=l[3:].split('|')[0].strip(); W[cur]={'h':l,'q':'','o':[],'f':[]}
        elif l.startswith('@F '): cur=l[3:].strip()
        elif l.startswith('Q: '): W[cur]['q']=l[3:].strip()
        elif l.startswith('O: '): W[cur]['o'].append(l[3:].strip())
        elif l.startswith('F: '): W[cur]['f'].append(l[3:].strip())
eid=sys.argv[1]; anchor=re.compile(sys.argv[2],re.I); win=int(sys.argv[3]) if len(sys.argv)>3 else 3; thr=float(sys.argv[4]) if len(sys.argv)>4 else 0.4
w=W[eid]
known=' '.join([w['q']]+w['o']+w['f'])
kt=toks(known); kp=set()
for i in range(len(kt)):
    for j in range(i+1,min(i+6,len(kt))): kp.add((kt[i],kt[j])); kp.add((kt[j],kt[i]))
hits=[i for i,x in enumerate(S) if anchor.search(x)]
sel=sorted(set(j for i in hits for j in range(max(0,i-win),min(N,i+win+1))))
print(w['q'][:110],'| hits',len(hits),'sel',len(sel))
seen=set()
for i in sel:
    st=toks(S[i])
    if len(st)<5 or S[i][:80] in seen: continue
    seen.add(S[i][:80])
    pr=[(st[a],st[a+1]) for a in range(len(st)-1)]
    cov=sum(1 for p in pr if p in kp)/max(1,len(pr))
    if cov<thr: print(f'{i}[{cov:.2f}] {S[i][:280]}')
