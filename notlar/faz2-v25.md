# SNT-SPT 101 — Faz 2 (v25): derin kadrolu kümeler — çalışma notu (2026-12-19)

## FAZ 2 TAMAM (2026-12-20) — v25
- Kaynak = GitHub `fehmicang/snt-spt-101` (Claude'a bağlı, push izni: add_repo push → git clone --depth 1 → commit + push). Commit 71919ef. atlas-bank.json kaldırıldı.
- Bölünmüş yapı: index.html (1,3 MB, motor) + data/katalog.js (window.CATALOG_DATA) + data/sorular-<dal>.js (window.BANKP concat; dallar mimari, resim, heykel, tasarim, sinema, animasyon, fotograf, sahne, yenimedya, genel — ilk alan etiketine göre). BANK_EXPORT=Object.assign({...},{questions:window.BANKP}). Script etiketleri ilk <script>'ten önce, GitHub'da ?v=25. Hepsi eşzamanlı yüklenir.
- Kurulum /home/claude/w/v25/build25.py <v24 index.html> out. Banka imzası v24 ile birebir (5261). Artifact (WEB=false) 1797746486-fa53, 12 dosya.
- Project boyut sınırı: uygulamanın tamamı Project'e sığmıyor (yalnız index.html, katalog.js, sorular-resim/sahne/yenimedya kaydedildi). GitHub tek kaynak.
- Sonraki partilerde yeni sorular data/sorular-<dal>.js'e, yeni eser/kişiler data/katalog.js'e; index.html'e yalnız motor kodu.

## Tasarım
- Her küme: `core` = c.a; `r2`/`r3` = genişletme. Kaynak: R25[id].only (elle sıralı liste) ya da otomatik havuz (aynı rol, aynı grup g/ce, çekirdeğin ortamı (w.m), görseli olan eser, yıl aralığı yr±25, R25.reg/yr filtresi), ünlülüğe göre sıralı (p.lv, eser sayısı). r2 = ilk %45 (3–10), r3 = kalan.
- Türler (K25): 'art' sanatçı kümesi (ren, postimp, cub; genişlemez), 'theme' tema kümesi (romland, romdrama, romvis, hudson, north; elle halka), varsayılan 'mov' akım kümesi.
- Oturum kadrosu `rosterFor(c, seviye)`: MIX25 = {1:[5,0,0],2:[5,0,0],3:[2,3,0],4:[1,3,1],5:[0,2,3],6:[0,1,4]} (çekirdek/ikinci/derin); her halkada önce görülmemiş (famStage düşük). Başlangıçta çekirdeğin hepsi tanınıyorsa 2 ikinci halka eklenir. Kadro `s.flow.ros`, `c.pids` oturumda buna eşitlenir (applyRos). Ana sorular tüm akımdan (c.allP).
- Slayt: halka etiketi; ipucu yazılmamış sanatçıda Wikipedia kısa biyografisi (wikiBio) ya da eser notu. Akım slaytında "Bu turda: … · N yeni sanatçı" ve katalog toplamı. Çekirdek için yazılmış "bu dört ressam" cümlesi kadro farklıysa gizlenir.
- Yeni akım kümeleri: rom-all "Romantizm (1780–1860)" (5/10/14), it-ren "İtalyan Rönesansı resmi (1420–1600)" (5/8/9). imp → "İzlenimcilik". Küme sayfasında tür rozeti, sıralama akım → tema → sanatçı, ilerleme tüm kadro üzerinden.

## Katalog ince kalan akımlar (Faz 2b içerik: yeni sanatçı + görselli eser gerekir)
fauve 0, ukiyo 0, cub 1, pop 1, neo 2, expr 2, abex 2, orient 2, sur 3; mimarlık kümelerinin çoğu 0–4; heykel, fotoğraf (press hariç), tasarım 0–3.

## learn25.js
```js
/* ================= v25 (Faz 2): deep-roster learning clusters — core → second ring → deep ring, rotated by level, unseen artists first ================= */
Object.assign(LT.tr,{rCore:'Çekirdek kadro',r2:'İkinci halka',r3:'Derin halka',rThis:'Bu turda',rNew:'yeni sanatçı',rAll:'Katalogda bu kümenin',rArt:'sanatçısı',kArt:'Sanatçı kümesi',kMov:'Akım kümesi',kTheme:'Tema kümesi',bioL:'Kısaca'});
Object.assign(LT.fr,{rCore:'Noyau',r2:'Deuxième cercle',r3:'Cercle profond',rThis:'Cette fois',rNew:'nouvel(s) artiste(s)',rAll:'Dans le catalogue, ce groupe compte',rArt:'artistes',kArt:'Groupe d\'artistes',kMov:'Groupe de mouvement',kTheme:'Groupe thématique',bioL:'En bref'});
Object.assign(LT.en,{rCore:'Core roster',r2:'Second ring',r3:'Deep ring',rThis:'This round',rNew:'new artist(s)',rAll:'In the catalogue this cluster has',rArt:'artists',kArt:'Artist cluster',kMov:'Movement cluster',kTheme:'Theme cluster',bioL:'In brief'});

/* cluster kinds: 'art' = a named handful of artists (no expansion), 'theme' = a slice of a movement with a curated ring, default = the movement itself (auto ring) */
const K25={ren:'art',postimp:'art',cub:'art',romland:'theme',romdrama:'theme',romvis:'theme',hudson:'theme',north:'theme'};
/* curated rings for clusters that share one group with siblings (slugs; order = ring 2 first, then deep) */
const R25={
 romland:{only:['ivan-aivazovsky','johan-christian-dahl','adolph-tidemand-hans-gude','thomas-cole','carl-spitzweg','francis-danby']},
 romdrama:{only:['anne-louis-girodet','antoine-jean-gros','paul-delaroche','karl-bryullov','horace-vernet','ary-scheffer','theodore-chasseriau']},
 romvis:{only:['john-martin','francis-danby','philipp-otto-runge','joseph-wright-of-derby','caspar-david-friedrich']},
 hudson:{only:['asher-brown-durand']},
 north:{only:['hans-holbein-the-younger','rogier-van-der-weyden','limbourg-brothers','lucas-cranach-the-elder','hans-memling','quentin-matsys','matthias-grunewald','robert-campin','hugo-van-der-goes','albrecht-altdorfer']},
 'it-ren':{only:['michelangelo','titian','andrea-mantegna','giovanni-bellini','fra-angelico','paolo-uccello','paolo-veronese','giorgione','tintoretto','domenico-ghirlandaio','andrea-del-verrocchio','correggio','agnolo-bronzino','parmigianino','pontormo','sofonisba-anguissola','giuseppe-arcimboldo']},
 bar:{reg:['europe'],yr:[1580,1700]},
 roc:{yr:[1700,1790]}
};
/* new movement clusters (the whole movement, not a handful) */
const NEW25=[
 {id:'rom-all',g:'romanticism',yr:'1780–1860',rep:'w:liberty-leading-the-people',after:'romland',
  a:['caspar-david-friedrich','j-m-w-turner','eugene-delacroix','francisco-goya','theodore-gericault'],sig:{},
  n:{tr:'Romantizm (1780–1860)',fr:'Le romantisme (1780–1860)',en:'Romanticism (1780–1860)'},
  i:{tr:'Romantizm, Aydınlanma\'nın akıl ve düzen inancına karşı duyguyu, hayal gücünü ve bireyi öne çıkaran bir akımdır. Resimde fırtınalı doğa, tarih ve savaş dramları, kâbuslar ve ulusal kimlik arayışı olarak görünür. Bu küme akımın tamamıdır: ilk turlarda en bilinen ressamlarla başlar, seviye yükseldikçe daha az tanınan isimlere geçer.',
     fr:'Le romantisme oppose à la confiance des Lumières dans la raison et l\'ordre l\'émotion, l\'imagination et l\'individu. En peinture, il prend la forme de la nature déchaînée, des drames de l\'histoire et de la guerre, des cauchemars et de la quête d\'identité nationale. Ce groupe couvre tout le mouvement : il commence par les peintres les plus connus et passe à des noms moins célèbres quand le niveau monte.',
     en:'Romanticism set feeling, imagination and the individual against the Enlightenment\'s faith in reason and order. In painting it shows up as stormy nature, dramas of history and war, nightmares and the search for national identity. This cluster covers the whole movement: it starts with the best-known painters and moves to less famous names as your level rises.'},
  d:[],
  sum:{tr:'Romantizm tek bir üslup değil, ortak bir tavırdır: kural yerine duygu, akıl yerine hayal gücü. Manzarada Friedrich ve Turner, tarih resminde Delacroix ve Géricault, kâbusta Goya ve Füssli bu tavrın farklı yüzleridir. Ardından gelen Realizm bu coşkuya karşı sıradan hayata döndü.',
       fr:'Le romantisme n\'est pas un style mais une attitude commune : l\'émotion plutôt que la règle, l\'imagination plutôt que la raison. Friedrich et Turner dans le paysage, Delacroix et Géricault dans la peinture d\'histoire, Goya et Füssli dans le cauchemar en sont les visages. Le réalisme qui suit revient, contre cet élan, à la vie ordinaire.',
       en:'Romanticism is not one style but a shared attitude: feeling over rules, imagination over reason. Friedrich and Turner in landscape, Delacroix and Géricault in history painting, Goya and Fuseli in nightmare are its different faces. Realism, which followed, turned against this fervour towards ordinary life.'},
  thumb:'https://commons.wikimedia.org/wiki/Special:FilePath/Eug%C3%A8ne%20Delacroix%20-%20Le%2028%20Juillet.%20La%20Libert%C3%A9%20guidant%20le%20peuple.jpg?width=800'},
 {id:'it-ren',g:'eu-ren',g0:'renaissance',yr:'1420–1600',rep:'w:primavera',after:'ren',
  a:['masaccio','sandro-botticelli','piero-della-francesca','leonardo-da-vinci','raphael'],sig:{},
  n:{tr:'İtalyan Rönesansı resmi (1420–1600)',fr:'La peinture de la Renaissance italienne (1420–1600)',en:'Italian Renaissance painting (1420–1600)'},
  i:{tr:'15. yüzyılın başında Floransa\'da ressamlar doğrusal perspektifi, anatomiyi ve Antik Roma\'nın biçimlerini resme taşıdı. Akım Floransa\'dan Roma\'ya ve Venedik\'e yayıldı; 16. yüzyılda Maniyerizm bu dengeyi bilerek bozdu. Bu küme yalnız dört büyük ustayla sınırlı değil: seviye yükseldikçe Mantegna, Bellini, Uccello, Pontormo gibi isimlere geçer.',
     fr:'Au début du XVe siècle, à Florence, les peintres introduisent la perspective linéaire, l\'anatomie et les formes de la Rome antique. Le mouvement gagne Rome et Venise ; au XVIe siècle, le maniérisme rompt volontairement cet équilibre. Ce groupe ne se limite pas aux quatre grands maîtres : quand le niveau monte, il passe à Mantegna, Bellini, Uccello ou Pontormo.',
     en:'In early 15th-century Florence painters brought linear perspective, anatomy and the forms of ancient Rome into painting. The movement spread to Rome and Venice; in the 16th century Mannerism deliberately broke its balance. This cluster is not limited to the four great masters: as your level rises it moves on to Mantegna, Bellini, Uccello or Pontormo.'},
  d:[],
  sum:{tr:'İtalyan Rönesansı resmi iki yüz yılda Masaccio\'nun ağır, heykelsi figürlerinden Venedik\'in renk ve ışık resmine, oradan Maniyerizmin uzamış bedenlerine uzanan bir yoldur. Perspektif ve oran bilgisi dört yüzyıl boyunca Avrupa akademilerinin temeli oldu.',
       fr:'La peinture de la Renaissance italienne va en deux siècles des figures lourdes et sculpturales de Masaccio à la couleur et à la lumière de Venise, puis aux corps étirés du maniérisme. Sa science de la perspective et des proportions fonde les académies européennes pendant quatre siècles.',
       en:'In two centuries Italian Renaissance painting runs from Masaccio\'s heavy, sculptural figures to the colour and light of Venice, then to the elongated bodies of Mannerism. Its knowledge of perspective and proportion became the basis of European academies for four centuries.'},
  thumb:'https://commons.wikimedia.org/wiki/Special:FilePath/Botticelli-primavera.jpg?width=800'}
];
/* renamed: the impressionism cluster becomes the movement itself */
const REN25={imp:{tr:'İzlenimcilik',fr:'L\'impressionnisme',en:'Impressionism'}};

(function(){
  Object.keys(REN25).forEach(id=>{ if(CL[id]) CL[id].n=REN25[id]; });
  NEW25.forEach(c0=>{ if(CL[c0.id]) return; const c=Object.assign({},c0); if(!EG[c.g]&&c.g0) c.g=c.g0; delete c.g0;
    const sib=CL[c.after]; if(sib){ ['br','art','region'].forEach(k=>{ if(sib[k]!==undefined&&c[k]===undefined) c[k]=sib[k]; }); }
    c.pids=c.a.map(a=>'p:'+a).filter(p=>EP[p]); if(c.pids.length<4) return;
    const i=LEARN.clusters.findIndex(x=>x.id===c.after); LEARN.clusters.splice(i<0?LEARN.clusters.length:i,0,c); CL[c.id]=c;
    if(c.sum) SUM10[c.id]=c.sum; if(c.thumb) CL_THUMB[c.id]=c.thumb; });
})();

/* ---------- rings ---------- */
function yrSpan(c){ const ys=String(c.yr||'').match(/\d{3,4}/g)||[]; if(!ys.length) return [-1e9,1e9]; const a=+ys[0], b=ys.length>1?+ys[ys.length-1]:(/–\s*$/.test(c.yr)?2100:a); return [a-25,b+25]; }
function wFitsG(w,g){ return !!w&&((w.g||[]).includes(g)||w.ce===g||(w.tp||[]).includes(g)); }
function buildRings(c){ if(c._r25) return c._r25; const core=c.a.map(a=>'p:'+a).filter(p=>EP[p]);
  const kind=K25[c.id]||'mov'; const R=R25[c.id]||{}; let ext=[];
  if(kind!=='art'){
    if(R.only){ ext=R.only.map(a=>'p:'+a).filter(p=>EP[p]&&!core.includes(p)&&imgWorks(p).length); }
    else { const roles=new Set(core.map(p=>EP[p].role)); const media=new Set(core.flatMap(p=>EP[p].w.map(id=>EW[id]).filter(w=>w&&wFitsG(w,c.g)).map(w=>w.m)));
      const [y0,y1]=R.yr?[R.yr[0],R.yr[1]]:yrSpan(c);
      ext=CAT.people.filter(p=>!core.includes(p.id)&&roles.has(p.role)&&p.w.some(id=>{ const w=EW[id]; return wFitsG(w,c.g)&&wImgOK(w)&&(!media.size||media.has(w.m))&&(w.y==null||(w.y>=y0&&w.y<=y1))&&(!R.reg||R.reg.includes(w.r)); }))
        .sort((a,b)=>(a.lv||3)-(b.lv||3)||b.w.length-a.w.length||(a.y||0)-(b.y||0)).map(p=>p.id); } }
  const n=ext.length; const k2=n<=4?n:Math.min(10,Math.max(3,Math.ceil(n*0.45)));
  c._r25={kind,core,r2:ext.slice(0,k2),r3:ext.slice(k2)}; c.allP=core.concat(ext); return c._r25; }
function ringOf(c,pid){ const R=buildRings(c); return R.core.includes(pid)?0:R.r2.includes(pid)?2:R.r3.includes(pid)?3:0; }
function byFresh(list){ return shuffle(list.slice()).sort((a,b)=>famStage(a)-famStage(b)); }
/* how many artists to take from each ring at each level (1 Beginner … 6 Obsessed) */
const MIX25={1:[5,0,0],2:[5,0,0],3:[2,3,0],4:[1,3,1],5:[0,2,3],6:[0,1,4]};
function rosterFor(c,L){ const R=buildRings(c); const tot=R.core.length+R.r2.length+R.r3.length; const N=Math.min(tot,(L||3)<=2?Math.max(4,R.core.length):5);
  if(R.kind==='art'||(!R.r2.length&&!R.r3.length)) return R.core.slice();
  let mix=(MIX25[clampL(L||3)]||MIX25[3]).slice();
  /* beginners who already recognise the whole core get two second-ring artists */
  if(mix[0]>=5&&R.core.every(p=>famStage(p)>=2)) mix=[Math.max(2,N-2),2,0];
  const pools=[byFresh(R.core),byFresh(R.r2),byFresh(R.r3)]; const out=[];
  mix.forEach((k,i)=>{ out.push(...pools[i].slice(0,k)); pools[i]=pools[i].slice(k); });
  /* fill from neighbouring rings: deeper first at high levels, shallower first otherwise */
  const order=(L||3)>=5?[2,1,0]:[0,1,2];
  while(out.length<N){ const i=order.find(j=>pools[j].length); if(i===undefined) break; out.push(pools[i].shift()); }
  /* the cluster always needs at least one familiar anchor below the deep levels */
  return out.slice(0,N).sort((a,b)=>(EP[a].y||0)-(EP[b].y||0)); }
function applyRos(){ const s=S.session; if(!s||!s.flow) return; const c=CL[s.flow.cl]; if(!c) return; buildRings(c);
  const ok=(s.flow.ros||[]).filter(p=>EP[p]); if(ok.length>=3) c.pids=ok; }
LEARN.clusters.forEach(buildRings);

/* start of a cluster session: choose the roster for this round */
{ const st=startTopic; startTopic=function(topic){ const r=st(topic); try{ const s=S.session; if(s&&s.flow&&!s.flow.stage&&!s.flow.ros&&CL[s.flow.cl]){ const c=CL[s.flow.cl]; const L=curLevel(topic);
      s.flow.ros=rosterFor(c,L); s.flow.lv=L; c.pids=s.flow.ros; save(); if(V.view==='slides') render(); } }catch(e){ if(window.console) console.warn('ros25',e); } return r; }; }
/* whole movement for the main questions; the round's roster for the slides, warm-up and checks */
matchesTopic=(mt=>function(q,topic){ if(topic&&topic.startsWith('k:')&&CL[topic.slice(2)]&&!(q.type==='card'||q.flow)){ const c=CL[topic.slice(2)]; buildRings(c); const pid=qPid(q); if(pid) return c.allP.includes(pid); } return mt(q,topic); })(matchesTopic);
wFits=(wf=>function(w,t){ if(t&&t.startsWith('k:')&&CL[t.slice(2)]){ const c=CL[t.slice(2)]; buildRings(c); if(w.c&&c.allP.includes(w.c[0])) return true; } return wf(w,t); })(wFits);
focusPids=function(t){ const s=S.session; if(s&&s.flow&&s.topic===t&&CL[s.flow.cl]){ applyRos(); return CL[s.flow.cl].pids; } if(t&&t.startsWith('k:')&&CL[t.slice(2)]){ const c=CL[t.slice(2)]; buildRings(c); return c.allP; } return null; };
{ const bf=beginFlow; beginFlow=function(){ applyRos(); return bf(); }; }

/* intro texts written for the core ("these four painters…") are not shown when the round uses other artists */
const CNT25=/(^|\s)(Bu|Ces|These)\s+(üç|dört|beş|altı|trois|quatre|cinq|six|three|four|five|six)\b/i;
function introFor(c,lg){ const t=c.i[lg]||c.i.en; const R=buildRings(c); const same=c.pids.length===R.core.length&&c.pids.every(p=>R.core.includes(p)); if(same) return t;
  return (t.match(/[^.!?]+[.!?]+(\s|$)/g)||[t]).filter(x=>!CNT25.test(x)).join('').trim()||t; }
function ringPill(c,pid){ const r=ringOf(c,pid); return `<span class="pill r25 r${r}">${esc(LX(r===0?'rCore':r===2?'r2':'r3'))}</span>`; }
function rosterLine(c){ const R=buildRings(c); if(R.kind==='art'||(!R.r2.length&&!R.r3.length)) return '';
  const nNew=c.pids.filter(p=>famStage(p)===0).length; const rs=[...new Set(c.pids.map(p=>ringOf(c,p)))].sort().map(r=>LX(r===0?'rCore':r===2?'r2':'r3')).join(' + ');
  return `<p class="note ros25"><b>${esc(LX('rThis'))}:</b> ${esc(rs)}${nNew?` · ${nNew} ${esc(LX('rNew'))}`:''}<br>${esc(LX('rAll'))} ${R.core.length+R.r2.length+R.r3.length} ${esc(LX('rArt'))}: ${esc(LX('rCore'))} ${R.core.length} · ${esc(LX('r2'))} ${R.r2.length} · ${esc(LX('r3'))} ${R.r3.length}</p>`; }

/* slides: ring tag on every artist slide; deep-ring artists without a written clue get a short Wikipedia bio (or the work's own note) */
{ const rs=renderSlides; renderSlides=function(){ applyRos(); rs(); try{ const s=S.session; const c=s&&s.flow&&CL[s.flow.cl]; if(!c||V.view!=='slides') return; const lg=S.lang;
    const sl=slideList(c); const i=Math.max(0,Math.min(sl.length-1,s.flow.i||0)); const x=sl[i]; const qb=document.querySelector('main.slides .qbody'); if(!qb) return;
    if(x.k==='mov'){ const ex=qb.querySelector('p.exp'); if(ex) ex.innerHTML=rich(introFor(c,lg),lg); const ch=qb.querySelector('.chips'); if(ch) ch.insertAdjacentHTML('afterend',rosterLine(c)); }
    else if(x.k==='art'){ const h=qb.querySelector('h1.qtitle'); const R=buildRings(c); if(h&&R.kind!=='art'&&(R.r2.length||R.r3.length)) h.insertAdjacentHTML('afterend',`<div class="vtag">${ringPill(c,x.p)}</div>`);
      if(!HINT[x.p]&&h){ const w=sigWork(c,x.p)||EW[(EP[x.p].w||[])[0]]; const bio=BIO[x.p+'|'+lg]; let t='';
        if(bio) t=bio; else { if(bio===undefined&&WEB) wikiBio(x.p,lg).then(b=>{ if(b&&V.view==='slides') render(); }); t=w?wExp(w,lg):''; }
        if(t){ const anchor=qb.querySelector('.vtag')||h; anchor.insertAdjacentHTML('afterend',`<p class="exp bio25"><strong>${esc(LX('bioL'))}:</strong> ${esc(String(t).replace(/<[^>]+>/g,''))}</p>`); } } } }catch(e){ if(window.console) console.warn('slides25',e); } }; }

/* cluster cards: kind badge + whole roster progress */
clCard=(cc=>function(c){ let h=cc(c); try{ const R=buildRings(c); const n=c.allP.length, r=c.allP.filter(p=>famStage(p)>=2).length;
    h=h.replace(/<span class="mono">\d+\/\d+<\/span>/,`<span class="mono">${r}/${n}</span>`);
    const lab=R.kind==='art'?LX('kArt'):R.kind==='theme'?LX('kTheme'):LX('kMov');
    h=h.replace('<span class="clt">',`<span class="clt"><em class="clkind k-${R.kind}">${esc(lab)}</em>`); }catch(e){} return h; })(clCard);
/* within each branch: movement clusters first, then themes, then artist clusters */
{ const KO={mov:0,theme:1,art:2}; const idx=new Map(LEARN.clusters.map((c,i)=>[c.id,i]));
  LEARN.clusters.sort((a,b)=>(KO[buildRings(a).kind]-KO[buildRings(b).kind])||(idx.get(a.id)-idx.get(b.id))); }
{ const st=document.createElement('style'); st.textContent=`.clkind{display:block;font-style:normal;font-size:10px;letter-spacing:.06em;text-transform:uppercase;opacity:.75;margin-bottom:2px}.clkind.k-art{color:#BA7517}.clkind.k-theme{color:#1D9E75}
.pill.r25{font-size:11px}.pill.r25.r2{background:#E6F1FB;color:#185FA5}.pill.r25.r3{background:#EEEDFE;color:#3C3489}.ros25{margin-top:8px;line-height:1.5}.bio25{font-size:15px}`; document.head.appendChild(st); }
applyRos();
```
