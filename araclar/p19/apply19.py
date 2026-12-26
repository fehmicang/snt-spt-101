import re,subprocess,os
D=os.path.dirname(os.path.abspath(__file__)); REPO=os.path.abspath(D+'/../..')
h=subprocess.run(['git','-C',REPO,'show','21aa559:index.html'],capture_output=True,check=True).stdout.decode('utf8')
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:90]); h=h.replace(a,b)
j=open(D+'/learn31.js',encoding='utf8').read().replace('/*__DATA19__*/null',open(D+'/data19.json',encoding='utf8').read())
# question file, versions
r('<script src="data/sorular-heykel.js?v=30"></script>','<script src="data/sorular-heykel.js?v=30"></script><script src="data/sorular-baski.js?v=30"></script>')
h=h.replace('?v=30"','?v=31"'); r("APP_VER='v30'","APP_VER='v31'")
# "print" as a field of its own: medium tag, topic, visual arts row, cluster branch
r("const MED_TAG={painting:'painting',","const MED_TAG={painting:'painting',print:'print',")
r("['sculpture','Heykel','Sculpture','Sculpture','history of sculpture worldwide'],","['print','Baskı sanatları','Estampe et gravure','Printmaking','history of printmaking worldwide: woodcut, engraving, etching, lithography, ukiyo-e, screenprint'],['sculpture','Heykel','Sculpture','Sculpture','history of sculpture worldwide'],")
r("k:['painting','design']","k:['painting','print','design']")
r("['painting',3,'Resim, çizim, baskı','Peinture, dessin, gravure','Painting, drawing, printmaking']","['painting',3,'Resim ve çizim','Peinture et dessin','Painting & drawing'],['print',3,'Baskı sanatları','Estampe et gravure','Printmaking']")
# the v30 cluster engine for any branch in PMB
r("const isPM=c=>isTrad(c)&&(c.br==='photo'||c.br==='newmedia');","const PMB=['photo','newmedia','print']; const isPM=c=>isTrad(c)&&PMB.includes(c.br);")
r("(z.m||[]).some(m=>m==='photo'||m==='newmedia')","(z.m||[]).some(m=>PMB.includes(m))")
r("(w.m==='photo'||w.m==='newmedia')","PMB.includes(w.m)",2)
r("const dist=sample([d-30,d-20,d-10,d+10,d+20,d+30].filter(x=>x>=(br==='photo'?1820:1950)&&x<=2020),3);","const st=br==='print'&&w.y<1800?3:1; const dist=sample([-3,-2,-1,1,2,3].map(k=>d+k*10*st).filter(x=>x>=(br==='print'?1400:br==='photo'?1820:1950)&&x<=2020),3);")
m='/* ================= boot ================= */'; r(m,j+'\n'+m)
open(REPO+'/index.html','w',encoding='utf8').write(h); print(len(h))
