# lz.py a b [width] [essay_id] [thr]  -> print Lanzkowsky sentences a..b; with essay_id, only those not covered by its outline/full
import pickle,sys,re,glob
sys.path.insert(0,'/home/claude/work/tools')
S,df=pickle.load(open('/tmp/lanz_idx.pkl','rb'))
a,b=int(sys.argv[1]),int(sys.argv[2]); w=int(sys.argv[3]) if len(sys.argv)>3 else 260
kp=None
if len(sys.argv)>4:
    from essay_audit_lib import toks, load
    W=load(); e=W[sys.argv[4]]; thr=float(sys.argv[5]) if len(sys.argv)>5 else 0.4
    kt=toks(' '.join([e['q']]+e['o']+e['f'])); kp=set()
    for i in range(len(kt)):
        for j in range(i+1,min(i+6,len(kt))): kp.add((kt[i],kt[j])); kp.add((kt[j],kt[i]))
for i in range(a,b):
    s=S[i]
    if 'Lanzkowsky’s Manual' in s[:40] or s.startswith('DOI') or '©' in s: continue
    if kp is not None:
        st=toks(s)
        if len(st)<4: continue
        pr=[(st[k],st[k+1]) for k in range(len(st)-1)]
        if sum(1 for p in pr if p in kp)/max(1,len(pr))>=thr: continue
    print(i,s[:w])
