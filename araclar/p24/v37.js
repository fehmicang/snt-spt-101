/* ================= v37 (Parti 24): museum pool, other angles of the same work, and a director that keeps rounds free of repeats ================= */
const BASEW=CAT.works.slice();
const HURL=(i,m)=>i[0]==='n'?`https://api.nga.gov/iiif/${m}/full/!1200,1200/0/default.jpg`:i[0]==='c'?`https://openaccess-cdn.clevelandart.org/${m}/${m}_web.jpg`:`https://images.metmuseum.org/CRDImages/${m.replace(' ','/web-large/')}.jpg`;
const HFROM={n:['National Gallery of Art','https://www.nga.gov/artworks/'],c:['Cleveland Museum of Art','https://clevelandart.org/art/'],m:['The Met','https://www.metmuseum.org/art/collection/search/']};
store=(st=>function(k,v){ if(k==='imgcache10'&&v){ const o={}; for(const x in v) if(!x.startsWith('H:')) o[x]=v[x]; v=o; } return st(k,v); })(store);
(window.HAVUZ||[]).forEach(r=>{ const [i,a,t,y,yp,m,reg,g,lv,im]=r; const p=EP['p:'+a]; if(!p) return; const id='h:'+i; if(EW[id]) return; const sib=p.w.map(x=>EW[x]).filter(Boolean);
  const rt=sib.map(w=>wTopics(w).find(z=>/^r-/.test(z))).find(Boolean); const F=HFROM[i[0]]; const lk=F[1]+(i[0]==='c'?im:i.slice(1));
  const w={id,t:{tr:t,fr:t,en:t},y,yp,m,r:reg,g,lv:lv===2||p.fam?(p.fam?2:3):lv,q:[],c:['p:'+a],src:'H:'+i,hv:1,img:{src:HURL(i,im),link:lk,credit:'',lic:'Public domain',from:F[0]}};
  w.tp=[...new Set([...g,m,...(rt?[rt]:[]),...(p.f||sib.some(z=>z.women)?['women']:[])])]; if(sib.some(z=>z.women)) w.women=1;
  CAT.works.push(w); EW[id]=w; p.w.push(id); AUTO[w.src]={src:w.img.src,artist:'',lic:'Public domain · '+F[0],link:lk}; });
/* street art: free photographs of murals and public sculptures */
if(window.SOKAK){ SOKAK.people.forEach(p=>{ if(!EP[p.id]){ CAT.people.push(p); EP[p.id]=p; } });
  SOKAK.works.forEach(w=>{ if(EW[w.id]||!EP[w.c[0]]) return; w.q=[]; w.src='H:'+w.id; const rt={europe:'r-europe',namerica:'r-namerica',americas:'r-latam',africa:'r-africa'}[w.r]; w.tp=w.g.concat([w.m,rt].filter(Boolean)); CAT.works.push(w); BASEW.push(w); EW[w.id]=w; EP[w.c[0]].w.push(w.id); AUTO[w.src]={src:w.img.src,artist:'',lic:'Wikimedia Commons',link:w.img.link}; });
  const c=CL['ct-street']; if(c){ c._r25=null; buildRings(c); } }
/* museum titles are in the original language: they never appear as "which work?" answers */
const withBase=fn=>{ const sv=CAT.works; CAT.works=BASEW; try{ return fn(); } finally{ CAT.works=sv; } };
GEN.which=(g=>function(t,l){ return withBase(()=>g(t,l)); })(GEN.which);
['det','zoom'].forEach(k=>{ GEN[k]=(g=>function(t,l){ const q=g(t,l); if(!q||(q.dk||q.zk)!=='which') return q; return withBase(()=>g(t,l)); })(GEN[k]); });
/* ---------- questions that only ask for the name of the group we are already in ---------- */
const CATN=new Set(); { const nn=s=>String(s||'').toLowerCase().trim(); Object.values(EG).forEach(g=>g.n&&CATN.add(nn(g.n.tr))); Object.values(TOPIC_BY_KEY).forEach(t=>CATN.add(nn(t.tr))); }
const CATM=/hang[iı][^?]*(akım|gelene|dönem|ekol|alanına|okul)|ne tür bir|^Akımları|^Bu akımları|^Gelenekleri|kendi akım/i;
const isCat=q=>{ if(!q||q.type==='card') return false; if(q._cat!==undefined) return q._cat; const t=q.tr||q.en||{}; let r=!!(q.mov||q.ck==='mov'||q.ck==='man'||q.dk==='mov'||q.zk==='mov'||['trad15','mov','smov','mov14','amov','cmov','rper','mat15'].includes(q.gk)||CATM.test(t.q||'')||/^Üçü aynı (dönem|yüzyıl|akım)/.test(t.q||''));
  if(!r&&t.opts) r=t.opts.filter(o=>CATN.has(String(o).toLowerCase().trim())).length>=3; try{ Object.defineProperty(q,'_cat',{value:r,enumerable:false,configurable:true}); }catch(e){} return r; };
const clOf=t=>typeof t==='string'&&t.startsWith('k:')?CL[t.slice(2)]:null;
const narrow37=t=>{ if(clOf(t)) return true; const p=scp(t); const k=p?p[1]:t; return !!(EG[k]||PERIOD_IDS.includes(k)); };
candidates=(cf=>function(t,u){ const c=cf(t,u); return narrow37(t)?c.filter(q=>!isCat(q)):c; })(candidates);
/* ---------- which works does a question show? ---------- */
const n37=s=>String(s||'').normalize('NFKD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[^a-z0-9]+/g,' ').trim(); const f37=u=>{ try{ u=decodeURIComponent(u); }catch(e){} return n37(u.split('/').pop().split('?')[0]); };
const WKM={},FNM={},TTM=[]; BASEW.forEach(w=>{ if(w.wk) WKM[n37(w.wk)]=w.id; if(w.img&&w.img.src) FNM[f37(w.img.src)]=w.id; const t=n37(w.t.en), a=w.c&&EP[w.c[0]]?n37(EP[w.c[0]].n.en).split(' ').pop():''; if(t.length>4) TTM.push([t,a,w.id]); });
const SUBJ={}; function subj37(q){ if(!q||q.type==='card') return []; const r=(q.refs||[]).filter(x=>EW[x]); if(r.length) return r; if(SUBJ[q.id]) return SUBJ[q.id]; let o=[]; const sr=q.search||{}; const s=n37(((sr.wiki||{}).en||'')+' '+(sr.commons||'')+' '+(q.look||'')); const wk=n37((sr.wiki||{}).en);
  if(q.img&&q.img.src){ const f=f37(q.img.src); o=[FNM[f]||'f:'+f]; } else if(wk&&WKM[wk]) o=[WKM[wk]]; else if(s){ const h=TTM.find(x=>(' '+s+' ').includes(' '+x[0]+' ')&&(!x[1]||x[0].length>12||s.includes(x[1]))); o=[h?h[2]:'k:'+(wk||s)]; } return (SUBJ[q.id]=o); }
function ans37(q){ const o=new Set(); const e=q.en||q.tr||{}; if(e.opts&&q.answer!=null) o.add(n37(e.opts[q.answer])); const r=(q.refs||[]); if(r.length===1&&EW[r[0]]&&EW[r[0]].c) o.add(n37((EP[EW[r[0]].c[0]]||{n:{}}).n.en)); return [...o].filter(Boolean); }
const bid37=q=>String(q.id).replace(/~\d+$/,'');
const stem37=q=>q.type==='card'?'card':q.type==='mcq'&&!q.gk?'mcq':q.gk==='det'||q.gk==='zoom'?q.gk:(q.tr&&q.tr.q||q.type).slice(0,40);
/* the price of asking q next, given everything already asked in this round */
function hist37(){ const s=S.session; const h={n:0,bid:{},sub:{},last:{},ac:{},al:{},st:[],txt:0}; if(!s) return h; const ids=s.list.concat(s.review||[]); ids.forEach(id=>add37(h,BANK.get(id))); return h; }
function add37(h,q){ if(!q||q.type==='card') return h; const i=h.n++; const sb=subj37(q); sb.forEach(x=>{ h.sub[x]=(h.sub[x]||0)+1; h.last[x]=i; }); ans37(q).forEach(a=>{ h.ac[a]=(h.ac[a]||0)+1; h.al[a]=i; }); h.st.push(stem37(q)); if(!q.gen||q.id.includes('~')) h.bid[bid37(q)]=1; h.txt=sb.length?0:h.txt+1; return h; }
function cost37(q,h,t){ let c=h.bid[bid37(q)]?70:0; if(isCat(q)&&narrow37(t)) return 999; const cl=clOf(t); if(cl&&!q.kom&&EG[cl.g]&&EG[cl.g].k==='ce'&&(q.gk==='where'||/hangi (şehir|ülke)|şehrindedir/.test((q.tr&&q.tr.q)||''))) return 999; const multi=(q.refs||[]).length>1;
  subj37(q).forEach(x=>{ const n=h.sub[x]||0; if(!n) return; const gap=h.n-h.last[x]; const v=VIEWS[x]&&n<=VIEWS[x].length&&!multi; c+=((v?5:14)*n+(h.left&&!multi?18:0))*(multi?.4:1)+(gap<=1?60:gap<=4?30:gap<=9?12:0)*(multi?.5:1); });
  ans37(q).forEach(a=>{ const n=h.ac[a]||0; if(!n) return; const gap=h.n-h.al[a]; c+=3*n+(gap<=1?40:gap<=3?10:0); });
  const st=stem37(q), k=h.st.length; if(h.st[k-1]===st) c+=st==='Bu eser kimin?'?6:11; if(h.st[k-2]===st) c+=4; if((q.type==='match'||q.type==='order')&&!q.gk) c+=12*h.st.filter(x=>x===st).length; if(!subj37(q).length) c+=5+12*h.txt; return c; }
/* ---------- other angles of buildings and sculptures (Wikimedia Commons file numbers, resolved when shown) ---------- */
const VIEWS={}; Object.entries(window.ACILAR||{}).forEach(([k,v])=>{ if(EW['w:'+k]) VIEWS['w:'+k]=v; });
function view37(q){ const r=(q&&q.refs)||[]; if(r.length!==1||!VIEWS[r[0]]||q.type==='card'||q.noimg||q.gk==='det'||q.gk==='zoom') return q; if(q.ik0===undefined) q.ik0=q.ik||null; S.vv=S.vv||{}; const n=VIEWS[r[0]].length+1; const i=S.vv[r[0]]=((S.vv[r[0]]||0)+1)%n; const k='V:'+r[0]+':'+i;
  if(i&&AUTO[k]!==false) q.ik=k; else if(q.ik0) q.ik=q.ik0; else delete q.ik; return q; }
const VB={}; async function loadView(q){ const [,,,]=[]; const ref=q.ik.slice(2,q.ik.lastIndexOf(':')); if(VB[ref]) return VB[ref]; const ids=VIEWS[ref]||[]; const back=()=>{ if(q.ik0) q.ik=q.ik0; else delete q.ik; };
  return (VB[ref]=(async()=>{ let ok=false; const k=q.ik; try{ const j=await (await fetch('https://commons.wikimedia.org/w/api.php?action=query&format=json&origin=*&prop=imageinfo&iiprop=url%7Cextmetadata&iiextmetadatafilter=Artist%7CLicenseShortName&iiurlwidth=1200&pageids='+ids.join('%7C'))).json();
      ids.forEach((p,i)=>{ const x=j.query.pages[p]; const f=x&&x.imageinfo&&x.imageinfo[0]; const e=(f&&f.extmetadata)||{}; AUTO['V:'+ref+':'+(i+1)]=f?{src:f.thumburl||f.url,artist:String((e.Artist||{}).value||'').replace(/<[^>]+>/g,'').trim().slice(0,80),lic:[(e.LicenseShortName||{}).value,'Wikimedia Commons'].filter(Boolean).join(' · '),link:f.descriptionurl}:false; }); ok=!!AUTO[k]; store('imgcache10',AUTO); }catch(e){}
    delete VB[ref]; if(!ok) back(); if(V.view==='quiz'&&currentQ()===q){ if(ok) renderQuiz(); else loadAuto(q); } })()); }
loadAuto=(la=>function(q){ if(q&&typeof q.ik==='string'&&q.ik.startsWith('V:')){ if(AUTO[q.ik]) return Promise.resolve(); return loadView(q); } return la(q); })(loadAuto);
imgFail=(f=>function(id){ const q=BANK.get(id); if(q&&typeof q.ik==='string'&&q.ik.startsWith('V:')){ AUTO[q.ik]=false; if(q.ik0) q.ik=q.ik0; else delete q.ik; if(V.view==='quiz'&&currentQ()===q) renderQuiz(); return; } return f(id); })(imgFail);
/* ---------- neighbours: works close in time and field, used when a small cluster runs out of unseen works ---------- */
let WIDE=null; const WSET={}; function wide37(c){ if(WSET[c.id]) return WSET[c.id]; const own=CAT.works.filter(w=>wFits(w,'k:'+c.id)); const M=new Set(own.map(w=>w.m)); const ys=own.map(w=>w.y).filter(y=>y!=null).sort((a,b)=>a-b); const mid=ys[ys.length>>1]||1900; const nb=new Set(NEAR15[c.g]||[]); const os=new Set(own.map(w=>w.id));
  const L=CAT.works.filter(w=>!os.has(w.id)&&M.has(w.m)&&w.y!=null&&wImgOK(w)).map(w=>[w,Math.abs(w.y-mid)/20+(w.g.some(g=>nb.has(g)||(EG[c.g]&&EG[c.g].k==='movement'&&EG[g]&&EG[g].k==='movement'&&Math.abs(EG[g].o-EG[c.g].o)<=2))?0:3)+(own.some(o=>o.r===w.r)?0:2)]).sort((a,b)=>a[1]-b[1]).filter(x=>x[1]<=6).slice(0,30).map(x=>x[0].id); return (WSET[c.id]=new Set(L)); }
wFits=(f=>function(w,t){ return WIDE&&clOf(t)?WIDE.has(w.id):f(w,t); })(wFits);
/* inside a cluster the wrong options come from the same field and years */
const near37=(k,fn)=>function(t,l){ const c=clOf(t)||clOf(S.session&&S.session.topic); if(!c) return fn(t,l); if(!c._m37) c._m37=new Set(CAT.works.filter(w=>w.m&&(w.g.includes(c.g)||(w.c&&(c.allP||[]).includes(w.c[0])))).map(w=>w.m)); const pw=pickWork, pp=CAT.people; pickWork=(a,b,n)=>pw(a,l,n);
  const ps=pp.filter(p=>(p.m||[]).some(m=>c._m37.has(m))); if(k==='who'&&ps.length>12) CAT.people=ps; try{ return fn(t,k==='when'?(l<=3?4:l):Math.max(l,5))||(k==='when'?fn(t,3):null); } finally{ pickWork=pw; CAT.people=pp; } };
['who','which','when'].forEach(k=>{ GEN[k]=near37(k,GEN[k]); });
/* warm-up of period clusters: no "which period?" any more — who, where, when, which, on works the slides did not show */
function on37(c,w,kinds){ const pw=pickWork; pickWork=(t,l,need)=>(!need||need(w))?w:null; try{ for(const k of kinds){ if(k==='which'&&w.hv) continue; let q=null; try{ q=GEN[k]('k:'+c.id,2); }catch(e){} if(q&&!isCat(q)&&(!q[S.lang]||!q[S.lang].opts||new Set(q[S.lang].opts).size===q[S.lang].opts.length)){ q.flow='warm'; addToBank(q,'gen9'); genKeep(q); return q.id; } } } finally{ pickWork=pw; } return null; }
makeWarm=(mw=>function(c){ if(!isTrad(c)) return mw(c); const tw=twList(c); let pool=CAT.works.filter(w=>wFits(w,'k:'+c.id)&&!tw.includes(w.id)&&wImgOK(w)); if(pool.length<4) pool=pool.concat(sample([...wide37(c)].map(x=>EW[x]).filter(Boolean),4-pool.length)); const out=[]; const orders=[['who','where','which'],['where','which','when'],['which','who','when'],['when','which','who']]; shuffle(pool).slice(0,4).forEach((w,i)=>{ const id=on37(c,w,orders[i].concat(['which','when','who'])); if(id) out.push(id); }); return out; })(makeWarm);
makeCheck=(mc=>function(c){ return mc(c).filter(id=>!isCat(BANK.get(id))); })(makeCheck);
function order37(warm,check){ const h=hist37(); const L=warm.concat(check).map(id=>BANK.get(id)).filter(Boolean); const out=[]; while(L.length){ let b=0,bc=1e9; L.forEach((q,i)=>{ const c=cost37(q,h,S.session.topic)+(q.flow==='check'?4:0)+i*.1; if(c<bc){ bc=c; b=i; } }); const q=L.splice(b,1)[0]; add37(h,q); view37(q); out.push(q.id); } return out; }
Object.assign(LT.tr,{qWarm:'Tanıştığın sanatçılardan biri: bu eser kimin?'}); Object.assign(LT.fr,{qWarm:'Un des artistes que tu viens de rencontrer : de qui est cette œuvre ?'}); Object.assign(LT.en,{qWarm:'One of the artists you just met: who made this work?'});
/* inside a cluster the 3-day pause for seen works is lifted (a cluster can be replayed); within the round the ban stays */
sibBlocked=(f=>function(r,x){ return f(r,x||!!clOf(S.session&&S.session.topic)); })(sibBlocked);
/* ---------- the director: draws several questions, asks the one that repeats least ---------- */
let PROBE=null, END37=0; const BANK_GC=id=>{ const q=BANK.get(id); if(q&&q.gen&&!(S.session&&S.session.list.includes(id))&&!GENQ[id]) BANK.delete(id); };
const _nAns37=s=>Object.values(s.ans).filter(a=>a&&!a.card).length;
startTopic=(f=>function(t){ const r=f(t); if(S.session&&!S.session.t37) S.session.t37=Date.now(); return r; })(startTopic);
/* a small cluster ends when it has nothing new to ask, instead of looping the same few pictures */
pickNext=(f=>function(t){ END37=0; const id=f(t); return END37?null:id; })(pickNext);
advance=(f=>function(i){ const r=f(i); if(END37&&V.waiting&&S.session){ END37=0; V.waiting=false; const s=S.session; if(!s.round) s.round={n:Math.max(1,_nAns37(s)),start:0,t0:s.t37||Date.now()}; else s.round.n=Math.max(1,roundStats(s).ids.length); toast({tr:'Bu kümenin eserleri bitti: tur burada tamam.',fr:'Tu as vu toutes les œuvres du groupe : fin de la partie.',en:'You have seen every work in this cluster: round complete.'}[S.lang]); finishRound(); } return r; })(advance); const BMEDIA={}; const gm37=n=>{ if(!Object.keys(BMEDIA).length) Object.entries(EG).forEach(([k,g])=>{ if(g.n){ const s=BMEDIA[g.n.tr]=BMEDIA[g.n.tr]||new Set(); BASEW.forEach(w=>{ if(w.g.includes(k)) s.add(w.m); }); } }); return BMEDIA[n]; };
/* outside clusters "which movement?" stays, but every option must exist in the field of the picture */
const odd37=q=>{ if(!isCat(q)||!q.tr||!q.tr.opts) return false; const w=EW[(q.refs||[])[0]]; const m=w?w.m:q.medium; return !!m&&q.tr.opts.some(o=>{ const s=gm37(o); return s&&s.size&&!s.has(m); }); };
addToBank=(f=>function(q,s){ if(PROBE&&q&&q.id&&!BANK.has(q.id)) PROBE.add(q.id); return f(q,s); })(addToBank);
genKeep=(f=>function(q){ if(!PROBE) f(q); })(genKeep);
maybeCard=(f=>function(id){ return PROBE?null:f(id); })(maybeCard);
organize=(f=>function(t){ const s=S.session; if(!s||PROBE) return f(t); const h=hist37(); const c=clOf(t); if(c) h.left=CAT.works.filter(w=>!h.sub[w.id]&&wFits(w,t)&&wImgOK(w)).length; let best=null,bc=1e9; PROBE=new Set();
  const see=id=>{ const q=id&&BANK.get(id); if(!q||s.list.includes(id)) return; let k=cost37(q,h,t); if(odd37(q)) k+=200; if(q.type==='card') k=900; if(k<bc){ bc=k; best=id; } };
  try{ const nk=s.list.filter(id=>(BANK.get(id)||{}).kom).length, okK=c&&nk<Math.floor(Math.max(0,h.n-8)/3); const share=okK&&h.n>9?.15:0; const go=(n,lim)=>{ for(let i=0;i<n&&bc>lim;i++){ try{ see(f(t)); }catch(e){} } };
    const wide=(n,lim)=>{ WIDE=wide37(c); try{ for(let i=0;i<n&&bc>lim;i++){ const k=rnd(['who','who','which','when','where']); let q=null; try{ q=GEN[k]&&GEN[k](t,Math.min(4,curLevel(t))); }catch(e){} if(q&&(q.refs||[]).length===1&&WIDE.has(q.refs[0])&&!S.seen[q.id]){ q.kom=1; addToBank(q,'gen9'); BANK.get(q.id).kom=1; see(q.id); } } } finally{ WIDE=null; } };
    if(c&&Math.random()<share) wide(6,9); go(scp(t)?5:10,5); if(okK&&bc>22) wide(10,9); if(bc>40) go(12,20);
    /* everything has been asked: the least recent bank question of the topic comes back as a fresh copy */
    if(bc>=900||!best){ const L=candidates(t,false).filter(q=>!q.gen).slice(0,400); let b=null,x=1e9; L.forEach(q=>{ const k=cost37(q,h,t)+Math.random(); if(k<x){ x=k; b=q; } }); if(b&&x<bc){ best=s.list.includes(b.id)?fresh35(b.id):b.id; bc=x; } } }
  finally{ const P=PROBE; PROBE=null; P.forEach(id=>{ if(id!==best) BANK.delete(id); }); }
  if(c&&bc>(h.left?48:30)&&!s.isReview&&Object.keys(s.ans).length>=10){ END37=1; BANK_GC(best); return null; } if(!best||bc>=900) return null; const q=BANK.get(best); if(q.gen) genKeep(q); view37(q); s.cost=(s.cost||[]).concat(Math.round(bc)).slice(-60); if(q.kom) return best; try{ return maybeCard(best)||best; }catch(e){ return best; } })(organize);
/* label on comparison questions */
const KOM={tr:'Karşılaştırma: aynı dönemden, kümenin dışından',fr:'Comparaison : même époque, hors du groupe',en:'Comparison: same period, outside the cluster'};
renderQuiz=(r=>function(){ const x=r.apply(this,arguments); try{ const q=currentQ(); if(q&&q.kom&&V.view==='quiz'&&!V.waiting){ const h=document.querySelector('main .qbody h1, main .qbody .qtitle'); if(h&&!document.querySelector('.kom37')) h.insertAdjacentHTML('beforebegin',`<span class="sh kom37" style="margin-top:0">${esc(KOM[S.lang]||KOM.tr)}</span>`); } }catch(e){} return x; })(renderQuiz);
/* ---------- quality check page: ?kontrol=k:ct-street&lv=3&p=0 plays a round by itself and lays every question out with its picture, options and answer ---------- */
async function kontrol37(){ const P=new URLSearchParams(location.search); const topic=P.get('kontrol'), n=+P.get('n')||24; const keep=localStorage.getItem(KEY+'state'), kg=localStorage.getItem(KEY+'genq'); const st=store; store=(k,v)=>{ if(k==='imgcache10') st(k,v); };
  S=Object.assign({},DEF,{lang:P.get('dil')||'tr',levelMode:+P.get('lv')||3,seen:{},wseen:{},session:null}); const L=[]; const r0=render, sc=window.scrollTo; render=()=>{}; window.scrollTo=()=>{}; const rq=renderQuiz, rs=renderSlides; 
  try{ startTopic(topic); if(S.session.flow&&!S.session.flow.stage) beginFlow(); for(let i=0;i<n*2&&L.length<n;i++){ const q=currentQ(); if(!q||V.view!=='quiz') break; if(q.type!=='card') L.push(q); S.seen[q.id]=1; S.session.ans[q.id]={v:q.answer,ok:true,card:q.type==='card'?1:undefined}; advance(); } }catch(e){ document.title='HATA '+e.message; }
  V.view='kontrol'; const one=(q,i)=>{ const d=q[S.lang]||q.tr; const ks=q.gim||[q.ik||q.id]; const opts=(d.opts||d.items||(d.left||[]).map((l,j)=>l+' ↔ '+d.right[j])).map((o,j)=>`<li${d.opts&&j===q.answer?' style="font-weight:800;color:#16a34a"':''}>${esc(o)}</li>`).join('');
    return `<div style="border:1px solid #8886;border-radius:10px;padding:6px;font:12px/1.25 sans-serif;overflow:hidden"><div style="height:150px;display:flex;gap:2px;background:#8882">${ks.map(k=>`<img data-k="${esc(k)}" alt="" style="flex:1;min-width:0;height:150px;object-fit:contain">`).join('')}</div><b>${i+1}. ${esc((q.kom?'[komşu] ':'')+(d.q||'').slice(0,150))}</b>${d.clues?`<div>${esc(d.clues.join(' · ').slice(0,170))}</div>`:''}<ol style="margin:3px 0 0 18px;padding:0">${opts||(q.type==='tf'?(q.answer?'Doğru':'Yanlış'):'')}</ol></div>`; };
  document.body.innerHTML=`<div aria-hidden="true" style="display:grid;grid-template-columns:repeat(8,1fr);gap:6px;padding:4px;background:#fff;color:#111">${L.map(one).join('')}</div>`;
  for(const im of document.querySelectorAll('img[data-k]')){ const k=im.dataset.k; if(!AUTO[k]){ const q=BANK.get(k)||L.find(x=>x.ik===k); if(q) try{ await loadAuto(q); }catch(e){} } const a=AUTO[k]; if(!a||!a.src) continue; const u=a.src.replace(/width=1200/,'width=330').replace('!1200,1200','!400,400'); for(let t=0;t<6;t++){ const ok=await new Promise(r=>{ im.onload=()=>r(1); im.onerror=()=>r(0); im.referrerPolicy='no-referrer'; im.src=u+(t?'#'+t:''); }); if(ok) break; await new Promise(r=>setTimeout(r,2500)); } }
  document.title='TAMAM '+L.length+' '+APP_VER; }
if(/[?&]kontrol=/.test(location.search)) setTimeout(kontrol37,900);
