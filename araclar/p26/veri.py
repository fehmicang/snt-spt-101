"""Parti 26: e1-e5.txt (eser), kisiler.txt, kulturler.txt, secim.json (Commons dosyalari) -> data/guclendirme.js
eser satiri: anahtar|kisi ya da =kultur|yil|tr|fr|en|yer (tek ya da tr;fr;en)|arama ||mecra |bolge   ;  '=' = oncekiyle ayni
secim.json: anahtar -> Commons sayfa numaralari (ilki asil gorsel, kalani baska aci)"""
import json,os,re,unicodedata,urllib.parse
D=os.path.dirname(os.path.abspath(__file__)); R=os.path.abspath(D+'/../..'); L=['tr','fr','en']
s=open(R+'/data/katalog.js',encoding='utf8').read(); C=json.loads(s[s.index('{'):s.rindex('}')+1])
N={p['n']['en']:p for p in C['people']}; BYID={p['id']:p for p in C['people']}; CU={}
N['Constantin Brancusi']=BYID['p:constantin-brancusi']; N['Levnî']=BYID['p:levni']
for w in C['works']:
    if w.get('cu'): CU.setdefault(w['cu'],w.get('cul') or dict.fromkeys(L,w['cu']))
for l in open(D+'/kulturler.txt',encoding='utf8'):
    e,t,f=l.rstrip('\n').split('|'); CU[e]=dict(tr=t,fr=f,en=e)
X=json.load(open(D+'/secim.json')); SEC=X['secim']; F=X['dosya']
WHY={}
for l in open(D+'/kisiler.txt',encoding='utf8'):
    p=l.rstrip('\n').split('|'); WHY[p[0]]=(int(p[1]),dict(zip(L,p[2:5])),len(p)>5 and p[5]=='f')
CITY={'London':'Londra;Londres;London','Venice':'Venedik;Venise;Venice','Florence':'Floransa;Florence;Florence','Seville':'Sevilla;Séville;Seville','Vienna':'Viyana;Vienne;Vienna','Barcelona':'Barselona;Barcelone;Barcelona','Bruxelles':'Brüksel;Bruxelles;Brussels','Zürich':'Zürih;Zurich;Zürich','München':'Münih;Munich;Munich','Athens':'Atina;Athènes;Athens','Roma':'Roma;Rome;Rome','Vaticano':'Vatikan;Vatican;Vatican City','Torino':'Torino;Turin;Turin','Milano':'Milano;Milan;Milan','Praha':'Prag;Prague;Prague','København':'Kopenhag;Copenhague;Copenhagen','Mexico City':'Meksiko;Mexico;Mexico City','México':'Meksiko;Mexico;Mexico City','Tombouctou':'Timbuktu;Tombouctou;Timbuktu','Moscow':'Moskova;Moscou;Moscow','Beijing':'Pekin;Pékin;Beijing','St Petersburg':'St. Petersburg;Saint-Pétersbourg;St Petersburg','Antwerp':'Anvers;Anvers;Antwerp','Mainz':'Mainz;Mayence;Mainz','Nürnberg':'Nürnberg;Nuremberg;Nuremberg','İstanbul':'İstanbul;Istanbul;Istanbul','Singapore':'Singapur;Singapour;Singapore','Napoli':'Napoli;Naples;Naples','Warsaw':'Varşova;Varsovie;Warsaw','Lisbon':'Lizbon;Lisbonne;Lisbon','Gyeongju':'Gyeongju;Gyeongju;Gyeongju','Al-\'Ula':'El-Ula;Al-Ula;Al-Ula','Luxor':'Luksor;Louxor;Luxor','Persepolis':'Persepolis;Persépolis;Persepolis','Santiago':'Santiago;Santiago;Santiago','Dublin':'Dublin;Dublin;Dublin','Granada':'Granada;Grenade;Granada','Kolkata':'Kalküta;Calcutta;Kolkata','Tokyo':'Tokyo;Tokyo;Tokyo','Amsterdam':'Amsterdam;Amsterdam;Amsterdam','Düsseldorf':'Düsseldorf;Düsseldorf;Düsseldorf','Köln':'Köln;Cologne;Cologne','Montréal':'Montreal;Montréal;Montreal','Lyon':'Lyon;Lyon;Lyon','Washington':'Washington;Washington;Washington','Philadelphia':'Philadelphia;Philadelphie;Philadelphia','San Francisco':'San Francisco;San Francisco;San Francisco','Pennsylvania':'Pensilvanya;Pennsylvanie;Pennsylvania','California':'Kaliforniya;Californie;California','South Dakota':'Güney Dakota;Dakota du Sud;South Dakota','Fort Worth':'Fort Worth;Fort Worth;Fort Worth','New Orleans':'New Orleans;La Nouvelle-Orléans;New Orleans','Sierra Leone':'Sierra Leone;Sierra Leone;Sierra Leone','Lagos':'Lagos;Lagos;Lagos','Zanzibar':'Zanzibar;Zanzibar;Zanzibar','Amazonas':'Amazonas;Amazonie;Amazonas','Naples':'Napoli;Naples;Naples','Mostar':'Mostar;Mostar;Mostar'}
def place(p):
    if not p: return None
    if ';' in p: return dict(zip(L,p.split(';')))
    if p in CITY: return dict(zip(L,CITY[p].split(';')))
    if ', ' in p:
        a,b=p.rsplit(', ',1)
        if b in CITY: return {l:a+', '+c for l,c in zip(L,CITY[b].split(';'))}
    return dict.fromkeys(L,p)
def slug(n): return re.sub(r'[^a-z0-9]+','-',unicodedata.normalize('NFKD',n.replace('ı','i').replace('ł','l').replace('ø','o')).encode('ascii','ignore').decode().lower()).strip('-')
def per(y): return next((k for m,k in [(500,'ancient'),(1400,'medieval'),(1600,'renaissance'),(1800,'baroque'),(1900,'c19'),(1945,'modern'),(1990,'postwar')] if y<m),'contemporary')
RT=dict(europe='r-europe',namerica='r-namerica',asia='r-fareast',anatolia='r-anatolia',americas='r-latam',islam='r-islam',southasia='r-southasia',africa='r-africa',middleeast='r-islam',world='r-other',oceania='r-other')
ROLE=dict(sculpture='sculptor',arch='architect',design='designer',photo='photographer')
WC={'Florence':'florence','Berlin':'berlin','Dessau':'dessau','Tokyo':'tokyo','Kyoto':'kyoto','Petra':'petra','Cusco':'cusco','Rio de Janeiro':'rio','São Paulo':'saopaulo','Brasília':'brasilia','Ankara':'ankara','İstanbul':'istanbul','Barcelona':'barcelona','Paris':'paris'}
# taninan eserler (seviye 2); digerleri 4, kulture bagli olanlar 3
LV2=set('hohle-fels laussel urfa-man catalhoyuk-seated lewis-chessmen brunswick-lion idia-head mausolus artemision-jockey spinario farnese-bull ankara-palas ziraat-hq pitti strozzi casa-vicens arc-triomf niteroi luxor ad-deir ginkakuji ollantaytambo nuremberg-chronicle moka lettera22 miura isetta tizio manesse orangerie vence minimoog mellotron tr808 dx7 google-glass verity mexico68 lange-la mayakovskaya kabuki guerrilla-girls burning-man graham'.split())
TRAD={'pf-asia','pf-mask','pf-tr'}
E={}
for f in ['e1','e2','e3','e4','e5','e6','e7','e8']:
    for l in open(f'{D}/{f}.txt',encoding='utf8'):
        l=l.rstrip('\n')
        if not l: continue
        if l[0]=='@': g=l[1:].split('|'); continue
        p=l.split('|'); E[p[0]]=(g,p+['']*4)
def src(f,w=1200): return f'https://commons.wikimedia.org/wiki/Special:FilePath/{urllib.parse.quote(f,safe="")}?width={w}'
WIKI={'arbus-grenade':1,'sherman96':1,'sherman153':1,'sherman-153':1,'wall-pfw':1,'wall-dead':1,'serrano-pc':1,'sherman48':1,'sherman93':1}
NEREDE={'namerica':'chicago1933 newyork1939 panama1915 macmurtrie wooden-mirror novachord sackbut rca-mk2 buchla100 minimoog arp2600 bay-lights nauman-neon sensorama eyephone power-glove google-glass vive stalacpipe trimpin sonic-bloom guerrilla-girls burning-man billion-rising mardigras-indians kwakiutl rubins-stainless irwin-scrim pulse-front dx7 echelman-she graham',
 'americas':'mexico68 madres barranquilla venado graham-inhotim','asia':'tr808 psvr cloudgate-cursive','southasia':'schmitz-gupta','africa':'gule makishi kumpo','oceania':'baining asaro','middleeast':'echad'}
NER={k:r for r,v in NEREDE.items() for k in v.split()}
W=[];P={};V={};GI=[]
for k,((g,m,r),p) in E.items():
    wiki=p[7][5:] if p[7].startswith('WIKI:') and k in WIKI else None
    if (k not in SEC and not wiki) or k in('articulated-intersect','nek-chand','strandbeest','penone-stone','buren-col','lyon-lights'): continue
    who,y,t,fr,en=p[1],int(p[2]),p[3],p[4],p[5]
    fr=t if fr=='=' else fr; en=fr if en=='=' else en
    m=p[9] or m; r=p[10] or r; r=NER.get(k,'europe') if r=='world' else r
    # tasarimdaki afis/kitap ortamlari ana mecrada kalir
    w=dict(id='w:'+k,t=dict(tr=t,fr=fr,en=en),y=y,yp=1,m=m,r=r,g=[per(y),g],lv=2 if k in LV2 else 3 if who[0]=='=' else 4)
    if g.startswith('ce-'): w['g']=[per(y)]; w['ce']=g
    pl=place(p[6]); 
    if pl: w['pl']=pl
    if m=='arch' and p[6] in WC: w['wh']=WC[p[6]]
    if who[0]=='=':
        c=CU[who[1:]]; w['cu']=c['en'] if who[1:] not in CU else who[1:]; w['cul']=c
        if g in TRAD: w['nd']=1
    else:
        q=N.get(who)
        if q: w['c']=[q['id']]
        else:
            yy,why,fem=WHY[who]; i='p:'+slug(who); w['c']=[i]
            P.setdefault(i,dict(id=i,n=dict.fromkeys(L,who),w=[],g=w['g'][:],m=[m],by=None,y=yy,role=ROLE.get(m,'artist'),why=why,**({'f':1} if fem else {})))
            if m not in P[i]['m']: P[i]['m'].append(m)
    if wiki: w['wk']=wiki
    else:
        d=F[str(SEC[k][0])]; f=d[0]; au=re.sub(r'(Unknown author)+|^(User:|Photograph ©|Photographer:|Photo by)\s*','',d[3]).strip(' ,;')
        w['img']=dict(src=src(f),link='https://commons.wikimedia.org/wiki/File:'+urllib.parse.quote(f.replace(' ','_'),safe=''),credit=au,lic=d[4],**{'from':'Wikimedia Commons'})
        if len(SEC[k])>1: V[k]=SEC[k][1:]
    topics=w['g']+[m]+([w['ce']] if 'ce' in w else [])+[RT[r]]; w['tp']=list(dict.fromkeys(topics)); W.append(w)
# var olan eserlere yeni acilar ve ek kumeler
V.update({'mehter':[76601594,185068077],'sema':[146785652],'zeybek':[162887861]})
TAG={'lyon-lumieres':'n-proj','cloud-gate':'in-pub','deux-plateaux':'in-pub','laughter':'in-pub','strandbeest':'n-kin','rock-garden':'in-obj','articulated-intersect':'n-robot','wrapped-reichstag':'in-thr','arc-wrapped':'in-thr','soto-penetrable':'in-per','cadillac-ranch':'in-obj','sacco':'d-ital','isotype':'d-type2','tres-riches-heures-du-duc-de-berry':'d-mbook','rani-ki-vav':'s-ind','neue-nationalgalerie':'ce-bau'}
o=dict(works=W,people=list(P.values()),views=V,tag=TAG)
open(R+'/data/guclendirme.js','w',encoding='utf8').write('window.GUCLU='+json.dumps(o,ensure_ascii=False,separators=(',',':'))+';\n')
print(len(W),'eser',len(P),'yeni kisi',sum(map(len,V.values())),'ek aci'); print('kisiler.txt fazlasi:',[k for k in WHY if 'p:'+slug(k) not in P and k not in N])
ids=[w['id'] for w in C['works']]; print('cakisan id:',[w['id'] for w in W if w['id'] in ids]); pid={p['id'] for p in C['people']}; print('cakisan kisi:',[i for i in P if i in pid])
t={}; [t.setdefault(w['t']['en'].lower(),[]).append(w['id']) for w in C['works']+W]; print('ayni baslik:',[(k,v) for k,v in t.items() if len(v)>1 and any(x['id'] in v for x in W)])
