import hashlib,json,os
from urllib.parse import quote
D=os.path.dirname(os.path.abspath(__file__)); R='''self-burial|Keith Arnatt, 1970.jpg|Dogtoy17|CC BY-SA 4.0|847
larmes-d-acier|Les Larmes d'acier-Vue partielle.jpg|Marie-Jo Lafontaine|CC BY-SA 4.0|586
the-more-the-better|The More, the Better (다다익선(多多益善)) 백남준 PAIK Namjune(1932~2006).jpg|Republic of Korea|CC BY-SA 4.0|5206
the-visitors|Ragnar Kjartansson - The Visitors, Temporary exhibition in the San Francisco Museum of Modern Art 05.jpg|GualdimG|CC BY-SA 4.0|4000
the-visitors|Ragnar Kjartansson - The Visitors, Temporary exhibition in the San Francisco Museum of Modern Art 02.jpg|GualdimG|CC BY-SA 4.0|3000
the-visitors|Ragnar Kjartansson - The Visitors, Temporary exhibition in the San Francisco Museum of Modern Art 04.jpg|GualdimG|CC BY-SA 4.0|4000
the-visitors|Ragnar Kjartansson - The Visitors, Temporary exhibition in the San Francisco Museum of Modern Art 01.jpg|GualdimG|CC BY-SA 4.0|4000
comedy-of-danger|NLW Image Richard Hughes.png||Fair use|293|en
lindberghflug|Bertolt-Brecht.jpg|Jörg Kolbe|CC BY-SA 3.0 de|2832
fall-of-the-city|Archibald MacLeish.jpg||Public domain|2086
fall-of-the-city|Archibaldmacleish.jpeg||Public domain|1517
war-of-the-worlds-radio|Orson Welles War of the Worlds 1938.jpg|Acme News Photos|Public domain|3831
war-of-the-worlds-radio|Orson Welles 1938 War of the Worlds.jpg|The Express|Public domain|1436
war-of-the-worlds-radio|WOTW-Cartoon-Callan.jpg|The Cecelia Company|Public domain|2640
jugement-de-dieu|Antonin Artaud 1926.jpg|Agence Meurisse|Public domain|2527
traume-eich|Guenter Eich.jpg|Detlefhansenfoto|CC BY-SA 4.0|2288
under-milk-wood|Dylan Thomas and Caitlin Macnamara at Brown’s Hotel, Laugharne, South Wales in 1938.png|Nora Summers|Public domain|1583
under-milk-wood|Dylan Thomas's shed - geograph.org.uk - 15855.jpg|Richard Knights|CC BY-SA 2.0|640
all-that-fall|Samuel Beckett, Pic, 1 (cropped).jpg|Roger Pic|Public domain|1982
gute-gott-manhattan|Ingeborg-Bachmann-1962.jpg|Mario Dondero|Public domain|370
embers|Manuscript of Embers (play) by Samuel Beckett.jpg|Dmitrij Rodionov|CC BY-SA 4.0|4671
die-maschine|Myart georges-perec 1978.jpg|Monozigote|CC0|473
hitchhikers-guide|Douglas adams portrait.jpg|Michael Hughes|CC BY-SA 2.0|600
hitchhikers-guide|Douglas Adams (ApacheCon).jpg|moosezone|CC BY 2.0|1280
a-needle-woman|A Needle Woman PS1.jpg|Kimsooja Studio|CC BY-SA 4.0|720
a-needle-woman|Kimsooja, A Needle Woman Tokyo, video still, 1999.jpg|Kimsooja Studio|CC BY-SA 4.0|432
o-peixe|O Peixe Selects 6.00025160 T 120 1600 c.jpg|Jonathas de Andrade|CC BY-SA 4.0|1600
o-peixe|O Peixe, 2016, Jonathas de Andrade, Complexo brasil, Fundação Calouste Gulbenkian, Lisboa 07.jpg|GualdimG|CC BY-SA 4.0|1600
obscure-white-messenger|Obscure White Messenger, 2010, Film Still.png|Penny Siopis|CC BY-SA 4.0|786'''
O={}
for l in R.split('\n'):
    s,f,a,lic,w,*e=l.split('|'); n=f.replace(' ','_'); h=hashlib.md5(n.encode()).hexdigest(); p=f'{h[0]}/{h[:2]}/{quote(n,safe="()!,~*:;@$")}'; c='en' if e else 'commons'
    u=f'https://thumb.wikimedia.org/wikipedia/{c}/thumb/{p}/1280px-{quote(n,safe="()!,~*:;@$")}' if int(w)>1280 else f'https://upload.wikimedia.org/wikipedia/{c}/{p}'
    O.setdefault(s,[]).append([u,f'https://{"en.wikipedia" if e else "commons.wikimedia"}.org/wiki/File:'+quote(n,safe="()!,~*:;@$"),a,lic,'Wikipedia' if e else 'Wikimedia Commons'])
json.dump(O,open(D+'/commons30.json','w',encoding='utf8'),ensure_ascii=False,indent=0)
