# usage: addqs.py qfile -- blocks "@Q topic_id" then Q:/*/-/E: lines; appended at end of that topic block
import sys,glob
blocks={};cur=None
for l in open(sys.argv[1]):
    l=l.rstrip('\n')
    if l.startswith('@Q '): cur=l[3:].strip(); blocks.setdefault(cur,[])
    elif cur and l.strip(): blocks[cur].append(l)
# validate
for t,b in blocks.items():
    qs=[i for i,l in enumerate(b) if l.startswith('Q:')]
    for k,i in enumerate(qs):
        seg=b[i:(qs[k+1] if k+1<len(qs) else len(b))]
        assert sum(1 for x in seg if x.startswith('* '))==1, (t,seg[0])
        assert sum(1 for x in seg if x.startswith('- '))>=3, (t,seg[0])
        assert seg[-1].startswith('E:'), (t,seg[0])
done=set()
for f in glob.glob('/home/claude/work/bank/**/*.txt',recursive=True):
    L=open(f).read().rstrip('\n').split('\n'); out=[]; tid=None
    def flush():
        if tid in blocks and tid not in done:
            out.extend(['']+blocks[tid]+['']); done.add(tid)
    for l in L:
        if l.startswith('@T '):
            flush(); tid=l[3:].split('|')[0].strip()
        out.append(l)
    flush()
    open(f,'w').write('\n'.join(out)+'\n')
print('added to',len(done),'missing',set(blocks)-done, 'Q',sum(sum(1 for x in b if x.startswith('Q:')) for b in blocks.values()))
