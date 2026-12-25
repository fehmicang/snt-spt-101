import re,os
D=os.path.dirname(os.path.abspath(__file__)); LG=('tr','fr','en')
def rd(f): return open(f'{D}/{f}',encoding='utf8').read()
def clusters():
    out=[]
    for blk in rd('clusters17.txt').split('\n@'):
        L=blk.strip().lstrip('@').split('\n'); id,g,yr,rep,reg,core=L[0].split('|')
        c={'id':id,'g':g,'yr':yr,'rep':rep,'region':reg,'core':['w:'+x for x in core.split(',')]}; T={}
        for l in L[1:]:
            if not l.strip(): continue
            k,v=l.split(': ',1)
            if '.' in k: a,lg=k.split('.'); T.setdefault(a,{})[lg]=v
            else: T[k]='w:'+v
        for a in ('i','d','h1','t1','h2','t2','s'): assert set(T[a])==set(LG),(id,a)
        c['i']=T['i']; c['d']=[T['d']]; c['sum']=T['s']; c['cs']=[{'h':T['h1'],'t':T['t1'],'w':T['w1']},{'h':T['h2'],'t':T['t2'],'w':T['w2']}]
        out.append(c)
    return out
def notes(): return {'w:'+p[0]:dict(zip(LG,p[1:])) for p in (l.split('|') for l in rd('notes17.txt').strip().split('\n'))}
def info(): return {p[0]:dict(zip(('yr',)+LG,p[1:])) for p in (l.split('|') for l in rd('info17.txt').strip().split('\n'))}
