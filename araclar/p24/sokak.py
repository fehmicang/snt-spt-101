"""Sokak sanati eserleri (Wikimedia Commons, serbest lisansli fotograflar) -> data/sokak.js"""
import json,os,urllib.parse
R=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../..')
P=[('eduardo-kobra','Eduardo Kobra',2013),('os-gemeos','Os Gêmeos',2012),('invader','Invader',1998),('blek-le-rat','Blek le Rat',1991)]
W=[ # id, sanatci, yil, malzeme, bolge, (tr,fr,en), (yer tr,fr,en), dosya
('haring-boxers','keith-haring',1987,'sculpture','europe',('Boksörler','Les Boxeurs','Boxers'),('Potsdamer Platz, Berlin',)*3,'Boxer von Keith Haring, 1987, Berlin.jpg'),
('haring-red-dog','keith-haring',1987,'sculpture','europe',('Landois için Kırmızı Köpek','Chien rouge pour Landois','Red Dog for Landois'),('Almanya','Allemagne','Germany'),'Keith Harings "Red Dog for Landois" vor dem ZKM - geo.hlipp.de - 3204.jpg'),
('haring-life-christ','keith-haring',1990,'sculpture','europe',("İsa'nın Hayatı",'La Vie du Christ','The Life of Christ'),('Saint-Eustache Kilisesi, Paris','Église Saint-Eustache, Paris','Church of Saint-Eustache, Paris'),'Keith Haring, La vie du Christ, 1990 (49477620343).jpg'),
('haring-necker','keith-haring',1987,'painting','europe',('Necker Hastanesi Kulesi','Tour de l\'hôpital Necker','Necker Hospital Tower'),('Necker Çocuk Hastanesi, Paris','Hôpital Necker, Paris','Necker Hospital, Paris'),'Paris - Hôpital Necker (47138440592).jpg'),
('haring-bmw','keith-haring',1990,'painting','europe',('BMW Z1 Sanat Arabası','BMW Z1 Art Car','BMW Z1 Art Car'),('','',''),'Keith Haring BMW Z1 Art Car.jpg'),
('haring-luna','keith-haring',1987,'sculpture','europe',('Luna Luna Atlıkarıncası','Manège de Luna Luna','Luna Luna Carousel'),('Luna Luna lunaparkı, Hamburg (1987)','Parc Luna Luna, Hambourg (1987)','Luna Luna park, Hamburg (1987)'),'KeithHaringCarouselLunaLunaForgottenFantasy.jpg'),
('haring-amsterdam','keith-haring',1986,'painting','europe',('Amsterdam Duvar Resmi','Fresque d\'Amsterdam','Amsterdam Mural'),('Merkez Hal, Amsterdam','Marché central, Amsterdam','Central Market, Amsterdam'),'Keith Haring Muurschildering, Amsterdam.jpg'),
('haring-sida','keith-haring',1989,'painting','europe',("Hep Birlikte AIDS'i Durdurabiliriz",'Tous ensemble, nous pouvons arrêter le sida','Together We Can Stop AIDS'),('Barselona','Barcelone','Barcelona'),'006 Tots junts podem aturar la sida, mural de Keith Haring, pl. dels Àngels (Barcelona).jpg'),
('banksy-cctv','banksy',2008,'painting','europe',('Kameralar Altında Tek Ulus','One Nation Under CCTV','One Nation Under CCTV'),('Newman Street, Londra (silindi)','Newman Street, Londres (effacé)','Newman Street, London (removed)'),'Bansky one nation under cctv.jpg'),
('banksy-ball','banksy',2009,'painting','europe',('Top Oynamak Yasak','No Ball Games','No Ball Games'),('Tottenham, Londra (söküldü)','Tottenham, Londres (retiré)','Tottenham, London (removed)'),'Proibido Jogos de Bola 2009 Banksy Tottenham 01.jpg'),
('banksy-hammer','banksy',2013,'painting','namerica',('Çekiçli Çocuk','Hammer Boy','Hammer Boy'),('Upper West Side, New York',)*3,'Crowd gathered at "Hammer Boy" Banksy in Upper West Side October 2013.jpg'),
('banksy-migrant','banksy',2019,'painting','europe',('Göçmen Çocuk','L\'Enfant migrant','The Migrant Child'),('Venedik','Venise','Venice'),'Migrant Child by Banksy.jpg'),
('fairey-war','shepard-fairey',2014,'painting','europe',('Savaş Değil Sanat Yap','Make Art Not War','Make Art Not War'),('Mehringplatz, Berlin',)*3,'Berlin mural Make Art Not War.jpg'),
('fairey-mandela','shepard-fairey',2014,'painting','africa',('Mor Yağmur Protestosu (Mandela)','The Purple Rain Protest (Mandela)','The Purple Rain Protest (Mandela)'),('Braamfontein, Johannesburg',)*3,'Shepard Fairey Mandela Mural Johannesburg 2014.jpg'),
('kobra-etnias','eduardo-kobra',2016,'painting','americas',('Etnikler','Ethnies (Etnias)','Ethnicities (Etnias)'),('Porto Maravilha, Rio de Janeiro',)*3,'Mural Etnias, Panorama (Eduardo Kobra).jpg'),
('kobra-niemeyer','eduardo-kobra',2013,'painting','americas',('Oscar Niemeyer Portresi','Portrait d\'Oscar Niemeyer','Oscar Niemeyer'),('Paulista Caddesi, São Paulo','Avenue Paulista, São Paulo','Paulista Avenue, São Paulo'),'Oscar Niemeyer by Eduardo Kobra (mural, 2013).jpg'),
('gemeos-estrangeiro','os-gemeos',2009,'painting','americas',('Yabancı','L\'Étranger','O Estrangeiro (The Foreigner)'),('Vale do Anhangabaú, São Paulo (yıkıldı)','Vale do Anhangabaú, São Paulo (détruit)','Vale do Anhangabaú, São Paulo (demolished)'),'O Estrangeiro, graffiti por Os Gêmeos, Vale do Anhangabaú, São Paulo.jpg'),
('invader-paris','invader',1998,'painting','europe',('Uzay İstilacıları (Paris mozaikleri)','Space Invaders (mosaïques de Paris)','Space Invaders (Paris mosaics)'),('Paris sokakları','Rues de Paris','Streets of Paris'),'Space Invaders Paris.JPG'),
('gemeos-lisboa','os-gemeos',2010,'painting','europe',('Lizbon Cephesi (Crono Projesi)','Façade de Lisbonne (projet Crono)','Lisbon Façade (Crono Project)'),('Lizbon','Lisbonne','Lisbon'),'Os Gêmeos.jpg'),
('invader-whale','invader',2017,'painting','europe',('Málaga Balinası','La Baleine de Malaga','The Whale of Málaga'),('Málaga, İspanya','Malaga, Espagne','Málaga, Spain'),'La ballena de Málaga (Invader, 2017) 01.jpg'),
('invader-bailaora','invader',2017,'painting','europe',('Flamenkocu','La Bailaora','La Bailaora (Flamenco Dancer)'),('Málaga, İspanya','Malaga, Espagne','Málaga, Spain'),'Bailaora in Santa María Street (Invader, 2017).jpg'),
('blek-sybille','blek-le-rat',1991,'painting','europe',('Sybille İçin (Leipzig Madonnası)','Pour Sybille (la Madone de Leipzig)','Pour Sybille (Leipzig Madonna)'),('Karl-Liebknecht-Straße, Leipzig',)*3,'Blek le Rat 1991 »Pour Sybille« in Leipzig.jpg'),
]
L=['tr','fr','en']; o=[]
for i,a,y,m,r,t,p,f in W:
    e=urllib.parse.quote(f,safe='')
    o.append(dict(id='w:'+i,c=['p:'+a],y=y,yp=1,m=m,r=r,t=dict(zip(L,t)),pl=dict(zip(L,p)) if p[0] else None,g=['contemporary','streetart'],lv=2 if a in('keith-haring','banksy') else 3,
      img=dict(src=f'https://commons.wikimedia.org/wiki/Special:FilePath/{e}?width=1200',link=f'https://commons.wikimedia.org/wiki/File:{e}',credit='',lic='',**{'from':'Wikimedia Commons'})))
people=[dict(id='p:'+a,n=dict.fromkeys(L,n),w=[],g=['contemporary','streetart'],m=['painting'],by=None,y=y,role='artist') for a,n,y in P]
views={'invader-paris':[49202564,31721409,50438600,46889334,61335880],'haring-boxers':[],}
json.dump(views,open(os.path.dirname(os.path.abspath(__file__))+'/aci_ek.json','w'))
open(R+'/data/sokak.js','w',encoding='utf8').write('window.SOKAK='+json.dumps(dict(works=o,people=people),ensure_ascii=False,separators=(',',':'))+';\n'); print(len(o))
