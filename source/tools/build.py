import re,json,sys,glob,os
def parse(path):
    topics=[];qs=[];cur=None;q=None;errs=[]
    for ln in open(path,encoding='utf8'):
        ln=ln.rstrip('\n')
        if not ln.strip(): continue
        if ln.startswith('@T '):
            p=[x.strip() for x in ln[3:].split('|')]
            cur={'id':p[0],'group':p[1],'topic':p[2],'level':p[3],'src':p[4],'review':'','notes':[]}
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
T=[];Q=[];E=[]
for f in sorted(glob.glob(sys.argv[1]+'/*.txt')):
    t,q,e=parse(f);T+=t;Q+=q;E+=e
ids=[t['id'] for t in T]
dup=set(i for i in ids if ids.count(i)>1)
print('topics',len(T),'questions',len(Q),'easy',sum(1 for q in Q if [t for t in T if t['id']==q['t']][0]['level']=='easy'),'hard',sum(1 for q in Q if [t for t in T if t['id']==q['t']][0]['level']=='hard'))
print('dups',dup); print('errs',E[:20])
if len(sys.argv)>2:
    json.dump({'topics':T,'questions':Q},open(sys.argv[2],'w'),ensure_ascii=False,separators=(',',':'))
