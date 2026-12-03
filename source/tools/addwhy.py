# usage: addwhy.py file -- blocks "@W key" + 4 lines "- why distractor i is wrong" (distractor order); inserts W: lines after E:
import sys,glob,hashlib,re
W={};cur=None
for l in open(sys.argv[1],encoding='utf8'):
    l=l.rstrip('\n')
    if l.startswith('@W '): cur=l[3:].strip(); W[cur]=[]
    elif cur and l.startswith('- '): W[cur].append(l[2:].strip())
bad=[k for k,v in W.items() if len(v)!=4]; assert not bad, bad
key=lambda t,q: hashlib.sha1((t+'|'+q).encode()).hexdigest()[:10]
done=set()
for f in glob.glob('/home/claude/work/bank/**/*.txt',recursive=True):
    L=open(f,encoding='utf8').read().split('\n'); out=[]; tid=None; k=None; ch=False
    for l in L:
        if l.startswith('@T '): tid=l[3:].split('|')[0].strip()
        if l.startswith('Q: ') and tid: k=key(tid,l[3:])
        if l.startswith('W: ') and k in W: ch=True; continue  # replace old
        out.append(l)
        if l.startswith('E: ') and k in W:
            out += ['W: '+x for x in W[k]]; done.add(k); ch=True
    if ch: open(f,'w',encoding='utf8').write('\n'.join(L if False else out))
print('added',len(done),'missing',set(W)-done)
