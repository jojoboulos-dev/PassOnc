import re,json,sys,glob,os,hashlib
def parse(path,subj):
    topics=[];qs=[];cur=None;q=None;errs=[]
    for ln in open(path,encoding='utf8'):
        ln=ln.rstrip('\n')
        if not ln.strip(): continue
        if ln.startswith('@T '):
            p=[x.strip() for x in ln[3:].split('|')]
            cur={'id':p[0],'group':p[1],'topic':p[2],'level':p[3],'src':p[4],'subj':subj,'review':'','notes':[]}
            topics.append(cur)
        elif ln.startswith('R: '): cur['review']=ln[3:]
        elif ln.startswith('N: '): cur['notes'].append(ln[3:])
        elif ln.startswith('Q: '):
            q={'t':cur['id'],'q':ln[3:],'o':[],'a':None,'e':''}; qs.append(q)
        elif ln.startswith('* '): q['a']=len(q['o']); q['o'].append(ln[2:])
        elif ln.startswith('- '): q['o'].append(ln[2:])
        elif ln.startswith('E: '): q['e']=ln[3:]
        else: errs.append((path,ln[:60]))
    for x in qs:
        if len(x['o'])!=5 or x['a'] is None: errs.append((path,'BADQ '+x['q'][:60]))
    return topics,qs,errs
def key(q): return hashlib.sha1((q['t']+'|'+q['q']).encode()).hexdigest()[:10]
T=[];Q=[];E=[]
root=sys.argv[1]
for subj,pat in (('onc',root+'/*.txt'),('heme',root+'/heme/*.txt')):
    for f in sorted(glob.glob(pat)):
        t,q,e=parse(f,subj);T+=t;Q+=q;E+=e
for q in Q: q['k']=key(q)
ks=[q['k'] for q in Q]; dk=set(k for k in ks if ks.count(k)>1)
ids=[t['id'] for t in T]
dup=set(i for i in ids if ids.count(i)>1)
lv={t['id']:(t['subj'],t['level']) for t in T}
from collections import Counter
print('topics',len(T),'questions',len(Q),dict(Counter(lv[q['t']] for q in Q)))
print('dups',dup,'dupQ',dk); print('errs',E[:20])
# legacy index->key map (v1 stored answers by array index)
legacy=[]
if os.path.exists('data_v1.json'):
    old=json.load(open('data_v1.json'))
    legacy=[key(q) for q in old['questions']]
if len(sys.argv)>2:
    json.dump({'topics':T,'questions':Q,'legacy':legacy},open(sys.argv[2],'w'),ensure_ascii=False,separators=(',',':'))
