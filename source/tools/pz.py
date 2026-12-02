import re,sys
t=open(sys.argv[1]).read()
pat=re.compile(sys.argv[2],re.I); cap=int(sys.argv[3]) if len(sys.argv)>3 else 12000
out=[];n=0
for p in t.split('\n'):
    if len(p)>120 and pat.search(p):
        s=p[:900]; out.append(s); n+=len(s)
        if n>cap: break
print('\n'.join(out))
