import os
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
            q={'t':cur['id'],'q':ln[3:],'o':[],'a':None,'e':'','w':[]}; qs.append(q)
        elif ln.startswith('* '): q['a']=len(q['o']); q['o'].append(ln[2:])
        elif ln.startswith('- '): q['o'].append(ln[2:])
        elif ln.startswith('E: '): q['e']=ln[3:]
        elif ln.startswith('W: '): q['w'].append(ln[3:])
        else: errs.append((path,ln[:60]))
    for x in qs:
        if len(x['o'])!=5 or x['a'] is None: errs.append((path,'BADQ '+x['q'][:60]))
        if x['w']:
            if len(x['w'])!=4: errs.append((path,'BADW '+x['q'][:60])); x['w']=[]
            else: w=list(x['w']); w.insert(x['a'],''); x['w']=w
        if not x['w']: del x['w']
    return topics,qs,errs
def key(q): return hashlib.sha1((q['t']+'|'+q['q']).encode()).hexdigest()[:10]
T=[];Q=[];E=[]
root=sys.argv[1]
for subj,pat in (('onc',root+'/*.txt'),('heme',root+'/heme/*.txt'),('pizzo',root+'/pizzo/*.txt')):
    for f in sorted(glob.glob(pat)):
        t,q,e=parse(f,subj);T+=t;Q+=q;E+=e
# Masters Series: expert lectures (video, transcript, slides) with 5 quick MCQs per subtopic.
# Each subtopic becomes a normal topic (subj 'masters', level 'masters') so the quiz engine works unchanged.
M=[];MX={}
def parse_masters(path):
    cm=None;cl=None;cx=None;cu=None;q=None;tps=[];qs=[];errs=[]
    for ln in open(path,encoding='utf8'):
        ln=ln.rstrip('\n')
        if not ln.strip() or ln.lstrip().startswith('#'): continue
        if ln.startswith('@M '):
            p=[x.strip() for x in ln[3:].split('|')]+['','']
            cm=next((m for m in M if m['id']==p[0]),None)
            if not cm: cm={'id':p[0],'title':p[1],'d':p[2],'l':[]}; M.append(cm)
            cl=cx=cu=q=None
        elif ln.startswith('@X '):
            p=[x.strip() for x in ln[3:].split('|')]+['','']
            cx={'id':p[0],'name':p[1],'role':p[2],'bio':'','photo':''}; MX[cx['id']]=cx; cl=cu=q=None
        elif ln.startswith('B: ') and cx: cx['bio']=ln[3:]
        elif ln.startswith('P: ') and cx: cx['photo']=ln[3:].strip()
        elif ln.startswith('@L '):
            if not cm: errs.append((path,'NOMASTERTOPIC '+ln[:60])); continue
            p=[x.strip() for x in ln[3:].split('|')]+['','','','']
            cl={'id':p[0],'title':p[1],'x':[e.strip() for e in p[2].split(',') if e.strip()],'dur':p[3],'date':p[4],
                'd':'','v':'','s':'','tr':[],'u':[],'sample':False}
            cm['l'].append(cl); cx=cu=q=None
        elif cl and cu is None and ln.startswith('D: '): cl['d']=ln[3:]
        elif cl and cu is None and ln.startswith('V:'): cl['v']=ln[2:].strip()
        elif cl and cu is None and ln.startswith('S:'): cl['s']=ln[2:].strip()
        elif cl and cu is None and ln.startswith('TR: '): cl['tr'].append(ln[4:])
        elif cl and cu is None and ln.strip()=='SAMPLE': cl['sample']=True
        elif ln.startswith('@U '):
            if not cl: errs.append((path,'NOLECTURE '+ln[:60])); continue
            p=[x.strip() for x in ln[3:].split('|')]+['','']
            cu={'id':p[0],'group':cm['title'],'topic':p[1],'level':'masters','src':'','subj':'masters','review':'','notes':[],
                'lec':cl['id']}
            tps.append(cu); cl['u'].append({'id':p[0],'at':p[2]}); q=None
        elif cu and ln.startswith('R: '): cu['review']=ln[3:]
        elif cu and ln.startswith('N: '): cu['notes'].append(ln[3:])
        elif cu and ln.startswith('Q: '): q={'t':cu['id'],'q':ln[3:],'o':[],'a':None,'e':'','w':[]}; qs.append(q)
        elif q and ln.startswith('* '): q['a']=len(q['o']); q['o'].append(ln[2:])
        elif q and ln.startswith('- '): q['o'].append(ln[2:])
        elif q and ln.startswith('E: '): q['e']=ln[3:]
        elif q and ln.startswith('W: '): q['w'].append(ln[3:])
        else: errs.append((path,ln[:60]))
    for x in qs:
        if len(x['o'])!=5 or x['a'] is None: errs.append((path,'BADQ '+x['q'][:60]))
        if x['w']:
            if len(x['w'])!=4: errs.append((path,'BADW '+x['q'][:60])); x['w']=[]
            else: w=list(x['w']); w.insert(x['a'],''); x['w']=w
        if not x['w']: del x['w']
    return tps,qs,errs
for f in sorted(glob.glob(root+'/masters/*.txt')):
    t,q,e=parse_masters(f);T+=t;Q+=q;E+=e
for m in M:
    for i in [m['id']]+[l['id'] for l in m['l']]+[u['id'] for l in m['l'] for u in l['u']]:
        if not re.fullmatch(r'[\w-]+',i): E.append(('masters','BADID '+i+' (use letters, digits, - and _ only)'))
    for l in m['l']:
        bad=[x for x in l['x'] if x not in MX]
        if bad: E.append(('masters','NOEXPERT '+l['id']+' '+','.join(bad)))
        names=', '.join(MX[x]['name'] for x in l['x'] if x in MX)
        for u in l['u']:
            t=next(t for t in T if t['id']==u['id'])
            t['src']='Masters Series · '+(names+' · ' if names else '')+l['title']
            n=sum(1 for q in Q if q['t']==u['id'])
            if n!=5: print('MASTERS note: subtopic',u['id'],'has',n,'MCQs (5 expected)')
print('masters: %d topics, %d lectures, %d experts'%(len(M),sum(len(m['l']) for m in M),len(MX)))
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
W=[];cw=None
for f in sorted(glob.glob(root+'/written/*.txt')):
    for ln in open(f,encoding='utf8'):
        ln=ln.rstrip('\n')
        if not ln.strip(): continue
        if ln.startswith('@W '):
            p=[x.strip() for x in ln[3:].split('|')]
            cw={'id':p[0],'group':p[1],'marks':p[2],'seen':p[3],'q':'','o':[],'f':[]};W.append(cw)
        elif ln.startswith('@F '):
            fid=ln[3:].strip(); cw=next(w for w in W if w['id']==fid); cw['f']=[]
        elif ln.startswith('Q: '): cw['q']=ln[3:]
        elif ln.startswith('O: '): cw['o'].append(ln[3:])
        elif ln.startswith('F: '): cw['f'].append(ln[3:])
        else: E.append((f,ln[:60]))
wids=[w['id'] for w in W]
print('written',len(W),'dupW',set(i for i in wids if wids.count(i)>1),'noQ',[w['id'] for w in W if not w['q'] or not w['o']], E[-5:])
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import ideo as _ideo
GFIELDS=[('fn','Normal function'),('hist','Discovery and name'),('mut','The change in cancer'),
         ('mech','Mechanism'),('prog','Prognosis'),('tx','Targeted therapy'),
         ('phen','Effect on phenotype'),('freq','How common'),('note','Note')]
GKEYS={k for k,_ in GFIELDS}
C=[];cc=None;gene=None;BADG=[]
def _flush():
    global gene
    if gene is None: return
    recs=[r for r in (_ideo.resolve(t) for t in gene['loci']) if r]
    for t in gene['loci']:
        if not _ideo.resolve(t): BADG.append((gene['name'],t))
    body=gene.get('sum','')
    txt=' '.join([body]+[gene[k] for k,_ in GFIELDS if gene.get(k)])
    item=[gene['name'], txt, {'g':1,'loci':recs,'sum':body,
          'f':[[lab,gene[k]] for k,lab in GFIELDS if gene.get(k)],
          'loc':gene.get('loc') or _ideo.locus_text(recs)}]
    cc['s'][-1]['i'].append(item); gene=None
for f in sorted(glob.glob(root+'/collections/*.txt')):
    for ln in open(f,encoding='utf8'):
        ln=ln.rstrip('\n')
        if not ln.strip(): continue
        if ln.startswith('@C '):
            _flush(); p=[x.strip() for x in ln[3:].split('|')]; cc={'id':p[0],'title':p[1],'d':'','s':[]}; C.append(cc)
        elif ln.startswith('@g '):
            _flush(); p=[x.strip() for x in ln[3:].split('|')]
            gene={'name':p[0],'loci':[x.strip() for x in p[1].split(',')] if len(p)>1 and p[1] else []}
        elif ln.startswith('D: '): _flush(); cc['d']=ln[3:]
        elif ln.startswith('S: '): _flush(); cc['s'].append({'h':ln[3:],'i':[]})
        elif ln.startswith('I: '):
            _flush(); a,b=ln[3:].split(' :: ',1); cc['s'][-1]['i'].append([a,b])
        elif gene is not None and ':' in ln.split(' ',1)[0] and ln.split(':',1)[0] in GKEYS|{'sum','loc'}:
            k,v=ln.split(':',1); gene[k]=v.strip()
        else: E.append((f,ln[:60]))
_flush()
print('collections',len(C),sum(len(x['i']) for c in C for x in c['s']),'items','badloci',BADG[:8])
if len(sys.argv)>2:
    sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import figs as _figs
    FG=_figs.load(root); tid={t['id'] for t in T}; wid={w['id'] for w in W}
    print('figs',len(FG),'badref',[(g['id'],x) for g in FG for x in g['topics'] if x not in tid]+[(g['id'],x) for g in FG for x in g['written'] if x not in wid])
    import time as _t
    body={'topics':T,'questions':Q,'legacy':legacy,'written':W,'collections':C,'figs':FG,'ideo':_ideo.chrom_table(),'masters':M,'experts':MX}
    h=hashlib.sha1(json.dumps(body,sort_keys=True,ensure_ascii=False).encode()).hexdigest()[:12]
    prev={}
    try: prev=json.load(open(sys.argv[2]))
    except Exception: pass
    ver=prev.get('ver') if prev.get('hash')==h else int(_t.time())
    body['ver']=ver; body['hash']=h
    json.dump(body,open(sys.argv[2],'w'),ensure_ascii=False,separators=(',',':'))
    json.dump({'ver':ver,'hash':h,'questions':len(Q),'topics':len(T)},open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[2])),'version.json'),'w'))
