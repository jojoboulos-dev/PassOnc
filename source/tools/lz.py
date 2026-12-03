import pickle,sys
S,df=pickle.load(open('/tmp/lanz_idx.pkl','rb'))
a,b=int(sys.argv[1]),int(sys.argv[2]); w=int(sys.argv[3]) if len(sys.argv)>3 else 260
for i in range(a,b): 
    s=S[i]
    if 'Lanzkowsky’s Manual' in s[:40] or s.startswith('DOI'): continue
    print(i,s[:w])
