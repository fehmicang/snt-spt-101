(async()=>{ const out=[]; const err=[];
 const ids=[]; BANK.forEach((q,id)=>{ if(id.startsWith('c-0')) ids.push(id); });
 out.push('bank '+BANK.size+' new '+ids.length+' APP '+APP_VER);
 V.view='quiz';
 for(const lg of ['tr','fr','en']){ S.lang=lg;
   for(const id of ids){ try{ const q=BANK.get(id); S.session={topic:'mix',list:[id],pos:0,ans:{},clues:{}};
       render(); if(!document.querySelector('main')) err.push('nomain '+id);
       S.session.ans[id]=q.answer; if(q.type==='clues') S.session.clues[id]=5; render();
       const txt=document.body.innerText; if(lg==='tr'&&!(q.tr.exp&&txt.includes(q.tr.exp.slice(0,25)))) err.push('noexp '+id);
     }catch(e){ err.push(lg+' '+id+' '+e.message); } } }
 S.lang='tr';
 /* youtube block */
 { const q=BANK.get(ids.find(i=>{ const x=BANK.get(i); return x.refs&&x.refs[0]==='w:tv-buddha'&&x.type==='identify'; }));
   S.session={topic:'mix',list:[q.id],pos:0,ans:{[q.id]:q.answer},clues:{}}; render(); out.push('ytbox '+document.querySelectorAll('.ytbox').length+' play '+document.querySelectorAll('.ytplay').length+' search '+document.querySelectorAll('.ytsearch').length); }
 /* clusters */
 const NEW=LEARN.clusters.filter(c=>c.id.startsWith('ct-'));
 out.push('clusters total '+LEARN.clusters.length+' new '+NEW.length);
 for(const c of NEW){ const R=buildRings(c); out.push(`${c.id} [${R.kind}] ${R.core.length}/${R.r2.length}/${R.r3.length} br=${clBranch(c)} thumb=${!!CL_THUMB[c.id]} :: ${L(c.n)}`); }
 for(const l of [1,3,6]){ S.levelMode=l;
  for(const c of NEW){ try{ S.session=null; startTopic('k:'+c.id); const s=S.session; if(!s||!s.flow){ err.push('noflow '+c.id); continue; }
     const n=slideList(c).length; for(let i=0;i<n;i++){ s.flow.i=i; renderSlides(); if(!document.querySelector('main.slides')) err.push('noslide '+c.id+' '+i); }
     beginFlow(); const w=s.flow.warm.length, k=s.flow.check.length; if(w<2) err.push(`warm ${c.id} L${l} ${w}`); if(k<1) err.push(`check ${c.id} L${l} ${k}`);
     for(const id of s.flow.warm.concat(s.flow.check)){ const q=BANK.get(id); if(!q) err.push('noq '+id); }
     renderQuiz(); if(l===6) out.push(`  ${c.id} L6 ros=${s.flow.ros.map(p=>pName(p,'en')).join(', ')}`);
   }catch(e){ err.push(c.id+' L'+l+' '+e.message+' '+(e.stack||'').split('\n')[1]); } } }
 S.levelMode='auto';
 /* slides youtube on a cluster */
 { S.session=null; startTopic('k:ct-flux'); const s=S.session; let yt=0; const n=slideList(CL['ct-flux']).length; for(let i=0;i<n;i++){ s.flow.i=i; renderSlides(); yt+=document.querySelectorAll('main.slides .ytbox').length; } out.push('flux slide ytboxes '+yt); }
 /* topics */
 for(const t of ['perfart','videoart','installation','chinacont','afrcont','trcont','conceptual','minimalism','performance','newmedia','women']) out.push(t+' '+(TOPIC_BY_KEY[t]?L(TOPIC_BY_KEY[t]):'??')+' n='+topicCount(t));
 /* generators on new topics */
 for(const t of ['perfart','landart','artepovera','installation']){ for(const g of ['who','mov','when']){ try{ const q=GEN[g]&&GEN[g](t,3); out.push(`gen ${g}@${t}: ${q?q.tr.q+' → '+(q.tr.opts||[]).join(' / '):'-'}`); }catch(e){ err.push('gen '+g+' '+t+' '+e.message); } } }
 V.view='home'; V.tab='movement'; S.session=null; render(); out.push('home movement chips '+document.querySelectorAll('main.home .chip').length);
 V.view='cllist'; render(); out.push('cards '+document.querySelectorAll('.clcard').length);
 out.push('ERR '+JSON.stringify(err.slice(0,25))+' n='+err.length);
 return out.join('\n'); })()
