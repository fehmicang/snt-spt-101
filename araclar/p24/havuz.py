"""Muze acik kataloglari -> data/havuz.js. python3 havuz.py m.json [met.json] [commons.json]
Kural: sanatci basina sinir, baslik tekrari yok, tarih sanatcinin bilinen yillarina uyar, akim etiketi yalnizca en yakin tarihli eserden."""
import json,re,collections,sys,os
D=os.path.dirname(os.path.abspath(__file__)); R=os.path.abspath(D+'/../..')
C=json.JSONDecoder().raw_decode(open(R+'/data/katalog.js',encoding='utf8').read().split('=',1)[1])[0]
EP={p['id']:p for p in C['people']}; EW={w['id']:w for w in C['works']}; EG=C['groups']
rows=json.load(open(sys.argv[1])); met=json.load(open(sys.argv[2])) if len(sys.argv)>2 else {}
TY={'Painting':'painting','Paintings':'painting','Print':'print','Sculpture':'sculpture','Photograph':'photo'}
CAP={'painting':18,'sculpture':12,'print':12,'photo':16}
BADT=re.compile(r"^untitled|^study\b|studies|title ?page|frontispiece|verso|reverse|obverse|recto|^unknown|\[plate|plate \d+ of|unidentified|copy after|attributed|fragment|colophon|text page|cover|wrapper|sheet of|sketchbook|album|page from|reproductive|signature|bookplate|ex libris|table of contents|advert|proof|preface|poem|letter|\bmap\b|coat of arms|ornament|alphabet|initial",re.I)
SAFE={'movement','rper'}
nt=lambda s:re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)|\[.*?\]','',s.lower()))
have=collections.defaultdict(set)
for w in C['works']:
    for c in w.get('c') or []: have[c]|={nt(t) for t in w['t'].values()}
by=collections.defaultdict(list)
for o in rows:
    m=TY.get(o['cl']); 
    if not m or (o['s']=='met' and o['id'] not in met): continue
    if o['p'] not in EP or BADT.search(o['t']) or len(o['t'])<4 or len(o['t'])>95: continue
    p=EP[o['p']]
    if p['role'] not in('artist','photographer','sculptor','designer'): continue
    try: y1,y0=int(float(o['y'])),int(float(o['y0']))
    except: continue
    if y1-y0>12 or y1<y0: continue
    if re.search(r'\bafter\b|reproduc|heliogravure|photogravure after|electrotype',o['med'] or '',re.I): continue
    if m=='photo' and p['role']!='photographer' and 'photo' not in p.get('m',[]): continue      # a painter's photo record would mislead
    if o['w'] and (o['w']/o['h']>2.4 or o['h']/o['w']>2.4 or min(o['w'],o['h'])<700): continue
    ws=[EW[x] for x in p['w'] if x in EW and EW[x]['y'] is not None]; 
    if not ws: continue
    ys=[w['y'] for w in ws]; y=(y0+y1)//2
    if y<min(ys)-35 or y>max(ys)+35: continue
    by[(o['p'],m)].append((o,y,y1-y0,ws))
out=[]
for (pid,m),L in sorted(by.items()):
    p=EP[pid]; seen=set(have[pid]); own=[w for w in L[0][3] if w['m']==m]; cap=CAP[m] if own or m=='painting' else 3
    med0=collections.Counter(w['m'] for w in L[0][3]).most_common(1)[0][0]
    if m!=med0: cap=min(cap,5)
    # colourful / better documented first, spread over time
    L.sort(key=lambda t:(-(t[0].get('hl')=='True'),0 if t[0]['s']=='nga' else 1,t[2],len(t[0]['t'])))
    pick=[]; years=collections.Counter()
    for lim in(1,2,99):
        for o,y,sp,ws in L:
            k=nt(o['t']); 
            if len(pick)>=cap: break
            if k in seen or any(k[:14]==s[:14] for s in seen if len(s)>=14) or years[y//4]>=lim: continue
            seen.add(k); years[y//4]+=1; pick.append((o,y,sp,ws))
    for o,y,sp,ws in pick:
        near=sorted(ws,key=lambda w:(w['m']!=m,abs(w['y']-y)))[0]; same=[w for w in ws if w['m']==m] or ws
        inter=set.intersection(*[set(w['g']) for w in same])
        per='renaissance' if 1400<=y<1600 else 'baroque' if y<1770 else 'c19' if y<1900 else 'modern' if y<1945 else 'postwar' if y<1980 else 'contemporary'
        g=[x for x in near['g'] if EG.get(x,{}).get('k')=='period'][:1] or [per]
        if abs(near['y']-y)>25 and g[0]!=per: g=[per]
        for x in near['g']:
            k=EG.get(x,{}).get('k')
            if k in SAFE and (abs(near['y']-y)<=10 or (len(same)>=2 and x in inter)): g.append(x)
            if k=='smov' and near['m']==m and len(same)>=2 and x in inter and x not in('p-scr',):
                yr=EG[x].get('y') or [0,9999]
                if yr[0]-5<=y<=yr[1]+5: g.append(x)
        fam=p.get('fam'); lv=2 if fam and m==med0 else 3 if fam else 4
        i=o['s'][0]+o['id']
        im={'n':[o['src']],'c':[o.get('acc','')],'m':[met.get(o['id'],'') if o['s']=='met' else '']}[o['s'][0]][0]
        out.append([i,pid[2:],re.sub(r'\s+',' ',o['t']).strip(),y,1 if sp<=1 else 0,m,near['r'],g,lv,im])
print(len(out),collections.Counter(r[5] for r in out),collections.Counter(r[0][0] for r in out),'sanatci',len({r[1] for r in out}))
open(R+'/data/havuz.js','w',encoding='utf8').write('window.HAVUZ='+json.dumps(out,ensure_ascii=False,separators=(',',':'))+';\n')
print(os.path.getsize(R+'/data/havuz.js'))
