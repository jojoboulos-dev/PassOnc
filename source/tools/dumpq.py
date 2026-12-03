# usage: dumpq.py topic_prefix_or_group... -> prints questions lacking W: lines, compact, for writing explanations
import json,sys
d=json.load(open('/home/claude/work/data.json'));T={t['id']:t for t in d['topics']}
args=sys.argv[1:]; n=0
for q in d['questions']:
    t=T[q['t']]
    if 'w' in q: continue
    if not any(q['t'].startswith(a) or t['group']==a or t['subj']==a for a in args): continue
    ds=[o for i,o in enumerate(q['o']) if i!=q['a']]
    print(f"@W {q['k']}\n{q['q']}\n* {q['o'][q['a']]}\n"+"\n".join(f"{i+1}. {o}" for i,o in enumerate(ds))); n+=1
print('#',n,file=sys.stderr)
