/* ================= v30 (Parti 18): photography and new media clusters (works + idea slides) on the v27 tradition engine ================= */
const DATA18=/*__DATA18__*/null;
const isPM=c=>isTrad(c)&&(c.br==='photo'||c.br==='newmedia');
const NEAR18=(DATA18&&DATA18.near)||{}, TECH18=(DATA18&&DATA18.tech)||{};
Object.assign(NEAR15,NEAR18);
if(DATA18){ Object.assign(NOTE15,DATA18.notes); Object.keys(DATA18.tk).forEach(id=>{ if(EW[id]) EW[id].tk=DATA18.tk[id]; }); }
(function(){ if(!DATA18) return;
  DATA18.clusters.forEach(c=>{ if(CL[c.id]) return; c.pids=[]; c.allP=[]; K25[c.id]='trad'; c._r25={kind:'trad',core:[],r2:[],r3:[]};
    ['core','w2','w3'].forEach(k=>{ c[k]=(c[k]||[]).filter(id=>EW[id]); }); LEARN.clusters.push(c); CL[c.id]=c; if(DATA18.thumbs[c.id]) CL_THUMB[c.id]=DATA18.thumbs[c.id]; }); })();
/* labels per branch: the tradition engine says "work" */
const LW18={photo:{
 tr:{kTrad:'Fotoğraf kümesi',twWorks:'fotoğraf',twNew:'yeni',twAll:'Bu kümenin bütün fotoğrafları',qTrad:'Bu fotoğraf hangi döneme ya da akıma ait?',qOddW:'Hangisi bu kümenin fotoğraflarından biri değil?',idea:'Fotoğraf dili',tech:'Teknik',qDec:'Slaytta gördüğün bu fotoğraf hangi on yılda çekildi?',qTech:'Slaytta gördüğün bu fotoğraf hangi teknikle yapıldı?',qWho:'Slaytta gördüğün bu fotoğrafı kim çekti?'},
 fr:{kTrad:'Groupe de photographie',twWorks:'photographies',twNew:'nouvelle(s)',twAll:'Toutes les photographies du groupe',qTrad:'À quelle période ou à quel courant appartient cette photographie ?',qOddW:'Laquelle de ces photographies n\'appartient pas à ce groupe ?',idea:'Langage photographique',tech:'Technique',qDec:'De quelle décennie date cette photographie vue sur les diapositives ?',qTech:'Avec quelle technique a été faite cette photographie vue sur les diapositives ?',qWho:'Qui a pris cette photographie vue sur les diapositives ?'},
 en:{kTrad:'Photography cluster',twWorks:'photographs',twNew:'new',twAll:'All photographs in this cluster',qTrad:'Which period or movement does this photograph belong to?',qOddW:'Which of these photographs does not belong to this cluster?',idea:'Photographic language',tech:'Technique',qDec:'In which decade was this photograph from the slides taken?',qTech:'Which technique was used for this photograph from the slides?',qWho:'Who took this photograph from the slides?'}},
 newmedia:{
 tr:{kTrad:'Yeni medya kümesi',twWorks:'eser',twNew:'yeni',twAll:'Bu kümenin bütün eserleri',qTrad:'Bu eser hangi yeni medya alanına ait?',qOddW:'Hangisi bu kümenin eserlerinden biri değil?',idea:'Kavram',tech:'Araç',qDec:'Slaytta gördüğün bu eser hangi on yılda yapıldı?',qTech:'Slaytta gördüğün bu eserin temel aracı nedir?',qWho:'Slaytta gördüğün bu eser kimin?'},
 fr:{kTrad:'Groupe de nouveaux médias',twWorks:'œuvres',twNew:'nouvelle(s)',twAll:'Toutes les œuvres du groupe',qTrad:'À quel domaine des nouveaux médias appartient cette œuvre ?',qOddW:'Laquelle de ces œuvres n\'appartient pas à ce groupe ?',idea:'Idée',tech:'Moyen',qDec:'De quelle décennie date cette œuvre vue sur les diapositives ?',qTech:'Quel est le moyen principal de cette œuvre vue sur les diapositives ?',qWho:'De qui est cette œuvre vue sur les diapositives ?'},
 en:{kTrad:'New media cluster',twWorks:'works',twNew:'new',twAll:'All works in this cluster',qTrad:'Which field of new media does this work belong to?',qOddW:'Which of these works does not belong to this cluster?',idea:'Idea',tech:'Medium',qDec:'In which decade was this work from the slides made?',qTech:'What is the main medium of this work from the slides?',qWho:'Who made this work from the slides?'}}};
const lw18=(c,k,lg)=>LW18[c.br][lg||S.lang][k];
const LK18=['kTrad','twWorks','twNew','twAll','qTrad','qOddW'];
function withPM(c,fn){ if(!isPM(c)) return fn(); const keep={}; ['tr','fr','en'].forEach(lg=>{ keep[lg]={}; LK18.forEach(k=>{ keep[lg][k]=LT[lg][k]; LT[lg][k]=LW18[c.br][lg][k]; }); });
  try{ return fn(); } finally { ['tr','fr','en'].forEach(lg=>Object.assign(LT[lg],keep[lg])); } }
const techL18=(k,lg)=>{ const t=TECH18[k]; return t?(t[lg]||t.en):''; };
const techX18=(k,lg)=>{ const t=TECH18[k]; return t&&t['x'+lg]?t['x'+lg]:''; };
/* small clusters show four works, so that the warm-up has unseen ones */
twFor=(tf=>function(c,L){ const r=tf(c,L); if(!isPM(c)||twAll(c).length>8||r.length<5) return r; const drop=r.filter(id=>!c.core.includes(id)); const x=rnd(drop.length?drop:r); return r.filter(id=>id!==x); })(twFor);
slideList=(sl=>function(c){ const L=sl(c); if(!isPM(c)||!c.cs) return L; L.splice(1,0,...c.cs.map((z,i)=>({k:'cs',i}))); return L; })(slideList);
{ const rs=renderSlides; renderSlides=function(){ const s=S.session; const c=s&&s.flow&&CL[s.flow.cl]; if(!isPM(c)||V.view!=='slides') return rs.apply(this,arguments);
  const sl=slideList(c), lg=S.lang; const i=Math.max(0,Math.min(sl.length-1,s.flow.i||0)); const x=sl[i];
  if(x.k==='cs'){ s.flow.i=i; setBand(groupRegion(c)); const z=c.cs[x.i], w=EW[z.w];
    const body=`<span class="sh" style="margin-top:0">${esc(lw18(c,'idea'))} · ${x.i+1} / ${c.cs.length}</span><h1 class="qtitle">${esc(z.h[lg]||z.h.en)}</h1><p class="exp">${rich(z.t[lg]||z.t.en,lg)}</p>${w?`<p class="note">${esc(wTitle(w,lg))} — ${esc(wName(w,lg))}, ${esc(yApprox(w,lg))}</p>`:''}`;
    const head=`<div class="qhead"><span class="qnum" style="font-size:24px">${esc(L(c.n))}</span><div class="qtags"><span>${i+1}/${sl.length}</span></div></div>`;
    $('app').innerHTML=renderBand(head)+`<main class="slides"><div class="qwrap"><div class="qmedia">${workImg(w)}</div><div class="qbody">${body}${navHTML15(sl,i)}</div></div></main>`+renderMenu(); save(); return; }
  const r=withPM(c,()=>rs.apply(this,arguments));
  try{ if(x.k==='tw'){ const w=EW[x.w], tws=sl.filter(z=>z.k==='tw'); const qb=document.querySelector('main.slides .qbody'); const h=qb&&qb.querySelector('.sh'); if(h) h.textContent=`${tws.indexOf(x)+1} / ${tws.length}`+(wName(w,lg)?` · ${wName(w,lg)}`:'');
      const n=qb&&qb.querySelector('p.note'), t=w.tk&&techL18(w.tk,lg); if(n&&t&&!n.dataset.tk){ n.dataset.tk=1; n.textContent+=` · ${lw18(c,'tech')}: ${t}`; } } }catch(e){ if(window.console) console.warn('pm18',e); }
  return r; }; }
clCard=(cc=>function(c){ return withPM(c,()=>cc(c)); })(clCard);
tradQ=(tq=>function(c,w,flow,kind){ const id=withPM(c,()=>tq(c,w,flow,kind)); const q=id&&BANK.get(id); if(q&&isPM(c)){ q.topics=[c.g,c.br]; q.medium=c.br; } return id; })(tradQ);
{ const mc=makeCheck; makeCheck=function(c){ if(!isPM(c)) return mc(c); const tw=twList(c).map(id=>EW[id]); const out=[]; const tp={topics:[c.g,c.br]}; const br=c.br;
    /* technique of a slide work, else its maker */
    { const ws=tw.filter(w=>w.tk&&TECH18[w.tk]&&techX18(w.tk,'en')); let done=false;
      if(ws.length&&(Math.random()<0.6||tw.filter(w=>wCre(w)).length<1)){ const w=rnd(ws); const near=DATA18.conf&&DATA18.conf[w.tk]||[]; const pool=Object.keys(TECH18).filter(k=>TECH18[k].m===TECH18[w.tk].m&&k!==w.tk&&!near.includes(k));
        if(pool.length>=3){ out.push(mkMcq('chk-t18',[c.id,w.id],w,2,'check',w.tk,sample(pool,3),(a,lg)=>techL18(a,lg),lg=>lw18(c,'qTech',lg),lg=>`${techX18(w.tk,lg)} ${wExp(w,lg)}`,Object.assign({},tp))); done=true; } }
      if(!done){ const mk=tw.filter(w=>wCre(w)); const w=mk.length?rnd(mk):null; const p=w&&wCre(w); if(p){ const gs=g=>CAT.people.filter(z=>z.id!==p.id&&(z.m||[]).some(m=>m==='photo'||m==='newmedia')&&(z.g||[]).includes(g)); let pool=gs(c.g); if(pool.length<3) pool=[...new Set(pool.concat((NEAR18[c.g]||[]).flatMap(gs)))];
          if(pool.length>=3) out.push(mkMcq('chk-w18',[c.id,w.id],w,2,'check',p,sample(pool,3),(a,lg)=>a.n[lg]||a.n.en,lg=>lw18(c,'qWho',lg),lg=>wExp(w,lg),Object.assign({},tp))); } } }
    /* decade */
    { const w=rnd(tw); const d=dec16(w.y); const dist=sample([d-30,d-20,d-10,d+10,d+20,d+30].filter(x=>x>=(br==='photo'?1820:1950)&&x<=2020),3);
      if(dist.length===3) out.push(mkMcq('chk-d18',[c.id,w.id],w,2,'check',d,dist,(a,lg)=>dlab16(a,lg),lg=>lw18(c,'qDec',lg),lg=>wExp(w,lg),Object.assign({},tp))); }
    /* odd one out by title */
    { const three=shuffle(tw.slice()).slice(0,3); const cf=g=>CAT.works.filter(w=>(w.g||[]).includes(g)&&!(w.g||[]).includes(c.g)&&(w.m==='photo'||w.m==='newmedia')); const ogs=(NEAR18[c.g]||[]).filter(g=>EG[g]&&cf(g).length); const og=ogs.length?rnd(ogs):null; const cand=og?cf(og):[];
      if(three.length===3&&cand.length){ const odd=rnd(cand);
        out.push(mkMcq('chk-o15',[c.id,odd.id,three.map(w=>w.id).sort().join(',')],null,2,'check',odd,three,(w,lg)=>wTitle(w,lg),lg=>lw18(c,'qOddW',lg),lg=>`${wTitle(odd,lg)} (${wName(odd,lg)}): ${gLab15(og,lg)}. ${three.map(w=>wTitle(w,lg)).join(', ')}: ${L(c.n)}.`,Object.assign({noimg:1},tp),EW[c.rep])); } }
    return out; }; }
PRE27.add('chk-t18'); PRE27.add('chk-w18'); PRE27.add('chk-d18');
/* generated "who?" / "which work?": distractors from the same or a neighbouring photography / new media group */
['who','which'].forEach(k=>{ const g0=GEN[k]; if(!g0) return; GEN[k]=function(topic,level){ const q=g0(topic,level); try{ const w=q&&q.refs&&q.refs.length===1&&EW[q.refs[0]]; const g=w&&(w.m==='photo'||w.m==='newmedia')&&(w.g||[]).find(x=>NEAR18[x]); if(!g) return q;
    const fam=[g].concat(NEAR18[g]);
    if(k==='who'){ const p=wCre(w); if(!p) return q; const cand=CAT.people.filter(x=>x.id!==p.id&&x.w.length&&(x.m||[]).includes(w.m)&&(x.g||[]).some(z=>fam.includes(z))&&x.n.en!==p.n.en);
      const same=cand.filter(x=>(x.g||[]).includes(g)); const pool=same.length>=3?same:cand; if(pool.length<3) return q; const dist=sample(pool,3);
      setOpts(q,p,dist,(o,lg)=>o.n[lg]); q.pids=q.en.opts.map(n=>([p].concat(dist).find(x=>x.n.en===n)||{}).id); }
    else { const cand=CAT.works.filter(x=>x.id!==w.id&&x.m===w.m&&(x.g||[]).some(z=>fam.includes(z))&&wTitle(x,'en')!==wTitle(w,'en'));
      const same=cand.filter(x=>(x.g||[]).includes(g)); const pool=same.length>=3?same:cand; if(pool.length<3) return q; setOpts(q,w,sample(pool,3),(o,lg)=>wTitle(o,lg)); }
  }catch(e){ if(window.console) console.warn('gen18',e); } return q; }; });
