(async()=>{ const out=[]; const err=[];
 for(const c of LEARN.clusters){ const R=buildRings(c); out.push(`${c.id} [${R.kind}] ${R.core.length}/${R.r2.length}/${R.r3.length} :: ${L(c.n)}`); }
 const lv=[1,3,4,6];
 for(const id of ['rom-all','it-ren','bar','imp','north','a-cgi','ph-press','ren','romdrama']){ const c=CL[id]; if(!c){ out.push('MISSING '+id); continue; }
   for(const l of lv){ out.push(`  ${id} L${l}: `+rosterFor(c,l).map(p=>pName(p,'tr')+'('+ringOf(c,p)+')').join(', ')); } }
 /* full flow on every cluster at levels 1 and 6 */
 for(const l of [1,6]){ S.levelMode=l;
  for(const c of LEARN.clusters){ try{ S.session=null; startTopic('k:'+c.id); const s=S.session; if(!s||!s.flow){ err.push('noflow '+c.id); continue; }
     const n=slideList(c).length; for(let i=0;i<n;i++){ s.flow.i=i; renderSlides(); if(!document.querySelector('main.slides')) err.push('noslide '+c.id+' '+i); }
     beginFlow(); const w=s.flow.warm.length, k=s.flow.check.length; if(w<2) err.push(`warm ${c.id} L${l} ${w}`);
     for(const id of s.flow.warm.concat(s.flow.check)){ const q=BANK.get(id); if(!q) err.push('noq '+id); }
     renderQuiz(); if(l===6&&['rom-all','it-ren','north'].includes(c.id)) out.push(`  flow ${c.id} L6 ros=${s.flow.ros.map(p=>pName(p,'en')).join(',')} warm=${w} check=${k}`);
   }catch(e){ err.push(c.id+' '+e.message+' '+(e.stack||'').split('\n')[1]); } } }
 S.session=null; V.view='cllist'; render(); out.push('cards '+document.querySelectorAll('.clcard').length+' kinds '+document.querySelectorAll('.clkind').length);
 out.push('ERR '+JSON.stringify(err.slice(0,20))+' n='+err.length);
 return out.join('\n'); })()
