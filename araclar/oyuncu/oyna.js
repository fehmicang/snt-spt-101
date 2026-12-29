(async()=>{const T0=performance.now();const F0={src:'https://img.test/a.jpg',r:1.33,w:1200,h:900};CAT.works.forEach(w=>{if(w.src)AUTO[w.src]=F0});BANK.forEach(q=>{AUTO[q.ik||q.id]=F0});
const fn=s=>{try{s=decodeURIComponent(s)}catch(e){} return s.split('/').pop().split('?')[0].replace(/_/g,' ')};

const keys=q=>{ if(typeof subj37==='function'&&typeof subj37(q)!=='undefined') return subj37(q);const r=(q.refs||[]).filter(id=>EW[id]); if(r.length) return r; if(q.img&&q.img.src) return ['f:'+fn(q.img.src)]; const wk=q.search&&q.search.wiki&&q.search.wiki.en; if(wk&&!q.noimg) return ['k:'+wk]; return []};
const res=[];let k=0;const errs=[];
for(const lv of (window.LVS||[1,3,5])) for(const c of LEARN.clusters.filter(c=>!window.ONLY||ONLY.includes(c.id))){ if(++k%4===0) await new Promise(r=>setTimeout(r,5));
 try{ S.lang='tr';S.levelMode=lv;S.seen={};S.wrongQ=[];S.fam={};S.session=null;S.clDone={}; startTopic('k:'+c.id); const s=S.session; if(!s||!s.flow){errs.push('noflow '+c.id);continue}
 const sl=slideList(c); const sw=[...new Set(sl.map(x=>x.w&&(x.w.id||x.w)).filter(Boolean))]; 
 beginFlow(); const log=[]; let end='';
 for(let i=0;i<34;i++){ const q=currentQ(); if(!q||S.session!==s||V.view!=='quiz'){end='stop'+i;break} const w=EW[(q.refs||[])[0]];
  log.push({id:q.id,t:q.flow||q.type,gk:q.gk||q.dk||q.zk||'',s:(q.tr&&q.tr.q||'').slice(0,70),k:keys(q),v:(typeof q.ik==='string'&&q.ik.startsWith('V:'))?q.ik:'',cat:typeof isCat==='function'&&isCat(q)?1:0,kom:q.kom||0,a:q.tr&&q.tr.opts&&q.answer!=null?String(q.tr.opts[q.answer]):'',o:q.tr&&q.tr.opts||[],p:w&&w.c&&w.c[0]||''});
  S.seen[q.id]=1; s.ans[q.id]={v:q.type==='order'||q.type==='match'?[0,1,2,3]:q.answer,ok:true}; if(q.type==='card') s.ans[q.id].card=1; advance(); }
 res.push({c:c.id,n:c.n.tr,br:clBranch(c),lv,sw,log,end,pool:CAT.works.filter(w=>wFits(w,'k:'+c.id)).length,cand:candidates('k:'+c.id,false).length}); }catch(e){errs.push(c.id+' '+(e.stack||e).toString().slice(0,300))} }
return JSON.stringify({res,errs,ms:performance.now()-T0}); })()
