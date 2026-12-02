import re,sys,glob
sys.path.insert(0,'/home/claude/work/tools')
from audit import CH,MAP,W
c=sys.argv[1]; thr=float(sys.argv[2]) if len(sys.argv)>2 else 0.5
t=open(CH[c]).read(); r=t.find('Further reading'); t=t[:r] if r>0 else t
t=re.sub(r'\s*\n\s*',' ',t)
files=[f for pre in MAP[c] for f in glob.glob(W+'bank/'+pre+'*.txt')]
bank=' '.join(open(f).read() for f in files).lower()
bank=re.sub(r'[^a-z0-9 ]',' ',bank); bw=set(bank.split())
STOP=set('which their there these those other about after before being between during should would could where while within without patients patient children child years year table figure chapter months weeks associated include including increased decreased however because further therefore usually often common commonly may also have been with from that this than into such more most less least used using use well very many some each both only over under following based'.split())
out=[]
for s in re.split(r'(?<=[.;])\s+(?=[A-Z•])|•',t):
    s=s.strip()
    if len(s)<60 or 'Lanzkowsky' in s or re.search(r'et al|\(Eds\)|doi|Abbreviations|Modified from|Adapted from|Source:',s): continue
    ws=[w for w in re.findall(r'[a-z0-9]+',s.lower()) if (len(w)>=5 or re.search(r'\d',w)) and w not in STOP]
    if len(ws)<5: continue
    cov=sum(1 for w in ws if w in bw or (w.endswith('s') and w[:-1] in bw))/len(ws)
    if cov<thr: out.append((cov,s))
print('flagged',len(out))
for cov,s in out: print(f'[{cov:.2f}] {s[:230]}')
