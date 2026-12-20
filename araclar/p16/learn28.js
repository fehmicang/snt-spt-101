/* ================= v28 (Parti 16): design & graphics — work-based design clusters on the v27 tradition engine ================= */
const DATA16=/*__DATA16__*/null;
Object.assign(LT.tr,{kDes:'Tasarım kümesi',qDec:'Slaytta gördüğün bu tasarım hangi on yılda yapıldı?',qTy:'Slaytta gördüğün bu eser ne tür bir tasarım?',twTy:'Tür'});
Object.assign(LT.fr,{kDes:'Groupe de design',qDec:'De quelle décennie date ce design vu sur les diapositives ?',qTy:'De quel type de design s\'agit-il (œuvre vue sur les diapositives) ?',twTy:'Type'});
Object.assign(LT.en,{kDes:'Design cluster',qDec:'In which decade was this design from the slides made?',qTy:'What kind of design is this work from the slides?',twTy:'Type'});
const TY16={manuscript:{tr:'El yazması kitap',fr:'Manuscrit',en:'Manuscript'},printed:{tr:'Basılı kitap ya da baskı',fr:'Livre ou estampe imprimé',en:'Printed book or print'},
 calligraphy:{tr:'Hat levhası ya da sayfası',fr:'Calligraphie',en:'Calligraphy piece'},poster:{tr:'Afiş',fr:'Affiche',en:'Poster'},magazine:{tr:'Dergi kapağı ya da sayfası',fr:'Couverture ou page de revue',en:'Magazine cover or page'},
 furniture:{tr:'Mobilya',fr:'Meuble',en:'Furniture'},object:{tr:'Kullanım nesnesi',fr:'Objet usuel',en:'Everyday object'},garment:{tr:'Giysi',fr:'Vêtement',en:'Garment'},
 logo:{tr:'Logo ya da amblem',fr:'Logo ou emblème',en:'Logo or emblem'},chart:{tr:'Diyagram, harita ya da piktogram',fr:'Diagramme, carte ou pictogramme',en:'Chart, map or pictogram'},
 vehicle:{tr:'Taşıt',fr:'Véhicule',en:'Vehicle'},textile:{tr:'Kumaş deseni',fr:'Motif textile',en:'Textile pattern'}};
const TYCONF16={manuscript:['calligraphy','printed'],printed:['manuscript','magazine','calligraphy'],calligraphy:['manuscript','printed'],magazine:['printed','poster'],poster:['magazine','printed'],object:['vehicle'],vehicle:['object'],chart:['logo'],logo:['chart']};
const NEAR16={'d-mbook':['d-isl','d-easia','d-type1','d-nouv'],'d-easia':['d-isl','d-mbook','d-type1','d-deco'],'d-isl':['d-mbook','d-easia','d-type1','d-nouv'],
 'd-belle':['d-nouv','d-vienna','d-poster','d-deco'],'d-vienna':['d-nouv','d-belle','d-avant','d-mod'],'d-sov':['d-avant','d-poster','d-usgov','d-mod'],'d-avant':['d-sov','d-type2','d-mod','d-vienna'],
 'd-deco':['d-mod','d-vienna','d-ind','d-belle'],'d-usgov':['d-poster','d-sov','d-deco','d-logo'],'d-info':['d-type2','d-logo','d-olymp','d-avant'],'d-logo':['d-type2','d-olymp','d-ind','d-info'],
 'd-olymp':['d-logo','d-type2','d-info','d-mid'],'d-couture':['d-nouv','d-deco','d-radical','d-mid'],'d-radical':['d-ital','d-mid','d-ind','d-mod']};
Object.assign(NEAR15,NEAR16);
if(DATA16&&DATA16.notes) Object.assign(NOTE15,DATA16.notes);
if(DATA16&&DATA16.ty) Object.keys(DATA16.ty).forEach(id=>{ if(EW[id]) EW[id].ty=DATA16.ty[id]; });
const isDes=c=>isTrad(c)&&c.br==='design';
(function(){ if(!DATA16) return;
  DATA16.clusters.forEach(c=>{ if(CL[c.id]) return; c.pids=[]; c.allP=[]; K25[c.id]='trad'; c._r25={kind:'trad',core:[],r2:[],r3:[]};
    c.core=c.core.filter(id=>EW[id]); c.w2=(c.w2||[]).filter(id=>EW[id]); c.w3=(c.w3||[]).filter(id=>EW[id]);
    LEARN.clusters.push(c); CL[c.id]=c; if(DATA16.thumbs&&DATA16.thumbs[c.id]) CL_THUMB[c.id]=DATA16.thumbs[c.id]; }); })();
const fieldOf16=c=>isDes(c)?'design':'sculpture';
/* the label "tradition cluster" reads "design cluster" for design clusters */
function withDesLabel(c,fn){ if(!isDes(c)) return fn(); const keep={}; ['tr','fr','en'].forEach(lg=>{ keep[lg]=LT[lg].kTrad; LT[lg].kTrad=LT[lg].kDes; });
  try{ return fn(); } finally { ['tr','fr','en'].forEach(lg=>{ LT[lg].kTrad=keep[lg]; }); } }
{ const rs=renderSlides; renderSlides=function(){ const s=S.session; const c=s&&s.flow&&CL[s.flow.cl]; return withDesLabel(c,()=>rs.apply(this,arguments)); }; }
clCard=(cc=>function(c){ return withDesLabel(c,()=>cc(c)); })(clCard);
/* slide of a design work: add its type next to the date */
{ const rs=renderSlides; renderSlides=function(){ const r=rs.apply(this,arguments); try{ const s=S.session; const c=s&&s.flow&&CL[s.flow.cl]; if(!isDes(c)||V.view!=='slides') return r;
    const x=slideList(c)[s.flow.i||0]; if(!x||x.k!=='tw') return r; const w=EW[x.w]; const t=w&&w.ty&&TY16[w.ty]; const n=document.querySelector('main.slides .qbody p.note'); if(t&&n&&!n.dataset.ty){ n.dataset.ty=1; n.textContent+=' · '+LT[S.lang].twTy+': '+t[S.lang]; } }catch(e){} return r; }; }
/* warm-up "which tradition?" with the right field tag */
tradQ=(tq=>function(c,w,flow,kind){ const id=tq(c,w,flow,kind); const q=id&&BANK.get(id); if(q&&isDes(c)){ q.topics=[c.g,'design']; q.medium='design'; } return id; })(tradQ);
function dec16(y){ return Math.floor(y/10)*10; }
function dlab16(d,lg){ if(lg==='tr'){ const m={0:"'ler",10:"'lar",20:"'ler",30:"'lar",40:"'lar",50:"'ler",60:"'lar",70:"'ler",80:"'ler",90:"'lar"}; return d+(m[d%100]||"'ler"); } return lg==='fr'?'Années '+d:d+'s'; }
{ const mc=makeCheck; makeCheck=function(c){ if(!isDes(c)) return mc(c); const tw=twList(c).map(id=>EW[id]); const out=[];
    /* decade (from 1800) or century of a slide work; Olympic graphics show their year, so they get the type question instead */
    { const ws=tw.filter(w=>c.g!=='d-olymp'); if(ws.length){ const w=rnd(ws);
      if(w.y>=1800){ const d=dec16(w.y); const dist=sample([d-30,d-20,d-10,d+10,d+20,d+30].filter(x=>x<=2020),3);
        out.push(mkMcq('chk-d16',[c.id,w.id],w,2,'check',d,dist,(a,lg)=>dlab16(a,lg),lg=>LT[lg].qDec,lg=>`${wExp(w,lg)}`,{topics:[c.g,'design']})); }
      else { const c0=cent15(w.y); const dist=sample([c0-2,c0-1,c0+1,c0+2].filter(x=>x>0&&x<=21),3);
        out.push(mkMcq('chk-c15',[c.id,w.id],w,2,'check',c0,dist,(a,lg)=>clab15(a,lg),lg=>LT[lg].qCent,lg=>`${wExp(w,lg)}`,{topics:[c.g,'design']})); } } }
    /* kind of object */
    { const ws=tw.filter(w=>w.ty&&TY16[w.ty]); if(ws.length){ const w=rnd(ws); const t=w.ty; const ex=new Set([t].concat(TYCONF16[t]||[])); const dist=sample(Object.keys(TY16).filter(x=>!ex.has(x)),3);
      out.push(mkMcq('chk-t16',[c.id,w.id],w,2,'check',t,dist,(a,lg)=>TY16[a][lg],lg=>LT[lg].qTy,lg=>`${LT[lg].twTy}: ${TY16[t][lg]}. ${wExp(w,lg)}`,{topics:[c.g,'design']})); } }
    /* odd one out: three slide works + one design work from a neighbouring group */
    { const three=shuffle(tw.slice()).slice(0,3); const og=rnd((NEAR16[c.g]||[]).filter(g=>EG[g])); const cand=og?CAT.works.filter(w=>(w.g||[]).includes(og)&&(w.m==='design'||w.m==='print')):[];
      if(three.length===3&&cand.length){ const odd=rnd(cand);
        out.push(mkMcq('chk-o15',[c.id,odd.id,three.map(w=>w.id).sort().join(',')],null,2,'check',odd,three,(w,lg)=>wTitle(w,lg),lg=>LT[lg].qOddW,lg=>`${wTitle(odd,lg)}: ${gLab15(og,lg)}. ${three.map(w=>wTitle(w,lg)).join(', ')}: ${L(c.n)}.`,{topics:[c.g,'design'],noimg:1},EW[c.rep])); } }
    return out; }; }
/* generated "who?" / "which work?" on design groups: distractors are designers / design works from the same or a neighbouring group */
['who','which'].forEach(k=>{ const g0=GEN[k]; if(!g0) return; GEN[k]=function(topic,level){ const q=g0(topic,level); try{ const w=q&&q.refs&&q.refs.length===1&&EW[q.refs[0]]; const g=w&&(w.g||[]).find(x=>NEAR16[x]); if(!g) return q;
    const fam=[g].concat(NEAR16[g]);
    if(k==='who'){ const p=wCre(w); if(!p) return q; const cand=CAT.people.filter(x=>x.id!==p.id&&x.w.length&&(x.m||[]).includes('design')&&(x.g||[]).some(z=>fam.includes(z))&&x.n.en!==p.n.en);
      const same=cand.filter(x=>(x.g||[]).includes(g)); const pool=same.length>=3?same:cand; if(pool.length<3) return q; const dist=sample(pool,3);
      setOpts(q,p,dist,(o,lg)=>o.n[lg]); q.pids=q.en.opts.map(n=>([p].concat(dist).find(x=>x.n.en===n)||{}).id); }
    else { const cand=CAT.works.filter(x=>x.id!==w.id&&(x.m==='design'||x.m==='print')&&(x.g||[]).some(z=>fam.includes(z))&&wTitle(x,'en')!==wTitle(w,'en'));
      const same=cand.filter(x=>(x.g||[]).includes(g)); const pool=same.length>=3?same:cand; if(pool.length<3) return q; setOpts(q,w,sample(pool,3),(o,lg)=>wTitle(o,lg)); }
  }catch(e){ if(window.console) console.warn('gen16',e); } return q; }; });
