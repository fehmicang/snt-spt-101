/* ================= v26 (Parti 14): contemporary art — new movements, 14 clusters, hints, YouTube ================= */
const DATA14=/*__DATA14__*/null;
/* new movement topics on the Movement tab */
{ const add=(sec,key,after)=>{ const g=EG[key]; if(!g||TOPIC_BY_KEY[key]) return; const t=[key,g.n.tr,g.n.fr,g.n.en,g.n.en];
    const s=MOV_SECTIONS.find(x=>x[0].en===sec); if(s){ const i=s[1].findIndex(y=>y[0]===after); s[1].splice(i<0?s[1].length:i+1,0,t); }
    TOPICS.movement.push(t); TOPIC_BY_KEY[key]={key,group:'movement',tr:t[1],fr:t[2],en:t[3],prompt:t[4]}; TOPIC_KEYS.push(key); [t[1],t[2],t[3]].forEach(n=>NAME2KEY[n.toLowerCase()]=key); };
  add('Postwar','perfart','fluxus'); add('Postwar','videoart','perfart');
  add('Contemporary','installation','relational'); add('Contemporary','chinacont','installation'); add('Contemporary','afrcont','chinacont'); add('Turkey','trcont','yeniler'); }
Object.assign(MEDIA,{performance:{tr:'Performans',fr:'Performance',en:'Performance'}});
MED_TAG.performance='performance';
/* new cluster branch: installation & conceptual art (plastic arts) */
{ const f=FAMS.find(x=>x.id==='plastic'); if(f&&!f.br.some(b=>b[0]==='installation')) f.br.push(['installation',0,'Enstalasyon ve kavramsal sanat','Installation et art conceptuel','Installation & conceptual art']); }
/* clusters, hints, thumbnails */
(function(){ if(!DATA14) return;
  DATA14.clusters.forEach(c=>{ if(CL[c.id]) return; c.pids=c.a.map(a=>'p:'+a).filter(p=>EP[p]); if(c.pids.length<4) return;
    if(c.kind){ K25[c.id]=c.kind; } if(c.ring){ R25[c.id]={only:c.ring}; }
    LEARN.clusters.push(c); CL[c.id]=c; if(c.sum) SUM10[c.id]=c.sum; if(c.oth) OTHX[c.id]=c.oth; buildRings(c); });
  Object.assign(HINT,DATA14.hints); Object.assign(CL_THUMB,DATA14.thumbs||{});
  const KO={mov:0,theme:1,art:2}; const idx=new Map(LEARN.clusters.map((c,i)=>[c.id,i]));
  LEARN.clusters.sort((a,b)=>(KO[buildRings(a).kind]-KO[buildRings(b).kind])||(idx.get(a.id)-idx.get(b.id)));
})();
/* check questions in contemporary clusters: the odd one out comes from another contemporary movement */
const CT14=new Set(['conceptual','minimalism','fluxus','perfart','landart','artepovera','nouveaurealisme','yba','feminist','chinacont','afrcont','installation','streetart','videoart','netart','gutai','monoha','relational','neoconcrete','trcont','popart','neoexpressionism']);
{ const mk=makeCheck; makeCheck=function(c){ const out=mk(c); if(!CT14.has(c.g)) return out;
  const keep=out.filter(id=>{ const q=BANK.get(id); return !(q&&q.gk==='chk-o'); }); const three=shuffle(c.pids.slice()).slice(0,3);
  const cand=CAT.people.filter(x=>x.w.length&&!c.pids.includes(x.id)&&!(c.allP||[]).includes(x.id)&&!(x.g||[]).includes(c.g)&&(x.g||[]).some(g=>CT14.has(g))&&imgWorks(x.id).length);
  if(three.length===3&&cand.length){ const odd=rnd(cand); const wo=imgWorks(odd.id)[0]||null;
    keep.push(mkMcq('chk-o',[c.id,odd.id,three.slice().sort().join(',')],wo,2,'check',odd.id,three,(o,lg)=>pName(o,lg),lg=>LT[lg].qOdd,lg=>`${pName(odd.id,lg)} · ${LT[lg].notIn}. ${three.map(p=>pName(p,lg)).join(', ')}: ${c.n&&c.n[lg]||gName(c.g,lg)}.`,{region:groupRegion(c),topics:[c.g]},EW[c.rep])); }
  return keep; }; }
/* medium-specific wording for generated "who" questions */
Object.assign(WHO13,{performance:{tr:'Bu performansı kim gerçekleştirdi?',fr:'Qui a réalisé cette performance ?',en:'Who made this performance?'},
  newmedia:{tr:'Bu işi kim yaptı?',fr:'Qui a réalisé cette œuvre ?',en:'Who made this work?'},concept:{tr:'Bu işi kim yaptı?',fr:'Qui a réalisé cette œuvre ?',en:'Who made this work?'}});

/* ---------- YouTube: verified videos (embed on the web version, link everywhere) + a search link for time-based works ---------- */
Object.assign(LT.tr,{ytW:'YouTube\'da izle',ytS:'YouTube\'da ara',ytP:'Videoyu burada oynat',ytL:'Video'});
Object.assign(LT.fr,{ytW:'Regarder sur YouTube',ytS:'Chercher sur YouTube',ytP:'Lire la vidéo ici',ytL:'Vidéo'});
Object.assign(LT.en,{ytW:'Watch on YouTube',ytS:'Search YouTube',ytP:'Play the video here',ytL:'Video'});
const YT14=Object.assign({},(DATA14&&DATA14.yt)||{}), YTP14=(DATA14&&DATA14.ytp)||{}, YS14=(DATA14&&DATA14.ys)||{};
const YTBAD=recall('ytbad',{});
function ytSearch(t){ return 'https://www.youtube.com/results?search_query='+encodeURIComponent(t); }
function ytHTML(id,term){ if(!id&&!term) return ''; const rows=[];
  if(id&&!YTBAD[id]){ const th=`https://i.ytimg.com/vi/${id}/mqdefault.jpg`;
    rows.push(`<div class="yt14" data-yt="${esc(id)}">${WEB?`<button class="ytplay" type="button" data-yt="${esc(id)}" aria-label="${esc(LX('ytP'))}"><img src="${th}" alt="" loading="lazy" onload="ytChk(this)"><span class="ytbtn">▶</span></button>`:''}<a class="btn" href="https://www.youtube.com/watch?v=${esc(id)}" target="_blank" rel="noopener">▶ ${esc(LX('ytW'))}</a></div>`); }
  if(term) rows.push(`<a class="btn ghost ytsearch" href="${ytSearch(term)}" target="_blank" rel="noopener">🔎 ${esc(LX('ytS'))}</a>`);
  return `<div class="ytbox"><span class="sh">${esc(LX('ytL'))}</span>${rows.join(' ')}</div>`; }
/* a deleted video's thumbnail is a 120×90 grey placeholder: remember it and fall back to the search link */
function ytChk(img){ try{ if(img.naturalWidth&&img.naturalWidth<=120){ const box=img.closest('.yt14'); const id=box&&box.dataset.yt; if(id){ YTBAD[id]=1; store('ytbad',YTBAD); box.remove(); } } }catch(e){} }
window.ytChk=ytChk;
document.addEventListener('click',e=>{ const b=e.target.closest&&e.target.closest('.ytplay'); if(!b) return; e.preventDefault(); e.stopPropagation(); const id=b.dataset.yt;
  b.outerHTML=`<iframe class="ytframe" src="https://www.youtube-nocookie.com/embed/${encodeURIComponent(id)}?autoplay=1&rel=0" title="YouTube" allow="autoplay; encrypted-media; picture-in-picture" allowfullscreen referrerpolicy="strict-origin-when-cross-origin"></iframe>`; },true);
function ytForWork(w){ if(!w) return ''; const id=YT14[w.id]; const term=YS14[w.id]; return (id||term)?ytHTML(id,term):''; }
/* after answering: video for the work in the question */
{ const lb=linksBlock; linksBlock=function(q,d){ let h=lb(q,d); try{ const refs=q.refs||[]; const w=refs.length===1?EW[refs[0]]:null; if(w) h+=ytForWork(w); else if(q.yt) h+=ytHTML(q.yt,null); }catch(e){} return h; }; }
/* cluster slides: artist video (verified) or the signature work's video */
{ const rs=renderSlides; renderSlides=function(){ rs(); try{ const s=S.session; const c=s&&s.flow&&CL[s.flow.cl]; if(!c||V.view!=='slides') return;
    const sl=slideList(c); const x=sl[Math.max(0,Math.min(sl.length-1,s.flow.i||0))]; if(!x||x.k!=='art') return; const qb=document.querySelector('main.slides .qbody'); if(!qb||qb.querySelector('.ytbox')) return;
    const w=sigWork(c,x.p); const id=YTP14[x.p]||(w&&YT14[w.id]); const term=(!id&&w&&YS14[w.id])||null; if(!id&&!term) return;
    const anc=qb.querySelector('.slinks')||qb.querySelector('.sldots'); if(anc) anc.insertAdjacentHTML(anc.classList.contains('slinks')?'afterend':'beforebegin',ytHTML(id,term)); else qb.insertAdjacentHTML('beforeend',ytHTML(id,term)); }catch(e){ if(window.console) console.warn('yt14',e); } }; }
{ const st=document.createElement('style'); st.textContent=`.ytbox{margin:12px 0;display:flex;flex-wrap:wrap;gap:8px;align-items:center}.ytbox .sh{width:100%}.yt14{display:flex;flex-direction:column;gap:6px;max-width:420px;width:100%}
.ytplay{position:relative;padding:0;border:0;background:#000;border-radius:10px;overflow:hidden;cursor:pointer;aspect-ratio:16/9;width:100%}.ytplay img{width:100%;height:100%;object-fit:cover;display:block;opacity:.85}
.ytbtn{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-size:38px;color:#fff;text-shadow:0 2px 8px rgba(0,0,0,.6)}.ytframe{width:100%;max-width:420px;aspect-ratio:16/9;border:0;border-radius:10px}`; document.head.appendChild(st); }
