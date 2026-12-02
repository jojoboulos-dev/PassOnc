# usage: addnotes.py notesfile  -- blocks "@N topic_id" followed by "N: ..." lines; inserted after topic's R: line (before Q:)
import sys,glob,re
blocks={};cur=None
for l in open(sys.argv[1]):
    l=l.rstrip('\n')
    if l.startswith('@N '): cur=l[3:].strip(); blocks[cur]=[]
    elif l.startswith('N:') and cur: blocks[cur].append(l)
files=glob.glob('/home/claude/work/bank/**/*.txt',recursive=True)
done=set()
for f in files:
    L=open(f).read().split('\n'); out=[]; tid=None; inserted=False
    for i,l in enumerate(L):
        if l.startswith('@T '):
            tid=l[3:].split('|')[0].strip(); inserted=False
        if tid in blocks and not inserted and l.startswith('Q:'):
            out.extend(blocks[tid]); inserted=True; done.add(tid)
        out.append(l)
    open(f,'w').write('\n'.join(out))
print('inserted',len(done),'missing',set(blocks)-done)
