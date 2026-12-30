/* ================= v39 (Parti 26): stronger picture pool — new works for thin clusters, several stills per film, more angles ================= */
const WHY39={};
{ const G=window.GUCLU||{works:[],people:[],views:{},tag:{}}, touched=new Set(); const gOf=w=>w.g.concat(w.ce?[w.ce]:[]);
  G.people.forEach(p=>{ if(EP[p.id]) return; const y=p.why; delete p.why; CAT.people.push(p); EP[p.id]=p; if(y){ WHY39[p.id]=1; ['tr','fr','en'].forEach(l=>{ BIO[p.id+'|'+l]=y[l]; }); } });
  G.works.forEach(w=>{ if(EW[w.id]||(w.c&&!EP[w.c[0]])) return; const wh=w.wh; delete w.wh; w.q=[]; w.src='H:'+w.id.slice(2); if(w.c&&EP[w.c[0]].f) w.women=1; if(w.women&&!w.tp.includes('women')) w.tp.push('women');
    CAT.works.push(w); BASEW.push(w); EW[w.id]=w; if(w.c){ const p=EP[w.c[0]]; p.w.push(w.id); if(!p.m.includes(w.m)) p.m.push(w.m); gOf(w).forEach(g=>{ if(!p.g.includes(g)) p.g.push(g); }); }
    if(w.img) AUTO[w.src]={src:w.img.src,artist:w.img.credit||'',lic:[w.img.lic,'Wikimedia Commons'].filter(Boolean).join(' · '),link:w.img.link}; 
    if(wh&&WH.cities[wh]) WH.works[w.id]={ci:wh,k:'arch'}; gOf(w).forEach(g=>touched.add(g)); });
  Object.entries(G.tag).forEach(([k,g])=>{ const w=EW['w:'+k]; if(!w) return; if(!w.g.includes(g)&&!/^ce-/.test(g)) w.g=w.g.concat([g]); if(/^ce-/.test(g)&&!w.ce) w.ce=g; w.tp=[...new Set((w.tp||wTopics(w)).concat([g]))]; touched.add(g); });
  Object.entries(G.views).forEach(([k,v])=>{ const id='w:'+k; if(EW[id]) VIEWS[id]=[...new Set((VIEWS[id]||[]).concat(v))]; });
  /* stills: TMDB paths live next to Commons numbers in VIEWS */
  Object.entries(window.KARELER||{}).forEach(([k,v])=>{ const id='w:'+k; if(EW[id]&&!VIEWS[id]) VIEWS[id]=v; });
  LEARN.clusters.forEach(c=>{ if(touched.has(c.g)){ c._r25=null; delete WSET[c.id]; buildRings(c); } }); }
loadView=(lv=>async function(q){ const ref=q.ik.slice(2,q.ik.lastIndexOf(':')), v=VIEWS[ref]||[]; if(typeof v[0]!=='string') return lv(q);
  const w=EW[ref], link=(w&&w.img&&/themoviedb/.test(w.img.link)&&w.img.link)||'https://www.themoviedb.org/'; v.forEach((p,i)=>{ AUTO['V:'+ref+':'+(i+1)]={src:'https://image.tmdb.org/t/p/w1280/'+p+'.jpg',artist:'',lic:'© rights holders · TMDB',link}; }); if(V.view==='quiz'&&currentQ()===q) renderQuiz(); })(loadView);
/* stills and Commons numbers never go into the saved image cache under the same key as an older list */
store=(st=>function(k,v){ if(k==='imgcache10'&&v){ const o={}; for(const x in v) if(!x.startsWith('V:')) o[x]=v[x]; v=o; } return st(k,v); })(store);
Object.keys(AUTO).forEach(k=>{ if(k.startsWith('V:')) delete AUTO[k]; });
/* one artist fills the cluster (Posada): the artist behind a "which / when" question no longer counts as a repeated answer */
const MONO39={}; const mono39=c=>{ if(MONO39[c.id]===undefined){ const n={}; let t=0; CAT.works.forEach(w=>{ if(wFits(w,'k:'+c.id)){ t++; const k=(w.c||[])[0]; if(k) n[k]=(n[k]||0)+1; } }); MONO39[c.id]=t>=8&&Math.max(0,...Object.values(n))>t*.55; } return MONO39[c.id]; };
ans37=(f=>function(q){ const c=!WIDE&&clOf(S.session&&S.session.topic); if(!c||!mono39(c)) return f(q); const e=q.en||q.tr||{}; return e.opts&&q.answer!=null?[n37(e.opts[q.answer])].filter(Boolean):[]; })(ans37);
/* a round only ends early when every work of the cluster has been shown and at least 16 different works were on screen;
   until then an unseen work is asked directly, first from the cluster, then a neighbour with the comparison label */
organize=(f=>function(t){ const id=f(t); if(id||!END37||PROBE) return id; const c=clOf(t), s=S.session; if(!c||!s) return id; const h=hist37(); let kom=0, L=shuffle(CAT.works.filter(w=>!h.sub[w.id]&&wFits(w,t)&&wImgOK(w))); if(!L.length&&Object.keys(h.sub).length<17){ kom=1; L=shuffle([...wide37(c)].map(x=>EW[x]).filter(w=>w&&!h.sub[w.id]&&wImgOK(w))); } let b=null, bc=1e9; const tried=[];
  for(const w of L.slice(0,8)){ const i=on37(c,w,shuffle(['which','who','when','where'])); const q=i&&BANK.get(i); if(!q||s.list.includes(i)) continue; delete q.flow; const k=cost37(q,h,t); tried.push(i); if(k<bc){ bc=k; b=i; } }
  tried.forEach(i=>{ if(i!==b){ delete GENQ[i]; BANK_GC(i); } }); if(!b||bc>90) return id; END37=0; const q=BANK.get(b); if(kom) q.kom=1; view37(q); return b; })(organize);
/* films now appear with stills too: "the film on this poster" -> "this film" */
{ const R={tr:[[/Bu afişteki (film|animasyon)/g,'Bu $1'],[/^Bu afiş, (.+) akımından bir filme ait\./,'Bu film $1 akımından.'],[/^((?:Doğru|Yanlış)\. )Afiş: /,'$1Film: ']],
  fr:[[/^Le film( d'animation)? de cette affiche /,'Ce film$1 '],[/^Cette affiche est celle d'un film du courant : /,'Ce film appartient au courant : '],[/^((?:Vrai|Faux)\. )Affiche (?:de |: )/,'$1Film : ']],
  en:[[/^The (animated )?film on this poster /,'This $1film '],[/^This poster is for a film of the /,'This film belongs to the '],[/^((?:True|False)\. )Poster: /,'$1Film: '],[/^((?:True|False)\. )Poster (?:for|of) /,'$1Film: ']]};
  BANK.forEach(q=>{ if(q.type!=='tf'||!q.tr||!/^Bu afiş/.test(q.tr.q||'')) return; ['tr','fr','en'].forEach(l=>{ const t=q[l]; if(!t) return; ['q','exp'].forEach(k=>{ if(t[k]) R[l].forEach(([a,b])=>{ t[k]=t[k].replace(a,(m,...g)=>b.replace('$1',g[0]||'')); }); }); }); }); }
