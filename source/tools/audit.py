import re,sys,glob,collections,json
W='/home/claude/work/'
CH={**{str(n):W+f'ch{n}.txt' for n in range(15,34) if n!=22},'22':W+'ch22b.txt','34':W+'ch34.txt',**{str(n):W+f'hm/ch{n}.txt' for n in [1,2,3,4,5,6,7,8,9,10,11,12,13,14,35]}}
MAP={'15':['15_histio','15b'],'16':['16_lpd'],'17':['17'],'18':['18'],'19':['19'],'20':['20'],'21':['20'],'22':['22'],'23':['23'],'24':['24','23b'],'25':['25'],'26':['26','25b'],'27':['27','25b'],'28':['28'],'29':['28_29','31b'],'30':['30'],'31':['31'],'32':['31'],'33':['31','33'],'34':['34'],
'2':['heme/02'],'3':['heme/03'],'4':['heme/04'],'5':['heme/05'],'6':['heme/06'],'7':['heme/07'],'8':['heme/08'],'9':['heme/09'],'10':['heme/10'],'11':['heme/11'],'12':['heme/12'],'13':['heme/13'],'14':['heme/14'],'35':['heme/35'],'1':['heme/']}
def toks(t): return re.findall(r"[A-Za-z][A-Za-z0-9\-]{3,}",t)
docfreq=collections.Counter()
chtok={}
for c,p in CH.items():
    t=open(p).read(); ref=t.find('Further reading'); t=t[:ref] if ref>0 else t
    ws=[w for w in toks(t)]; chtok[c]=(t,collections.Counter(w.lower() for w in ws),ws)
    for w in set(x.lower() for x in ws): docfreq[w]+=1
AUTH=set()
allbank=' '.join(open(f).read() for f in glob.glob(W+'bank/**/*.txt',recursive=True)).lower()
def run(c):
    t,cnt,ws=chtok[c]
    files=[f for pre in MAP[c] for f in glob.glob(W+'bank/'+pre+'*.txt')]
    bank=' '.join(open(f).read() for f in files).lower()
    miss=[]
    for w,n in cnt.most_common():
        if n<2 or docfreq[w]>4 or len(w)<5: continue
        orig=[x for x in ws if x.lower()==w]
        tech=any(re.search(r'[0-9]|[a-z][A-Z]|^[A-Z]{2,}',x) for x in orig) or re.search(r'(emia|aemia|osis|itis|oma|omas|mab|nib|ase|cyte|cytes|blast|penia|pathy|plasia|trophy|lysis|genic|cillin|mycin|zole|vir|platin|rubicin|tide|ine)$',w) or (sum(1 for x in orig if x[0].isupper())>=max(2,len(orig)*0.8) and w not in AUTH)
        if not tech: continue
        stem=w[:-1] if w.endswith('s') else w
        if stem in bank or w in allbank and docfreq[w]<=1 and False: continue
        if stem in bank: continue
        miss.append((w,n))
    return files,miss
if __name__=='__main__':
    c=sys.argv[1]; files,miss=run(c)
    t=chtok[c][0]
    print('files',[f.split('/')[-1] for f in files],'missing',len(miss))
    for w,n in miss[:int(sys.argv[2]) if len(sys.argv)>2 else 60]:
        i=t.lower().find(w); s=t[max(0,i-60):i+70].replace('\n',' ')
        print(f'{w}({n}): …{s}…')
