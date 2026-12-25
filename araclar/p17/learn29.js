/* ================= v29 (Parti 17): cinema clusters (films + film-language slides), tappable movement panel, detail mode only for painting, prints, photography and sculpture ================= */
const DATA17=/*__DATA17__*/null;
const isCin=c=>isTrad(c)&&c.br==='cinema';
const NEAR17={'silent':['classic','poetic','neoreal','noir'],'germexp':['sovmontage','noir','poetic','neoreal'],'sovmontage':['germexp','neoreal','poetic','cenw'],'poetic':['nv','noir','germexp','neoreal'],
 'classic':['newhw','silent','eumod','nv'],'noir':['germexp','poetic','nv','newhw'],'neoreal':['poetic','nv','third','cenw'],'japgold':['sinnw','classic','eumod','irannw'],'nv':['poetic','neoreal','newhw','cenw'],
 'eumod':['neoreal','poetic','newhw','japgold'],'cenw':['nv','neoreal','sovmontage','third'],'third':['neoreal','cenw','irannw','trcin'],'newhw':['classic','noir','nv','eumod'],'sinnw':['japgold','irannw','newhw','third'],
 'irannw':['third','sinnw','trcin','neoreal'],'trcin':['irannw','neoreal','third','cenw']};
Object.assign(NEAR15,NEAR17);
const CT17={tr:{us:'ABD',fr:'Fransa',de:'Almanya',it:'İtalya',su:'Sovyetler Birliği',ru:'Rusya',gb:'Birleşik Krallık',jp:'Japonya',se:'İsveç',es:'İspanya',mx:'Meksika',pl:'Polonya',cz:'Çekoslovakya',br:'Brezilya',cu:'Küba',sn:'Senegal',cn:'Çin',tw:'Tayvan',hk:'Hong Kong',ir:'İran',tr:'Türkiye'},
 fr:{us:'États-Unis',fr:'France',de:'Allemagne',it:'Italie',su:'Union soviétique',ru:'Russie',gb:'Royaume-Uni',jp:'Japon',se:'Suède',es:'Espagne',mx:'Mexique',pl:'Pologne',cz:'Tchécoslovaquie',br:'Brésil',cu:'Cuba',sn:'Sénégal',cn:'Chine',tw:'Taïwan',hk:'Hong Kong',ir:'Iran',tr:'Turquie'},
 en:{us:'USA',fr:'France',de:'Germany',it:'Italy',su:'Soviet Union',ru:'Russia',gb:'United Kingdom',jp:'Japan',se:'Sweden',es:'Spain',mx:'Mexico',pl:'Poland',cz:'Czechoslovakia',br:'Brazil',cu:'Cuba',sn:'Senegal',cn:'China',tw:'Taiwan',hk:'Hong Kong',ir:'Iran',tr:'Turkey'}};
Object.assign(LT.tr,{cLang:'Film dili',cDir:'Yönetmen',qDecF:'Slaytta gördüğün bu film hangi on yılda çekildi?',qDirF:'Slaytta gördüğün bu filmin yönetmeni kim?'});
Object.assign(LT.fr,{cLang:'Langage du film',cDir:'Réalisation',qDecF:'De quelle décennie date ce film vu sur les diapositives ?',qDirF:'Qui a réalisé ce film vu sur les diapositives ?'});
Object.assign(LT.en,{cLang:'Film language',cDir:'Director',qDecF:'In which decade was this film from the slides made?',qDirF:'Who directed this film from the slides?'});
/* the tradition engine says "work"; cinema clusters say "film" */
const CW17={tr:{kTrad:'Sinema kümesi',twWorks:'film',twNew:'yeni film',twAll:'Bu kümenin bütün filmleri',qTrad:'Bu film hangi sinema akımına ya da dönemine ait?',qOddW:'Hangisi bu kümenin filmlerinden biri değil?'},
 fr:{kTrad:'Groupe de cinéma',twWorks:'films',twNew:'nouveau(x)',twAll:'Tous les films du groupe',qTrad:'À quel courant ou à quelle période du cinéma appartient ce film ?',qOddW:'Lequel de ces films n\'appartient pas à ce groupe ?'},
 en:{kTrad:'Cinema cluster',twWorks:'films',twNew:'new',twAll:'All films in this cluster',qTrad:'Which film movement or period does this film belong to?',qOddW:'Which of these films does not belong to this cluster?'}};
function withCin(c,fn){ if(!isCin(c)) return fn(); const keep={}; ['tr','fr','en'].forEach(lg=>{ keep[lg]={}; Object.keys(CW17[lg]).forEach(k=>{ keep[lg][k]=LT[lg][k]; }); Object.assign(LT[lg],CW17[lg]); });
  try{ return fn(); } finally { ['tr','fr','en'].forEach(lg=>Object.assign(LT[lg],keep[lg])); } }
/* film notes: slides, and the explanation of every generated film question */
const NOTE17=(DATA17&&DATA17.notes)||{};
Object.assign(NOTE15,NOTE17);
wExp=(we=>function(w,lg){ const n=w&&w.m==='cinema'&&NOTE17[w.id]; if(!n) return we(w,lg); const t=wTitle(w,lg), d=wName(w,lg), y=ystr(w.y,lg);
  return (lg==='tr'?`Film: '${t}' (${y})${d?', yönetmen '+d:''}. `:lg==='fr'?`C'est « ${t} »${d?', de '+d:''} (${y}). `:`This is '${t}'${d?' by '+d:''} (${y}). `)+(n[lg]||n.en); })(wExp);
(function(){ if(!DATA17) return;
  DATA17.clusters.forEach(c=>{ if(CL[c.id]) return; c.pids=[]; c.allP=[]; K25[c.id]='trad'; c._r25={kind:'trad',core:[],r2:[],r3:[]};
    ['core','w2','w3'].forEach(k=>{ c[k]=(c[k]||[]).filter(id=>EW[id]); }); LEARN.clusters.push(c); CL[c.id]=c; if(DATA17.thumbs[c.id]) CL_THUMB[c.id]=DATA17.thumbs[c.id]; }); })();
/* small clusters show four films, so that the warm-up still has films the slides did not show */
twFor=(tf=>function(c,L){ const r=tf(c,L); if(!isCin(c)||twAll(c).length>7||r.length<5) return r; const drop=r.filter(id=>!c.core.includes(id)); const x=rnd(drop.length?drop:r); return r.filter(id=>id!==x); })(twFor);
/* slides: movement → two film-language slides → films → wrap-up */
slideList=(sl=>function(c){ const L=sl(c); if(!isCin(c)||!c.cs) return L; L.splice(1,0,...c.cs.map((z,i)=>({k:'cs',i}))); return L; })(slideList);
{ const rs=renderSlides; renderSlides=function(){ const s=S.session; const c=s&&s.flow&&CL[s.flow.cl]; if(!isCin(c)||V.view!=='slides') return rs.apply(this,arguments);
  const sl=slideList(c), lg=S.lang; const i=Math.max(0,Math.min(sl.length-1,s.flow.i||0)); const x=sl[i];
  if(x.k==='cs'){ s.flow.i=i; setBand(groupRegion(c)); const z=c.cs[x.i], w=EW[z.w];
    const body=`<span class="sh" style="margin-top:0">🎬 ${esc(LX('cLang'))} · ${x.i+1} / ${c.cs.length}</span><h1 class="qtitle">${esc(z.h[lg]||z.h.en)}</h1><p class="exp">${rich(z.t[lg]||z.t.en,lg)}</p>${w?`<p class="note">${esc(wTitle(w,lg))} — ${esc(wName(w,lg))}, ${esc(ystr(w.y,lg))}</p>`:''}`;
    const head=`<div class="qhead"><span class="qnum" style="font-size:24px">${esc(L(c.n))}</span><div class="qtags"><span>${i+1}/${sl.length}</span></div></div>`;
    $('app').innerHTML=renderBand(head)+`<main class="slides"><div class="qwrap"><div class="qmedia">${workImg(w)}</div><div class="qbody">${body}${navHTML15(sl,i)}</div></div></main>`+renderMenu(); save(); return; }
  const r=withCin(c,()=>rs.apply(this,arguments));
  try{ if(x.k==='tw'){ const w=EW[x.w]; const qb=document.querySelector('main.slides .qbody'); const h=qb&&qb.querySelector('.sh'); const k=sl.filter(z=>z.k==='tw').indexOf(x)+1, n=sl.filter(z=>z.k==='tw').length;
      if(h) h.textContent=`${k} / ${n}`+(wName(w,lg)?` · ${LX('cDir')}: ${wName(w,lg)}`:'');
      const nt=qb&&qb.querySelector('p.note'); if(nt) nt.textContent=ystr(w.y,lg)+((CT17[lg]||CT17.tr)[w.ct]?' · '+(CT17[lg]||CT17.tr)[w.ct]:'');
      const lk=qb&&qb.querySelector('.slinks'); if(lk){ lk.innerHTML=glinks(wTitle(w,'en')+' '+w.y+' film'); if(!qb.querySelector('.ytbox')) lk.insertAdjacentHTML('afterend',ytHTML(null,`${wTitle(w,'en')} ${w.y} ${wName(w,'en')} trailer`)); } } }catch(e){ if(window.console) console.warn('cin17',e); }
  return r; }; }
clCard=(cc=>function(c){ return withCin(c,()=>cc(c)); })(clCard);
tradQ=(tq=>function(c,w,flow,kind){ const id=withCin(c,()=>tq(c,w,flow,kind)); const q=id&&BANK.get(id); if(q&&isCin(c)){ q.topics=[c.g,'cinema']; q.medium='cinema'; q.region='world'; } return id; })(tradQ);
PRE27.add('chk-d17'); PRE27.add('chk-r17');
{ const mc=makeCheck; makeCheck=function(c){ if(!isCin(c)) return mc(c); const tw=twList(c).map(id=>EW[id]); const out=[]; const tp={topics:[c.g,'cinema'],region:'world'};
    /* who directed a slide film */
    { const ws=tw.filter(w=>wCre(w)); if(ws.length){ const w=rnd(ws), p=wCre(w); const near=[c.g].concat(NEAR17[c.g]||[]); const dirs=g=>[...new Set(CAT.works.filter(x=>x.m==='cinema'&&(x.g||[]).includes(g)&&wCre(x)).map(x=>x.c[0]))].filter(z=>z!==p.id);
        let pool=dirs(c.g); if(pool.length<3) pool=[...new Set(pool.concat(near.slice(1).flatMap(dirs)))]; if(pool.length>=3) out.push(mkMcq('chk-r17',[c.id,w.id],w,2,'check',p,sample(pool,3).map(z=>EP[z]),(o,lg)=>o.n[lg],lg=>LT[lg].qDirF,lg=>wExp(w,lg),Object.assign({},tp))); } }
    /* decade of another slide film */
    { const w=rnd(tw); const d=dec16(w.y); const dist=sample([d-30,d-20,d-10,d+10,d+20,d+30].filter(x=>x>=1890&&x<=2020),3);
      if(dist.length===3) out.push(mkMcq('chk-d17',[c.id,w.id],w,2,'check',d,dist,(a,lg)=>dlab16(a,lg),lg=>LT[lg].qDecF,lg=>wExp(w,lg),Object.assign({},tp))); }
    /* odd one out by title */
    { const three=shuffle(tw.slice()).slice(0,3); const og=rnd((NEAR17[c.g]||[]).filter(g=>EG[g])); const cand=og?CAT.works.filter(w=>w.m==='cinema'&&(w.g||[]).includes(og)&&!(w.g||[]).includes(c.g)):[];
      if(three.length===3&&cand.length){ const odd=rnd(cand);
        out.push(mkMcq('chk-o15',[c.id,odd.id,three.map(w=>w.id).sort().join(',')],null,2,'check',odd,three,(w,lg)=>wTitle(w,lg),lg=>CW17[lg].qOddW,lg=>`${wTitle(odd,lg)} (${wName(odd,lg)}, ${odd.y}): ${gLab15(og,lg)}. ${three.map(w=>wTitle(w,lg)).join(', ')}: ${L(c.n)}.`,Object.assign({noimg:1},tp),EW[c.rep])); } }
    return out; }; }

/* ---------- movement named in an answer: tap it → definition and history, Google, Wiki, YouTube ---------- */
const INFO17=(DATA17&&DATA17.info)||{};
Object.assign(LT.tr,{mvGo:'tanımı ve tarihi',mvYt:'YouTube\'da izle'}); Object.assign(LT.fr,{mvGo:'définition et histoire',mvYt:'Voir sur YouTube'}); Object.assign(LT.en,{mvGo:'definition and history',mvYt:'Watch on YouTube'});
const mvName=(k,lg)=>{ const t=TOPIC_BY_KEY[k]; return (EG[k]&&EG[k].n&&(EG[k].n[lg]||EG[k].n.en))||(t&&(t[lg]||t.en))||k; };
const mvIsMov=k=>{ const g=EG[k]; return !!g&&['movement','cmov','amov'].includes(g.k); };
const MVKEY={}; Object.keys(EG).forEach(k=>{ const g=EG[k]; if(!g||g.k==='period'&&!TOPIC_BY_KEY[k]) return; ['tr','fr','en'].forEach(lg=>{ const n=mvName(k,lg); if(n&&n!==k){ const z=n.toLowerCase(); if(!MVKEY[z]||mvIsMov(k)) MVKEY[z]=k; } }); });
const CLSENT=/(^|\s)(Bu|Ces|Ce|These|This)\s+(küme|kümede|groupe|groupes|cluster|dört|beş|altı|üç|quatre|cinq|six|trois|four|five|six|three)\b/i;
function mvText(k,lg){ const x=INFO17[k]; if(x) return {yr:x.yr,t:x[lg]||x.en};
  const c=LEARN.clusters.find(c=>c.g===k&&K25[c.id]!=='art'&&K25[c.id]!=='theme'&&c.i)||LEARN.clusters.find(c=>c.g===k&&c.i); const strip=t=>(String(t||'').match(/[^.!?]+[.!?]+(\s|$)/g)||[String(t||'')]).filter(z=>!CLSENT.test(z)).join('').trim();
  if(c){ const d=c.d&&c.d[0]; const t=[strip(c.i[lg]||c.i.en),d&&strip(d[lg]||d.en)].filter(Boolean).join(' '); if(t) return {yr:c.yr,t}; }
  const g=EG[k]; if(g&&g.s) return {yr:g.yr||'',t:String(g.s[lg]||g.s.en||'').replace(/^[^:]{1,140}?\s?:\s*/,'').replace(/^./,z=>z.toLocaleUpperCase(lg))}; return null; }
/* the movements an answered question names: its work's movement, or a right answer that is itself a movement */
const QW17={}; CAT.works.forEach(w=>{ if(w.m==='cinema'||w.m==='animation') (w.q||[]).forEach(id=>{ if(!QW17[id]) QW17[id]=w; }); });
function mvOf(q){ const out=[]; const put=k=>{ if(k&&!out.includes(k)&&mvText(k,'en')) out.push(k); }; const en=q.en||q.tr||{};
  if(en.opts&&typeof q.answer==='number'){ put(MVKEY[String(en.opts[q.answer]||'').toLowerCase()]); }
  const w=(q.refs&&q.refs.length===1&&EW[q.refs[0]])||QW17[q.id];
  if(w&&(w.m==='cinema'||w.m==='animation')){ if(!out.length) put(w.cm||w.am||(w.g||[]).find(g=>EG[g]&&['cper','amov'].includes(EG[g].k))); }
  else if(q.type==='identify'||w){ const tg=(q.tags||[]).concat(w?w.g||[]:[]); const mv=tg.find(t=>EG[t]&&EG[t].k==='movement'); if(mv) put(mv); else if(!out.length) put(tg.find(t=>EG[t]&&EG[t].k==='smov')); }
  return out.slice(0,2); }
function mvYt(k){ const n=mvName(k,'en').replace(/\s*\([^)]*\)/g,''); const g=EG[k]||{}; return g.k==='cmov'?`What is film movement ${n}?`:g.k==='movement'?`What is art movement ${n}?`:`What is ${n}?`; }
function mvPanel(k){ const lg=S.lang, x=mvText(k,lg); if(!x) return ''; const en=mvName(k,'en').replace(/\s*\([^)]*\)/g,'');
  return `<div class="mvp17"><b>${esc(mvName(k,lg))}</b>${x.yr?` <span class="mono">${esc(x.yr)}</span>`:''}<p class="exp">${esc(x.t)}</p><div class="mvl17"><a class="mwiki" href="${imgSearch(en+((EG[k]||{}).k==='movement'?' art movement':(EG[k]||{}).k==='cmov'?' film movement':''))}" target="_blank" rel="noopener">Google ↗</a><a class="mwiki" href="${wikiSearch(mvName(k,lg).replace(/\s*\([^)]*\)/g,''))}" target="_blank" rel="noopener">Wiki ↗</a><a class="mwiki" href="${esc(ytSearch(mvYt(k)))}" target="_blank" rel="noopener">▶ YouTube ↗</a></div></div>`; }
movLine=(ml=>function(q){ const ks=mvOf(q); if(!ks.length) return ml(q); V.mv17=V.mv17||{};
  return ks.map(k=>{ const open=!!V.mv17[k]; return `<div class="mvw17"><p class="exp"><strong>${esc(T(mvIsMov(k)?'movL':'perL'))}:</strong> <button type="button" class="mvb17" data-mv17="${esc(k)}" aria-expanded="${open}">${esc(mvName(k,S.lang))} <i>${open?'−':'+'} ${esc(LX('mvGo'))}</i></button></p><div class="mvx17">${open?mvPanel(k):''}</div></div>`; }).join(''); })(movLine);
document.addEventListener('click',e=>{ const b=e.target.closest&&e.target.closest('[data-mv17]'); if(!b) return; e.preventDefault(); e.stopPropagation(); const k=b.dataset.mv17; V.mv17=V.mv17||{}; const o=V.mv17[k]=!V.mv17[k];
  b.setAttribute('aria-expanded',o); const i=b.querySelector('i'); if(i) i.textContent=`${o?'−':'+'} ${LX('mvGo')}`; const x=b.closest('.mvw17').querySelector('.mvx17'); if(x) x.innerHTML=o?mvPanel(k):''; },true);
/* a new question starts with the panel closed */
{ const cm=commit; commit=function(){ V.mv17={}; return cm.apply(this,arguments); }; }

/* ---------- detail and progressive zoom: painting, prints, photography and sculpture only; photo and sculpture crops stay on the subject ---------- */
DET_MED.splice(0,DET_MED.length,'painting','print','photo','sculpture'); ACNT=null;
const DENSE17=new Set(['photo','sculpture']);
cropPoint=(cp=>function(A,mode,s,seed){ if(!String(seed||'').startsWith('D:')&&mode!=='dense') return cp(A,mode,s,seed); if(!A||!A.e||A.fail) return cp(A,'subj',s,seed);
  /* the window with the most detail near the subject; flat sky, wall or floor never wins */
  const r=A.r||1.33, wx=1/s, wy=Math.min(1,r/s); const cl=(v,a)=>Math.max(a/2,Math.min(1-a/2,v)); const rr=seedR(seed); const cand=[]; const sx=A.sx||0.5, sy=A.sy||0.42;
  for(let gy=0;gy<ZG;gy++) for(let gx=0;gx<ZG;gx++){ const x=cl((gx+0.5)/ZG,wx), y=cl((gy+0.5)/ZG,wy); let sum=0,n=0,lo=0; for(let v=0;v<ZG;v++) for(let u=0;u<ZG;u++){ if(Math.abs((u+0.5)/ZG-x)<=wx/2&&Math.abs((v+0.5)/ZG-y)<=wy/2){ const e=+A.e[v*ZG+u]; sum+=e; n++; if(e<=1) lo++; } }
    if(!n) continue; cand.push({x,y,score:sum/n-3*lo/n-2.5*Math.hypot(x-sx,y-sy)}); }
  if(!cand.length) return cp(A,'subj',s,seed); cand.sort((a,b)=>b.score-a.score); const top=cand.filter(c=>c.score>=cand[0].score-0.6).slice(0,5); return top[Math.floor(rr()*top.length)]; })(cropPoint);
{ const g=GEN.det; GEN.det=function(topic,level){ const q=g(topic,level); const w=q&&EW[(q.refs||[])[0]]; if(w&&DENSE17.has(w.m)&&q.crop) q.crop={auto:'dense',s:Math.min(3.2,Math.max(1.9,q.crop.s*0.72)),seed:'D:'+q.id}; return q; }; }
{ const g=GEN.zoom; GEN.zoom=function(topic,level){ const q=g(topic,level); const w=q&&EW[(q.refs||[])[0]]; if(w&&DENSE17.has(w.m)&&q.zoom) q.zoom={seed:'D:'+q.id}; return q; }; }
/* detail/zoom questions about films or animation kept from earlier sessions are retired */
usable=(us=>function(q){ if(q&&(q.zoom||q.det||q.gk==='det')){ const w=EW[(q.refs||[])[0]]; const m=(w&&w.m)||q.medium; if(m&&!DET_MED.includes(m)) return false; } return us(q); })(usable);
{ const st=document.createElement('style'); st.textContent=`.mvb17{font:inherit;color:inherit;background:none;border:0;border-bottom:1.5px dashed currentColor;padding:2px 0;cursor:pointer;text-align:left;min-height:32px}.mvb17 i{font-style:normal;font-size:12px;opacity:.7;white-space:nowrap}
.mvp17{border-left:3px solid currentColor;padding:4px 0 6px 12px;margin:4px 0 12px}.mvp17 .exp{margin:6px 0 8px;font-size:15px}.mvl17{display:flex;flex-wrap:wrap;gap:6px;align-items:center}`; document.head.appendChild(st); }
