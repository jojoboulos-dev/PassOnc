import re,sys,glob
f=sys.argv[1]; thr=float(sys.argv[2]) if len(sys.argv)>2 else 0.4; n=int(sys.argv[3]) if len(sys.argv)>3 else 60
t=open('/home/claude/work/pizzo/t/'+f+'.txt').read()
r=t.find('REFERENCES'); t=t[:r] if r>0 else t
t=re.sub(r'\s*\n\s*',' ',t)
bank=' '.join(open(x).read() for x in glob.glob('/home/claude/work/bank/**/*.txt',recursive=True)).lower()

STOP=set('which their there these those other about after before being between during should would could where while within without patients patient children child years year table figure chapter months weeks associated include including increased decreased however because further therefore usually often common commonly may also have been with from that this than into such more most less least used using use well very many some each both only over under following based recent studies study shown demonstrated reported'.split())
def toks(x): return [w.rstrip('s') if len(w)>5 else w for w in re.findall(r'[a-z0-9]+',x.lower()) if (len(w)>=5 or re.search(r'\d',w)) and w not in STOP]
bp=set()
for line in bank.split('\n'):
    tk=toks(line)
    for i in range(len(tk)):
        for j in range(i+1,min(i+6,len(tk))): bp.add((tk[i],tk[j])); bp.add((tk[j],tk[i]))
out=[]
for s in re.split(r'(?<=[.;])\s+(?=[A-Z])',t):
    s=s.strip()
    if len(s)<70 or len(s)>500 or re.search(r'et al|doi|Adapted|Reprinted|Copyright|Figure|FIGURE|TABLE',s): continue
    ws=toks(s)
    if len(ws)<6: continue
    pr=[(ws[i],ws[i+1]) for i in range(len(ws)-1)]
    cov=sum(1 for p in pr if p in bp)/len(pr)
    yld=len(re.findall(r'\d+(?:\.\d+)?\s?%|\b[A-Z][A-Z0-9]{2,}\d?\b',s))
    if cov<thr and yld>=1: out.append((yld,cov,s))
out.sort(key=lambda x:(-x[0],x[1]))
print('flagged',len(out))
st=int(sys.argv[4]) if len(sys.argv)>4 else 0
for y,cov,s in out[st:n]: print(f'[{y}|{cov:.2f}] {s[:260]}')
