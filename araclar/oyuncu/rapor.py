"""python3 rapor.py out.json  -> her kume turu icin tekrar olcumu"""
import json,sys,collections
raw=open(sys.argv[1]).read(); d=json.JSONDecoder().raw_decode(raw)[0]
print('ms',d.get('ms')); print('hata',len(d['errs']),d['errs'][:4]); T=collections.Counter(); rows=[]
for r in d['res']:
    L=[q for q in r['log'] if q['t']!='card']; n=len(L); im=[tuple(q['k']) if not q.get('v') else tuple([q['v']]) for q in L]
    one=[k[0] for k in im if len(k)==1]; allk=[x for k in im for x in k]; c=collections.Counter(one)
    adj=sum(1 for a,b in zip(im,im[1:]) if set(a)&set(b)); near=sum(1 for i in range(n) for j in range(i+1,min(n,i+5)) if len(im[i])==1 and im[i]==im[j])
    anss=[q['a'] for q in L]; adja=sum(1 for a,b in zip(anss,anss[1:]) if a and a==b); adjs=sum(1 for a,b in zip(L,L[1:]) if a['s']==b['s'])
    dup=len(one)-len(set(one)); T.update(turs=1,q=n,img=len(one),dist=len(set(one)),adj=adj,near=near,adja=adja,adjs=adjs,dup=dup,cat=sum(q.get('cat',0) for q in L),kom=sum(q.get('kom',0) for q in L),aci=sum(bool(q.get('v')) for q in L))
    rows.append((len(set(allk)),max(c.values() or [0]),n,adj,near,dup,adja,r['c'],r['lv'],r['pool'],r['cand'],r['br'],r['n'],r['end']))
print(dict(T)); print('tekrar gorsel orani %.1f%%'%(100*T['dup']/max(1,T['img'])),'ort. farkli gorsel/tur %.1f'%(T['dist']/T['turs']),'ort soru %.1f'%(T['q']/T['turs']))
v=sorted(x[0] for x in rows); print('farkli eser dagilimi min/med/max',v[0],v[len(v)//2],v[-1],'| <=8:',sum(x<=8 for x in v),'<=12:',sum(x<=12 for x in v),'toplam tur',len(v))
print('ayni eser ayni turda en cok kac kez',collections.Counter(x[1] for x in rows)); 
print('farkli maxrep n adj near dup adjAns kume lv havuz aday dal'); 
for x in sorted(rows)[:int(sys.argv[2]) if len(sys.argv)>2 else 25]: print(*x)
if len(sys.argv)>3:
    for r in d['res']:
        if r['c']==sys.argv[3]: print(r['lv'],'SLAYT',r['sw']); [print('  ',q['t'],q['gk'],'|',q['s'],'|',q['k'],'|',q['a']) for q in r['log']]; break
