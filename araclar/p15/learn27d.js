/* ================= v27.2: balance — no movement or period may dominate a broad topic (e.g. Romanticism in painting) ================= */
const BKIND=new Set(['movement','cmov','amov','smov','cper','rper','ce']);
function bucketOfTags(tags,m){ for(const t of tags||[]){ const g=EG[t]; if(g&&BKIND.has(g.k)) return t; } for(const t of tags||[]){ if(PERIOD_IDS.includes(t)) return 'per:'+t; } return 'm:'+(m||'?'); }
const qBucket=q=>{ const w=q.refs&&q.refs.length===1?EW[q.refs[0]]:null; return bucketOfTags((w&&w.g)||q.topics||q.tags,(w&&w.m)||q.medium); };
const wBucket=w=>bucketOfTags(w.g,w.m);
/* a topic is "narrow" when it is itself a movement/period/school or a learning cluster: then no balancing */
const narrowT=t=>!t||t.startsWith('k:')||!!EG[t]||PERIOD_IDS.includes(t);
const BAL_SHARE=0.05, BAL_MIN=10;
candidates=(cf=>function(topic,unseenOnly){ const c=cf(topic,unseenOnly); if(narrowT(topic)||c.length<60) return c;
  const n={}; c.forEach(q=>{ const b=qBucket(q); n[b]=(n[b]||0)+1; }); const cap=Math.max(BAL_MIN,Math.ceil(c.length*BAL_SHARE));
  return c.filter(q=>{ const k=n[qBucket(q)]; return k<=cap||Math.random()<cap/k; }); })(candidates);
/* generated questions: a work from an over-represented movement is redrawn (up to 3 times) */
let WBAL=null; function wShare(){ if(WBAL) return WBAL; const n={}; CAT.works.forEach(w=>{ const b=wBucket(w); n[b]=(n[b]||0)+1; }); return (WBAL={n,tot:CAT.works.length}); }
pickWork=(pw=>function(t,l,need){ let w=pw(t,l,need); if(narrowT(t)) return w; const S0=wShare();
  for(let i=0;i<3&&w;i++){ const b=wBucket(w); const pool=CAT.works.filter(x=>x.m===w.m).length||1; const same=CAT.works.filter(x=>x.m===w.m&&wBucket(x)===b).length; const cap=Math.max(BAL_MIN,pool*BAL_SHARE);
    if(same<=cap||Math.random()<cap/same) break; const w2=pw(t,l,need); if(!w2) break; w=w2; } return w; })(pickWork);
/* image fix (reports 2026-12): check questions about a work seen on the slides (decade, century, material, tradition) must show the work before answering; their image never gives the answer away */
const PRE27=new Set(['chk-y','chk-c15','chk-m15','trad15','warm15','cent15','mat15']);
{ const rq=renderQuiz; renderQuiz=function(){ try{ const q=currentQ(); if(q&&q.type!=='identify'&&!q.noimg&&(PRE27.has(q.gk)||/^g-chk-y|^k-07/.test(q.id))&&(q.ik||q.img)){ q.pre=1;
      const k=q.ik||q.id; if(AUTO[k]===undefined&&WEB){ const sq=q.ik?BANK.get(q.ik):q; if(sq) loadAuto(sq).then(()=>{ if(currentQ()===q&&V.view==='quiz') render(); }).catch(()=>{}); } } }catch(e){}
  return rq.apply(this,arguments); }; }
