import re,random
random.seed(7)
src=open('/home/claude/work/bank/collections/c1.txt').read().split('\n')
cols=[];cur=None;sec=None
for l in src:
    if l.startswith('@C '): cid,title=[x.strip() for x in l[3:].split('|')]; cur={'id':cid,'title':title,'secs':[]}; cols.append(cur)
    elif l.startswith('S:'): sec={'name':l[2:].strip(),'items':[]}; cur['secs'].append(sec)
    elif l.startswith('I:') and '::' in l:
        a,b=l[2:].split('::',1); sec['items'].append((a.strip(),b.strip()))
SKIP={'col-markers','col-ddx','col-lung'}  # reasoning/ddx lists: labels are presentations, not answers
NOUN={'col-risk':'disease','col-targeted':'drug or drug class','col-age':'tumour','col-srbct':'tumour','col-molecular':'entity','col-pathognomonic':'sign or finding'}
def mask(label,content):
    words=[w for w in re.findall(r'[A-Za-z0-9\-]{4,}',label)]
    for w in sorted(set(words),key=len,reverse=True):
        content=re.sub(re.escape(w),'…',content,flags=re.I)
    return content
out=[];n=0
for c in cols:
    if c['id'] in SKIP: continue
    items=[it for s in c['secs'] for it in s['items']]
    qs=[]
    for s in c['secs']:
        pool=s['items'] if len(s['items'])>=5 else items
        for lab,con in s['items']:
            m=mask(lab,con)
            if m.count('…')>3 or len(m)<25: continue
            if len(m)>260: m=m[:257].rsplit(' ',1)[0]+'…'
            others=[x for x,_ in pool if x!=lab]
            if len(others)<4: others=[x for x,_ in items if x!=lab]
            ds=random.sample(others,4)
            if c['id']=='col-pathognomonic':
                qs.append((f'[{c["title"]}] Which sign or finding points most strongly to: "{m}"',lab,ds,f'{lab} — {con}')); continue
            qs.append((f'[{c["title"]}] Which {NOUN.get(c["id"],"entity")} matches: "{m}"',lab,ds,f'{lab} — {con}'))
    if not qs: continue
    out.append(f'@T coldrill-{c["id"][4:]} | Collections drills | {c["title"]} — matching drill | easy | Built from the Collections section (Lanzkowsky-based)')
    out.append(f'R: Matching drill generated from the "{c["title"]}" collection: each question gives a description (with the answer\'s own name masked as …) and asks which item it belongs to. Open the Collections mode to revise the full comparison table.')
    for st,a,ds,e in qs:
        out+= [f'Q: {st}', f'* {a}']+[f'- {d}' for d in ds]+[f'E: {e}']
        n+=1
    out.append('')
open('/home/claude/work/bank/zz_coldrills.txt','w').write('\n'.join(out))
print(n)
