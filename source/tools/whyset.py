# usage: python3 source/tools/whyset.py source/bank BATCH.txt
# BATCH.txt blocks, matched to questions by key (sha1 of "topic-id|stem", first 10 hex):
#   @W <key>
#   E: optional new explanation of the correct answer (replaces the old E: line)
#   - why distractor 1 is wrong (distractors in the order they appear in the bank file)
#   - why distractor 2 ...   (exactly 4 lines)
# Replaces the question's E:/W: lines in place. Prints keys it could not find.
import sys,glob,hashlib
def key(t,q): return hashlib.sha1((t+'|'+q).encode()).hexdigest()[:10]
B={};cur=None
for l in open(sys.argv[2],encoding='utf8'):
    l=l.rstrip('\n')
    if l.startswith('@W '): cur=l[3:].split()[0]; B[cur]={'e':None,'w':[]}
    elif cur and l.startswith('E: '): B[cur]['e']=l[3:].strip()
    elif cur and l.startswith('- '): B[cur]['w'].append(l[2:].strip())
bad=[k for k,v in B.items() if len(v['w'])!=4]
assert not bad, ('need exactly 4 lines',bad)
done=set()
# refuse keys shared by two different questions (some drill stems are truncated and collide)
seen={}
for f in sorted(glob.glob(sys.argv[1]+'/**/*.txt',recursive=True)):
    tid=None
    for l in open(f,encoding='utf8'):
        if l.startswith('@T '): tid=l[3:].split('|')[0].strip()
        if l.startswith('Q: ') and tid:
            k=key(tid,l[3:].rstrip('\n')); seen[k]=seen.get(k,0)+1
dup=[k for k in B if seen.get(k,0)>1]
assert not dup, ('key shared by several questions; edit those by hand',dup)
for f in sorted(glob.glob(sys.argv[1]+'/**/*.txt',recursive=True)):
    L=open(f,encoding='utf8').read().split('\n'); out=[]; tid=None; k=None; ch=False
    for l in L:
        if l.startswith('@T '): tid=l[3:].split('|')[0].strip(); k=None
        if l.startswith('Q: ') and tid: k=key(tid,l[3:])
        if k in B and l.startswith('W: '): ch=True; continue
        if k in B and l.startswith('E: '):
            b=B[k]; out.append('E: '+(b['e'] or l[3:])); out+=['W: '+x for x in b['w']]; done.add(k); ch=True; continue
        out.append(l)
    if ch: open(f,'w',encoding='utf8').write('\n'.join(out))
print('updated',len(done),'not found',sorted(set(B)-done))
