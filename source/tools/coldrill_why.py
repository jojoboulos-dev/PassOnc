import sys,re
p=sys.argv[1]
L=open(p,encoding='utf8').read().split('\n')
t=None;m={}
col={};c=None
for l in open(sys.argv[2],encoding='utf8'):
    l=l.rstrip('\n')
    if l.startswith('@C '): c=l[3:].split('|')[1].strip(); col[c]={}
    elif l.startswith('I: ') and c: a,_,d=l[3:].partition(' :: '); col[c][a.strip()]=d.strip()
for l in L:
    if l.startswith('@T '):
        pp=[x.strip() for x in l[3:].split('|')]; t=pp[0]; m[t]=dict(col[pp[2].replace(' — matching drill','')])
    if l.startswith('E: '):
        a,_,d=l[3:].partition(' — '); m[t].setdefault(a,d.strip())
def stemtarget(q):
    r=re.search(r'"(.*)"',q); return r.group(1).rstrip('.') if r else ''
def low(s): return s[0].lower()+s[1:] if s and not s[:2].isupper() else s
def line(t,o,q):
    d=m[t].get(o)
    if d is None: return None
    d=d.rstrip('.')
    if o=='Memory trick':
        return f"A mnemonic is not a tumour, so it cannot carry these features. The mnemonic lists the small round blue cell tumours: {d}."
    if t=='coldrill-risk': return f"This risk scheme is not the one used for {o}. {o} is stratified by: {d}."
    if t=='coldrill-targeted': return f"These drugs do not act on {o}. The agents for {o} are: {d}."
    if t=='coldrill-age': return f"This age pattern is not the one for {o}. {o}: {d}."
    if t=='coldrill-srbct' and ans=='Memory trick': return f"The quoted text is the LEMON-W mnemonic for the whole group, not the features of one tumour. {o}: {d}."
    if t=='coldrill-srbct': return f"These features do not fit {o}. {o}: {d}."
    if t=='coldrill-molecular': return f"These lesions are not the hallmarks of {o}. {o} hallmarks: {d}."
    if t=='coldrill-pathognomonic':
        st=CUR.rstrip('.')
        return f"{o} is not the sign that points to this ({st}). {o} points to: {d}."
    raise SystemExit('topic '+t)
out=[];t=None;q=None;opts=[];ans=None;n=0;miss=[]
for l in L:
    if l.startswith('@T '): t=l[3:].split('|')[0].strip()
    if l.startswith('Q: '): q=l[3:];opts=[];ans=None
    elif l.startswith('* '): ans=l[2:]
    elif l.startswith('- ') and q: opts.append(l[2:])
    if l.startswith('W: '): continue
    out.append(l)
    if l.startswith('E: ') and q:
        CUR=l[3:].partition(' — ')[2].strip()
        ws=[line(t,o,q) for o in opts]
        if None in ws: miss.append((t,q[:60])); raise SystemExit(miss)
        out+=['W: '+w for w in ws]; n+=1
open(p,'w',encoding='utf8').write('\n'.join(out))
print('rewrote',n,'missing',miss)
