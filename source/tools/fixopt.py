# usage: fixopt.py key|old|new ...
import glob,json,sys
d=json.load(open('/home/claude/work/data.json'));Q={q['k']:q for q in d['questions']}
for arg in sys.argv[1:]:
    k,a,b=arg.split('|')
    stem=Q[k]['q'];done=False
    for f in glob.glob('/home/claude/work/bank/**/*.txt',recursive=True):
        s=open(f).read();i=s.find('Q: '+stem+'\n')
        if i<0: continue
        j=s.find('\nE:',i);blk=s[i:j]
        if ('\n- '+a+'\n') in blk+'\n':
            t=(blk+'\n').replace('\n- '+a+'\n','\n- '+b+'\n',1)[:-1]
            open(f,'w').write(s[:i]+t+s[j:]);done=True;break
    print('ok' if done else 'MISS',k)
