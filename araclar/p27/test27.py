"""python3 test27.py  -> uc dil x uc yon, butun turler otomatik oynanir; hata ve sizinti arar."""
import asyncio,json,sys,os,glob
from playwright.async_api import async_playwright
R=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../..'); OUT=sys.argv[1] if len(sys.argv)>1 else '/tmp'
MOCK="""class U{constructor(t){this.text=t}};window.SpeechSynthesisUtterance=U;Object.defineProperty(window,'speechSynthesis',{value:{getVoices:()=>[{lang:'fr-FR'},{lang:'en-GB'},{lang:'tr-TR'}],speak(u){window.SAID=u.text;setTimeout(()=>u.onend&&u.onend(),5)},cancel(){},addEventListener(){}},configurable:true});"""
JS=r"""async()=>{const errs=[],cnt={},miss=[];const wait=ms=>new Promise(r=>setTimeout(r,ms));await wait(1400);const txt=()=>document.querySelector('main').innerText;
const click=s=>{const b=document.querySelector(s);if(!b){errs.push('dugme yok '+s+' '+JSON.stringify([V.dl.p,V.dl.kind,S.lang,S.dil.p]));return 0}b.click();return 1};
const play=(ok)=>{let g=0;while(V.view==='dil'&&V.dl.p==='play'&&g++<120){const z=V.dl,q=z.q[z.i];if(/undefined|NaN|\[object/.test(txt()))errs.push('metin '+q.t+' '+q.w.f+' '+txt().slice(0,200));
 cnt[S.dil.p+':'+q.t]=(cnt[S.dil.p+':'+q.t]||0)+1; if(q.t!=='card'){ if(q.o){ if(q.a<0) errs.push('cevap yok '+q.t+q.w.f); const L=[...document.querySelectorAll('.opts .opt')].map(x=>x.innerText.trim().replace(/^[A-E]\s*/,'')); if(new Set(L).size!==L.length) errs.push('ayni sik '+q.t+' '+q.w.f+' '+L); if(q.t!=='art'&&q.o.length!==4) errs.push('sik sayisi '+q.t);
  click('.opts .opt:nth-child('+((Math.random()<ok?q.a:(q.a+1)%q.o.length)+1)+')'); } else { const right=q.k.map((_,i)=>i); const ord=Math.random()<ok?right:shuffle(right); ord.forEach(i=>click('[data-dl="us:'+i+'"]')); click('[data-dl="chk"]'); }
  if(/undefined|NaN|\[object/.test(txt()))errs.push('donut '+q.t+' '+q.w.f); if(!document.querySelector('.mzfb'))errs.push('donut yok '+q.t); }
 click('.startrow [data-dl="nq"]'); } if(g>=120)errs.push('sonsuz'); if(V.dl.p!=='end')errs.push('son yok '+V.dl.p); return V.dl.q&&V.dl.q.length};
const lens={};
for(const lg of ['tr','fr','en'])for(const p of ['tf','ef','fe']){S.lang=lg;S.dil={p};dlClick('open');
 if(/undefined|NaN/.test(txt()))errs.push('ana '+lg+p);
 for(const k of ['day','day','lis','img','clz','bld',...(p!=='fe'?['vrb']:[]),'zor','day']){V.dl={p:'home'};render();if(!DLW.some(w=>dlSt(w)&&dlSt(w)[2]>0)&&k==='zor')continue;dlGo(k);if(V.dl.p!=='play'){errs.push('acilmadi '+k+p);continue}const n=play(.7);(lens[k]=lens[k]||[]).push(n)}
 for(const t of DLTH){dlClick('th:'+t.id);if(/undefined|NaN/.test(txt()))errs.push('tema '+t.id);if(lg==='tr'){dlGo('th',t.id);play(.8);dlGo('tst',t.id);play(.9)}}
 if(lg==='tr')for(const w of DLW){V.dl={p:'card',n:DLW.indexOf(w)};render();if(/undefined|NaN/.test(txt()))errs.push('kart '+w.f);}
 if(p!=='fe'){for(let i=0;i<DZ.r.length;i++){dlClick('rd:'+i);dlClick('rtr');for(let j=0;j<4;j++){click('.dl .opts .opt:nth-child(2)');if(!document.querySelector('mark'))errs.push('isaret yok '+DZ.r[i].k);if(/undefined|NaN/.test(txt()))errs.push('okuma '+DZ.r[i].k);click('[data-dl="rn"]')}if(!document.querySelector('.dl .score'))errs.push('okuma sonu '+i)}
  dlClick('art');dlClick('artgo');for(let i=0;i<60;i++)dlClick('a:'+(i%3?'m':'f'));dlArtDone(V.dl);if(/undefined|NaN/.test(txt()))errs.push('art');}}
// ileri kutular: 40 gun oynat
S.lang='tr';S.dil={p:'tf'};S.levelMode='auto';const D0=dlDay;const real=Date.now;const RD=Date;let off=0;window.Date=class extends RD{constructor(...a){a.length?super(...a):super(RD.now()+off)}static now(){return RD.now()+off}};const prog=[];for(let d=0;d<45;d++){off=d*864e5;V.dl={p:'home'};render();dlGo('day');const n=play(.85);prog.push([d,n,DLW.filter(w=>dlSt(w)).length,DLW.filter(w=>(dlSt(w)||[0])[0]>1).length,DLW.filter(dlDue).length])}window.Date=RD;
// her terim icin her tur uretilebiliyor mu
const un={};for(const p of ['tf','fe']){S.dil={p};for(const t of ['clz','bld','art','img','def','lsx'])un[p+t]=DLW.filter(w=>{for(let i=0;i<6;i++)if(dlMk(t,w))return 0;return 1}).map(w=>w.f)}
S.dil={p:'tf'};const why=DZ.w.filter(w=>dlCan('art',w)).map(w=>dlWhy(w).replace(/<[^>]+>/g,''));
const clz=DZ.w.map(w=>{const q=dlMk('clz',w);return q&&w.x[1].replace(w.f,'___')+' → '+w.f+' | '+q.o.filter(x=>x!==w).map(x=>x.f).join(', ')}).filter(Boolean);
return JSON.stringify({errs:[...new Set(errs)].slice(0,40),n:errs.length,cnt,lens,prog:prog.filter((_,i)=>i%6===0||i===44),un,why,clz})}"""
async def main():
    async with async_playwright() as p:
        ex=next(x for x in glob.glob('/opt/pw-browsers/**/chrome',recursive=True)+['/opt/pw-browsers/chromium','/usr/bin/google-chrome'] if os.path.isfile(x))
        b=await p.chromium.launch(executable_path=ex,args=['--no-sandbox']); pg=await b.new_page(viewport={'width':390,'height':844}); pe=[]
        pg.on('pageerror',lambda e:pe.append(str(e)[:300])); await pg.add_init_script(MOCK)
        await pg.route('**/*',lambda r:r.continue_() if r.request.url.startswith('file:') else r.abort())
        await pg.goto('file://'+R+'/index.html'); o=json.loads(await pg.evaluate(JS)); json.dump(o,open(OUT+'/t27.json','w'),ensure_ascii=False,indent=0)
        print('sayfa hatasi',pe[:5]); print('hata',o['n'],o['errs']); print(o['cnt']); print(o['lens']); print(o['prog']); print({k:(len(v),v[:12]) for k,v in o['un'].items()}); await b.close()
asyncio.run(main())
