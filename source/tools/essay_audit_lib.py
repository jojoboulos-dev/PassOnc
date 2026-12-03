import re,glob
STOP=set('which their there these those other about after before being between during should would could where while within without patients patient children child years year table figure chapter months weeks associated include including increased decreased however because further therefore usually often common commonly may also have been with from that this than into such more most less least used using use well very many some each both only over under following based recent studies study shown demonstrated reported treatment therapy disease cases case clinical diagnosis management risk factors high low rate rates days dose doses given there when what will they them were has had are and the for not can all any per one two three'.split())
def toks(x): return [w.rstrip('s') if len(w)>5 else w for w in re.findall(r'[a-z0-9]+',x.lower()) if (len(w)>=4 or re.search(r'\d',w)) and w not in STOP]
def load():
    W={}
    for f in sorted(glob.glob('/home/claude/work/bank/written/*.txt')):
        cur=None
        for l in open(f):
            if l.startswith('@W '): cur=l[3:].split('|')[0].strip(); W[cur]={'q':'','o':[],'f':[]}
            elif l.startswith('@F '): cur=l[3:].strip(); W[cur]['f']=[]
            elif l.startswith('Q: '): W[cur]['q']=l[3:].strip()
            elif l.startswith('O: '): W[cur]['o'].append(l[3:].strip())
            elif l.startswith('F: '): W[cur]['f'].append(l[3:].strip())
    return W
