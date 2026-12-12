# usage: python3 source/tools/whydump.py source/bank/18_all.txt [topic-id ...]
# Prints each MCQ in a bank file with its key, topic review, answer and current explanations,
# so the per-option "why it's wrong" lines can be rewritten (see whyset.py and source/why/PROGRESS.md).
import sys,hashlib
def key(t,q): return hashlib.sha1((t+'|'+q).encode()).hexdigest()[:10]
f=sys.argv[1]; only=set(sys.argv[2:])
tid=None; q=None; out=[]
def flush():
    if not q: return
    if only and q['t'] not in only: return
    ds=[o for i,o in enumerate(q['o']) if i!=q['a']]
    out.append(f"@W {key(q['t'],q['q'])}  [{q['t']}]\nQ: {q['q']}\n* {q['o'][q['a']]}\nE: {q['e']}")
    for i,o in enumerate(ds): out.append(f"{i+1}. {o}   <= {q['w'][i] if i<len(q['w']) else ''}")
    out.append('')
for ln in open(f,encoding='utf8'):
    ln=ln.rstrip('\n')
    if ln.startswith('@T '):
        flush(); q=None; p=[x.strip() for x in ln[3:].split('|')]; tid=p[0]
        if not only or tid in only: out.append(f"## TOPIC {tid} | {p[2]} | {p[4] if len(p)>4 else ''}")
    elif ln.startswith('R: ') and (not only or tid in only): out.append('R: '+ln[3:])
    elif ln.startswith('N: ') and (not only or tid in only): out.append('N: '+ln[3:])
    elif ln.startswith('Q: '): flush(); q={'t':tid,'q':ln[3:],'o':[],'a':None,'e':'','w':[]}
    elif q and ln.startswith('* '): q['a']=len(q['o']); q['o'].append(ln[2:])
    elif q and ln.startswith('- '): q['o'].append(ln[2:])
    elif q and ln.startswith('E: '): q['e']=ln[3:]
    elif q and ln.startswith('W: '): q['w'].append(ln[3:])
flush(); print('\n'.join(out))
