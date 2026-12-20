/* ================= v27 (Parti 15): world sculpture traditions — work-based "tradition" clusters (slides are works, not artists) ================= */
const DATA15=/*__DATA15__*/null;
Object.assign(LT.tr,{kTrad:'Gelenek kümesi',twOf:'Eser',twMat:'Malzeme',twPlace:'Yer',qTrad:'Bu eser hangi geleneğe ya da döneme ait?',qCent:'Slaytta gördüğün bu eser hangi yüzyılda yapıldı?',qMat:'Slaytta gördüğün bu eser hangi malzemeden yapıldı?',qOddW:'Hangisi bu kümenin eserlerinden biri değil?',twSeen:'görüldü',twMore:'Daha fazla bilgi',twAll:'Bu kümenin bütün eserleri',twWorks:'eser',twNew:'yeni eser'});
Object.assign(LT.fr,{kTrad:'Groupe de tradition',twOf:'Œuvre',twMat:'Matériau',twPlace:'Lieu',qTrad:'À quelle tradition ou période appartient cette œuvre ?',qCent:'De quel siècle date cette œuvre vue sur les diapositives ?',qMat:'En quel matériau est faite cette œuvre vue sur les diapositives ?',qOddW:'Laquelle de ces œuvres n\'appartient pas à ce groupe ?',twSeen:'vues',twMore:'En savoir plus',twAll:'Toutes les œuvres du groupe',twWorks:'œuvres',twNew:'nouvelle(s)'});
Object.assign(LT.en,{kTrad:'Tradition cluster',twOf:'Work',twMat:'Material',twPlace:'Place',qTrad:'Which tradition or period does this work belong to?',qCent:'In which century was this work from the slides made?',qMat:'What is this work from the slides made of?',qOddW:'Which of these works does not belong to this cluster?',twSeen:'seen',twMore:'Learn more',twAll:'All works in this cluster',twWorks:'works',twNew:'new'});
const MAT15={stone:{tr:'Taş',fr:'Pierre',en:'Stone'},limestone:{tr:'Kireçtaşı',fr:'Calcaire',en:'Limestone'},marble:{tr:'Mermer',fr:'Marbre',en:'Marble'},bronze:{tr:'Bronz (ya da pirinç)',fr:'Bronze (ou laiton)',en:'Bronze (or brass)'},
 clay:{tr:'Pişmiş toprak (kil)',fr:'Terre cuite',en:'Terracotta (fired clay)'},wood:{tr:'Ahşap',fr:'Bois',en:'Wood'},ivory:{tr:'Fildişi',fr:'Ivoire',en:'Ivory'},gold:{tr:'Altın',fr:'Or',en:'Gold'},plaster:{tr:'Kireç sıvası',fr:'Enduit de chaux',en:'Lime plaster'},jade:{tr:'Yeşim',fr:'Jade',en:'Jade'},lacquer:{tr:'Kuru lake',fr:'Laque sèche',en:'Dry lacquer'}};
const NEAR15={'s-pre':['s-egy','s-mes','s-anat','s-afr'],'s-egy':['s-mes','s-anat','s-hel','s-afr'],'s-mes':['s-egy','s-anat','s-hel','s-pre'],'s-anat':['s-mes','s-hel','s-gre','s-egy'],
 's-gre':['s-hel','s-rom','s-anat','s-neo'],'s-hel':['s-gre','s-rom','s-anat','s-neo'],'s-rom':['s-hel','s-gre','s-rmq','s-neo'],'s-gand':['s-ind','s-hel','s-sea','s-chn'],'s-ind':['s-gand','s-sea','s-chn','s-jpn'],
 's-sea':['s-ind','s-gand','s-chn','s-jpn'],'s-chn':['s-jpn','s-sea','s-gand','s-ind'],'s-jpn':['s-chn','s-sea','s-gand','s-ind'],'s-afr':['s-egy','s-amer','s-pre','s-ind'],'s-amer':['s-afr','s-sea','s-egy','s-pre'],
 's-rmq':['s-goth','s-rom','s-ibe','s-ren'],'s-goth':['s-rmq','s-ren','s-ibe','s-bar'],'s-ibe':['s-bar','s-goth','s-neo','s-ren']};
const NOTE15=(DATA15&&DATA15.notes)||{};
const isTrad=c=>!!c&&c.kind==='trad';
/* anonymous works: culture label in the reader's language */
{ const wn=wName; wName=function(w,lg){ if(w&&!wCre(w)&&w.cul) return w.cul[lg]||w.cul.en; return wn(w,lg); }; }
function cent15(y){ return y<0?-(Math.floor((-y-1)/100)+1):Math.floor((Math.max(1,y)-1)/100)+1; }
function roman15(n){ const v=[[1000,'M'],[900,'CM'],[500,'D'],[400,'CD'],[100,'C'],[90,'XC'],[50,'L'],[40,'XL'],[10,'X'],[9,'IX'],[5,'V'],[4,'IV'],[1,'I']]; let o=''; for(const [a,b] of v) while(n>=a){ o+=b; n-=a; } return o; }
function clab15(c,lg){ const n=Math.abs(c), b=c<0; if(lg==='tr') return (b?'MÖ ':'')+n+'. yüzyıl'; if(lg==='fr') return roman15(n)+'e siècle'+(b?' av. J.-C.':''); const s=(n%100>=10&&n%100<=20)?'th':({1:'st',2:'nd',3:'rd'})[n%10]||'th'; return n+s+' century'+(b?' BC':''); }
function yApprox(w,lg){ return (w.yp?({tr:'yaklaşık ',fr:'vers ',en:'c. '})[lg]:'')+ystr(w.y,lg); }
/* ---------- register the clusters ---------- */
(function(){ if(!DATA15) return;
  DATA15.clusters.forEach(c=>{ if(CL[c.id]) return; c.pids=[]; c.allP=[]; K25[c.id]='trad'; c._r25={kind:'trad',core:[],r2:[],r3:[]};
    c.core=c.core.filter(id=>EW[id]); c.w2=(c.w2||[]).filter(id=>EW[id]); c.w3=(c.w3||[]).filter(id=>EW[id]);
    LEARN.clusters.push(c); CL[c.id]=c; if(DATA15.thumbs&&DATA15.thumbs[c.id]) CL_THUMB[c.id]=DATA15.thumbs[c.id]; }); })();
function twAll(c){ return c.core.concat(c.w2,c.w3); }
const MIX15={1:[5,0,0],2:[5,0,0],3:[2,3,0],4:[1,3,1],5:[1,2,2],6:[0,2,3]};
function twFor(c,L){ S.wseen=S.wseen||{}; const fresh=a=>shuffle(a.slice()).sort((x,y)=>(S.wseen[x]?1:0)-(S.wseen[y]?1:0));
  const mix=(MIX15[clampL(L||3)]||MIX15[3]).slice(); const pools=[fresh(c.core),fresh(c.w2),fresh(c.w3)]; const out=[];
  if(mix[0]>=5&&c.core.every(id=>S.wseen[id])&&c.w2.length){ mix[0]=3; mix[1]=2; }
  mix.forEach((k,i)=>{ out.push(...pools[i].slice(0,k)); pools[i]=pools[i].slice(k); });
  const order=(L||3)>=5?[2,1,0]:[0,1,2]; while(out.length<5){ const i=order.find(j=>pools[j].length); if(i===undefined) break; out.push(pools[i].shift()); }
  return out.slice(0,5).sort((a,b)=>EW[a].y-EW[b].y); }
function twRing(c,id){ return c.core.includes(id)?0:c.w2.includes(id)?2:3; }
function twList(c){ const s=S.session; if(s&&s.flow&&s.flow.cl===c.id){ if(!s.flow.tw) { s.flow.tw=twFor(c,curLevel(s.topic)); save(); } return s.flow.tw.filter(id=>EW[id]); } return c.core.slice(); }
{ const st=startTopic; startTopic=function(topic){ const r=st(topic); try{ const s=S.session; if(s&&s.flow&&!s.flow.stage&&isTrad(CL[s.flow.cl])&&!s.flow.tw){ s.flow.tw=twFor(CL[s.flow.cl],curLevel(topic)); save(); if(V.view==='slides') render(); } }catch(e){ if(window.console) console.warn('tw15',e); } return r; }; }
{ const sl=slideList; slideList=function(c){ if(!isTrad(c)) return sl(c); return [{k:'mov'}].concat(twList(c).map(id=>({k:'tw',w:id})),[{k:'sum'}]); }; }
/* ---------- slides ---------- */
function navHTML15(sl,i){ const dots=sl.map((_,j)=>`<button class="sldot${j===i?' on':''}" data-lact="slidx" data-v="${j}" aria-label="${j+1}"></button>`).join(''); const last=i===sl.length-1;
  return `<div class="sldots">${dots}</div><div class="nav"><button class="btn" data-lact="slprev" ${i===0?'disabled':''}>${esc(LX('prev'))}</button><button class="btn" data-lact="slskip">${esc(LX('skip'))}</button><button class="btn band" data-lact="slnext">${esc(last?LX('go'):LX('next'))}</button></div>`; }
function pillTw(c,id){ const r=twRing(c,id); return `<span class="pill r25 r${r}">${esc(LX(r===0?'rCore':r===2?'r2':'r3'))}</span>`; }
function sumTiles15(ids,lg){ return ids.map(id=>{ const w=EW[id]; const A=AUTO[w.src]; if(A===undefined&&WEB){ const sq=BANK.get(w.src); if(sq) setTimeout(()=>loadAuto(sq),0); }
  const src=(A&&A.src)||(w.img&&w.img.src&&w.img.src.replace('width=1200','width=400'))||''; return `<div class="sumtile">${src?`<img src="${esc(src)}" alt="" referrerpolicy="no-referrer" loading="lazy">`:''}<span>${esc(wTitle(w,lg))}</span></div>`; }).join(''); }
{ const rs=renderSlides; renderSlides=function(){ const s=S.session; const c=s&&s.flow&&CL[s.flow.cl]; if(!isTrad(c)||V.view!=='slides') return rs();
  const sl=slideList(c), lg=S.lang; const i=Math.max(0,Math.min(sl.length-1,s.flow.i||0)); s.flow.i=i; const x=sl[i]; setBand(groupRegion(c));
  let media='', body=''; const tw=twList(c);
  if(x.k==='mov'){ const w=EW[c.rep]; media=workImg(w); const nNew=tw.filter(id=>!(S.wseen||{})[id]).length;
    body=`<span class="sh" style="margin-top:0">${esc(LX('kTrad'))} · ${esc(c.yr||'')}</span><h1 class="qtitle">${esc(L(c.n))}</h1><p class="exp">${rich(c.i[lg]||c.i.en,lg)}</p>
      <details class="more15"><summary>${esc(LX('twMore'))}</summary>${(c.d||[]).map(p=>`<p class="exp">${rich(p[lg]||p.en,lg)}</p>`).join('')}</details>
      <p class="note ros25"><b>${esc(LX('rThis'))}:</b> ${tw.length} ${esc(LX('twWorks'))} · ${nNew} ${esc(LX('twNew'))}<br>${esc(LX('twAll'))}: ${twAll(c).length}</p>`; }
  else if(x.k==='tw'){ const w=EW[x.w]; S.wseen=S.wseen||{}; S.wseen[w.id]=1; media=workImg(w); const nt=(NOTE15[w.id]||{})[lg];
    const m=w.mat&&MAT15[w.mat]; const pl=w.pl&&w.pl[lg];
    body=`<span class="sh" style="margin-top:0">${i} / ${tw.length} · ${esc(wName(w,lg))}</span><h1 class="qtitle">${esc(wTitle(w,lg))}</h1><div class="vtag">${pillTw(c,w.id)}</div>
      <p class="exp">${rich(nt||wExp(w,lg),lg)}</p><p class="note">${esc(yApprox(w,lg))}${m?' · '+esc(LX('twMat'))+': '+esc(m[lg]):''}${pl?' · '+esc(pl):''}</p><div class="slinks">${glinks(wTitle(w,'en'))}</div>`; }
  else { const sm=c.sum||{}; media=`<div class="sumgrid">${sumTiles15(tw,lg)}</div>`;
    const others=twAll(c).filter(id=>!tw.includes(id)).map(id=>wTitle(EW[id],lg));
    body=`<span class="sh" style="margin-top:0">${esc(SUMT[lg]||SUMT.tr)} · ${esc(c.yr||'')}</span><h1 class="qtitle">${esc(L(c.n))}</h1><p class="exp">${rich(sm[lg]||sm.en||'',lg)}</p>
      ${others.length?`<div class="sh">${esc(LX('twAll'))}</div><p class="note">${others.map(esc).join(' · ')}</p>`:''}`; }
  const head=`<div class="qhead"><span class="qnum" style="font-size:24px">${esc(L(c.n))}</span><div class="qtags"><span>${i+1}/${sl.length}</span></div></div>`;
  $('app').innerHTML=renderBand(head)+`<main class="slides"><div class="qwrap${media?'':' noimg'}"><div class="qmedia">${media}</div><div class="qbody">${body}${navHTML15(sl,i)}</div></div></main>`+renderMenu(); save(); }; }
/* ---------- warm-up and checks ---------- */
const gLab15=(g,lg)=>(EG[g]&&EG[g].n&&(EG[g].n[lg]||EG[g].n.en))||g;
function tradQ(c,w,flow,kind){ const near=(NEAR15[c.g]||[]).filter(g=>EG[g]); if(near.length<3) return null; const dist=sample(near,3);
  return mkMcq(kind,[c.id,w.id],w,1,flow,c.g,dist,(g,lg)=>gLab15(g,lg),lg=>LT[lg].qTrad,lg=>`${wExp(w,lg)} ${gLab15(c.g,lg)}.`,{gk:'trad15',topics:[c.g,'sculpture']}); }
{ const mw=makeWarm; makeWarm=function(c){ if(!isTrad(c)) return mw(c); const tw=twList(c); let pool=twAll(c).filter(id=>!tw.includes(id)&&wImgOK(EW[id]));
    if(pool.length<2) pool=pool.concat(tw); const out=[]; shuffle(pool).slice(0,4).forEach(id=>{ const q=tradQ(c,EW[id],'warm','warm15'); if(q) out.push(q); }); return out; }; }
{ const mc=makeCheck; makeCheck=function(c){ if(!isTrad(c)) return mc(c); const tw=twList(c).map(id=>EW[id]); const out=[];
    /* century of a slide work */
    { const ws=tw.filter(w=>w.y>-3000); if(ws.length){ const w=rnd(ws); const c0=cent15(w.y); const cand=[c0-2,c0-1,c0+1,c0+2].filter(x=>x!==0&&x<=21); const dist=sample(cand,3);
      out.push(mkMcq('chk-c15',[c.id,w.id],w,2,'check',c0,dist,(a,lg)=>clab15(a,lg),lg=>LT[lg].qCent,lg=>`${wExp(w,lg)}`,{topics:[c.g,'sculpture']})); } }
    /* material of a slide work */
    { const ws=tw.filter(w=>w.mat&&MAT15[w.mat]); if(ws.length){ const w=rnd(ws); const m=w.mat; const ST=['stone','limestone','marble','jade']; const ex=new Set([m].concat(m==='stone'?ST:ST.includes(m)?['stone']:[],m==='bronze'?['gold']:[]));
      const dist=sample(['marble','bronze','clay','wood','stone','ivory','gold','limestone'].filter(x=>!ex.has(x)),3);
      out.push(mkMcq('chk-m15',[c.id,w.id],w,2,'check',m,dist,(a,lg)=>MAT15[a][lg],lg=>LT[lg].qMat,lg=>`${LT[lg].twMat}: ${MAT15[m][lg]}. ${wExp(w,lg)}`,{topics:[c.g,'sculpture']})); } }
    /* odd one out: three slide works + one from a neighbouring tradition */
    { const three=shuffle(tw.slice()).slice(0,3); const og=rnd((NEAR15[c.g]||[]).filter(g=>EG[g])); const cand=og?CAT.works.filter(w=>(w.g||[]).includes(og)&&w.m==='sculpture'):[];
      if(three.length===3&&cand.length){ const odd=rnd(cand);
        out.push(mkMcq('chk-o15',[c.id,odd.id,three.map(w=>w.id).sort().join(',')],null,2,'check',odd,three,(w,lg)=>wTitle(w,lg),lg=>LT[lg].qOddW,lg=>`${wTitle(odd,lg)}: ${gLab15(og,lg)}. ${three.map(w=>wTitle(w,lg)).join(', ')}: ${L(c.n)}.`,{topics:[c.g,'sculpture'],noimg:1},EW[c.rep])); } }
    return out; }; }
/* ---------- the main questions of a tradition cluster: everything tagged with its group ---------- */
matchesTopic=(mt=>function(q,topic){ if(topic&&topic.startsWith('k:')&&isTrad(CL[topic.slice(2)])){ if(q.type==='card'||q.flow) return false; return (q.topics||[]).includes(CL[topic.slice(2)].g); } return mt(q,topic); })(matchesTopic);
wFits=(wf=>function(w,t){ if(t&&t.startsWith('k:')&&isTrad(CL[t.slice(2)])) return wTopics(w).includes(CL[t.slice(2)].g)||(w.g||[]).includes(CL[t.slice(2)].g); return wf(w,t); })(wFits);
focusPids=(fp=>function(t){ const k=t&&t.startsWith('k:')?CL[t.slice(2)]:(S.session&&S.session.flow&&S.session.topic===t?CL[S.session.flow.cl]:null); if(isTrad(k)) return null; return fp(t); })(focusPids);
/* ---------- deep panel ---------- */
{ const rd=renderDeep; renderDeep=function(){ const s=S.session; const c=s&&s.flow?CL[s.flow.cl]:null; if(!isTrad(c)) return rd(); const lg=S.lang; setBand(groupRegion(c));
  $('app').innerHTML=renderBand(`<div class="qhead"><span class="qnum" style="font-size:22px">${esc(L(c.n))}</span></div>`)+`<main class="slides"><div class="qwrap"><div class="qbody" style="max-width:820px">
    <h1 class="qtitle">${esc(L(c.n))}</h1><p class="exp">${rich(c.i[lg]||c.i.en,lg)}</p>${(c.d||[]).map(p=>`<p class="exp">${rich(p[lg]||p.en,lg)}</p>`).join('')}
    <div class="sh">${esc(LX('twAll'))} (${twAll(c).length})</div><div class="sumgrid">${sumTiles15(twAll(c),lg)}</div>
    <div class="nav"><button class="btn band" data-act="back15">← ${esc(LX('prev'))}</button></div></div></div></main>`+renderMenu(); }; }
document.addEventListener('click',e=>{ const b=e.target.closest&&e.target.closest('[data-act=back15]'); if(!b) return; e.stopPropagation(); const s=S.session; V.view=s&&s.flow&&!s.flow.stage?'slides':'quiz'; render(); },true);
/* ---------- cards: kind badge + works seen ---------- */
clCard=(cc=>function(c){ let h=cc(c); if(!isTrad(c)) return h; try{ const all=twAll(c), n=all.filter(id=>(S.wseen||{})[id]).length;
  h=h.replace(/<span class="mono">\d+\/\d+<\/span>/,`<span class="mono">${n}/${all.length} ${esc(LX('twSeen'))}</span>`).replace(/<em class="clkind k-[a-z]+">[^<]*<\/em>/,`<em class="clkind k-trad">${esc(LX('kTrad'))}</em>`);
  if(!/clkind/.test(h)) h=h.replace('<span class="clt">',`<span class="clt"><em class="clkind k-trad">${esc(LX('kTrad'))}</em>`); }catch(e){} return h; })(clCard);
{ const st=document.createElement('style'); st.textContent=`.clkind.k-trad{color:#8a5a2b}.more15{margin:6px 0 4px}.more15 summary{cursor:pointer;font-weight:700;font-size:14px;opacity:.85}.more15 p{margin-top:6px}`; document.head.appendChild(st); }
/* ---------- generated "who?" / "which work?" on the new traditions: distractors from the same or a neighbouring tradition, never from another era ---------- */
const G15=g=>!!NEAR15[g];
function grp15(w){ return (w&&w.g||[]).find(G15)||null; }
['who','which'].forEach(k=>{ const g0=GEN[k]; if(!g0) return; GEN[k]=function(topic,level){ const q=g0(topic,level); try{ const w=q&&q.refs&&q.refs.length===1&&EW[q.refs[0]]; const g=grp15(w); if(!g) return q;
    const fam=[g].concat(NEAR15[g]);
    if(k==='who'){ const p=wCre(w); if(!p) return q; const cand=CAT.people.filter(x=>x.id!==p.id&&x.role==='sculptor'&&x.w.length&&(x.g||[]).some(z=>fam.includes(z)));
      const same=cand.filter(x=>(x.g||[]).includes(g)); const pool=same.length>=3?same:cand; if(pool.length<3) return q; const dist=sample(pool,3);
      setOpts(q,p,dist,(o,lg)=>o.n[lg]); q.pids=q.en.opts.map(n=>([p].concat(dist).find(x=>x.n.en===n)||{}).id); }
    else { const cand=CAT.works.filter(x=>x.id!==w.id&&x.m==='sculpture'&&(x.g||[]).some(z=>fam.includes(z))&&wTitle(x,'en')!==wTitle(w,'en'));
      const same=cand.filter(x=>(x.g||[]).includes(g)); const pool=same.length>=3?same:cand; if(pool.length<3) return q; setOpts(q,w,sample(pool,3),(o,lg)=>wTitle(o,lg)); }
  }catch(e){ if(window.console) console.warn('gen15',e); } return q; }; });
