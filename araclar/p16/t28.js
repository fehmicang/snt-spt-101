(async()=>{ const out=[]; const err=[];
 const ids=[]; BANK.forEach((q,id)=>{ if(id.startsWith('q-0')) ids.push(id); });
 out.push('bank '+BANK.size+' new '+ids.length+' APP '+APP_VER);
 V.view='quiz';
 for(const lg of ['tr','fr','en']){ S.lang=lg;
   for(const id of ids){ try{ const q=BANK.get(id); S.session={topic:'mix',list:[id],pos:0,ans:{},clues:{}};
       render(); if(!document.querySelector('main')) err.push('nomain '+id);
       S.session.ans[id]=q.answer; if(q.type==='clues') S.session.clues[id]=5; render();
       const txt=document.body.innerText; if(lg==='tr'&&!(q.tr.exp&&txt.includes(q.tr.exp.slice(0,25)))) err.push('noexp '+id);
     }catch(e){ err.push(lg+' '+id+' '+e.message); } } }
 S.lang='tr';
 let usableN=0; ids.forEach(id=>{ if(usable(BANK.get(id))) usableN++; }); out.push('usable '+usableN+'/'+ids.length);
 const NEW=LEARN.clusters.filter(c=>c.id.startsWith('dk-'));
 out.push('clusters total '+LEARN.clusters.length+' new '+NEW.length);
 for(const l of [1,3,6]){ S.levelMode=l;
  for(const c of NEW){ try{ S.session=null; startTopic('k:'+c.id); const s=S.session; if(!s||!s.flow){ err.push('noflow '+c.id); continue; }
     const n=slideList(c).length; if(n<6) err.push('fewslides '+c.id+' '+n);
     for(let i=0;i<n;i++){ s.flow.i=i; renderSlides(); if(!document.querySelector('main.slides')) err.push('noslide '+c.id+' '+i); }
     if(l===1&&c.id==='dk-belle'){ s.flow.i=2; renderSlides(); out.push('slide2: '+document.querySelector('main.slides .qbody').innerText.slice(0,320).replace(/\n/g,' | ')); s.flow.i=0; renderSlides(); out.push('slide0: '+document.querySelector('main.slides .qbody').innerText.slice(0,120).replace(/\n/g,' | ')); }
     beginFlow(); const w=s.flow.warm.length, k=s.flow.check.length; if(w<2) err.push(`warm ${c.id} L${l} ${w}`); if(k<2) err.push(`check ${c.id} L${l} ${k}`);
     for(const id of s.flow.warm.concat(s.flow.check)){ const q=BANK.get(id); if(!q) err.push('noq '+id); }
     renderQuiz(); const cand=candidates('k:'+c.id,false).length; if(cand<10) err.push('fewq '+c.id+' '+cand);
     if(l===6) out.push(`  ${c.id} L6 tw=${s.flow.tw.length} q=${cand}`);
     V.view='deep'; renderDeep(); if(!document.querySelector('main')) err.push('nodeep '+c.id);
   }catch(e){ err.push(c.id+' L'+l+' '+e.message+' '+(e.stack||'').split('\n')[1]); } } }
 S.levelMode='auto';
 { S.session=null; startTopic('k:dk-logo'); beginFlow(); const s=S.session; const q=BANK.get(s.flow.warm[0]); out.push('warm: '+q.tr.q+' → '+q.tr.opts.join(' / ')+' topics '+q.topics);
   s.flow.check.forEach(id=>{ const c=BANK.get(id); out.push('check: '+c.tr.q+' → '+c.tr.opts.join(' / ')); }); }
 for(const t of ['d-isl','d-belle','d-couture','d-info','design']) out.push(t+' '+(TOPIC_BY_KEY[t]?L(TOPIC_BY_KEY[t]):'??')+' n='+topicCount(t));
 for(const t of ['d-belle','d-radical','d-info']){ for(const g of ['who','which','when']){ try{ const q=GEN[g]&&GEN[g](t,3); out.push(`gen ${g}@${t}: ${q?q.tr.q+' → '+(q.tr.opts||[]).join(' / '):'-'}`); }catch(e){ err.push('gen '+g+' '+t+' '+e.message); } } }
 V.view='home'; S.session=null; render(); out.push('home ok '+!!document.querySelector('main.home'));
 V.view='cllist'; render(); out.push('cards '+document.querySelectorAll('.clcard').length+' design-label '+[...document.querySelectorAll('.clkind')].filter(e=>e.textContent.includes('Tasarım kümesi')).length);
 const o={}; LEARN.clusters.forEach(c=>{const b=clBranch(c);o[b]=(o[b]||0)+1}); out.push(JSON.stringify(o));
 out.push('ERR '+JSON.stringify(err.slice(0,25))+' n='+err.length);
 return out.join('\n'); })()
