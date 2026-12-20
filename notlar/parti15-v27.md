# SNT-SPT 101 — Parti 15 (v27): Dünya heykel gelenekleri (tarih öncesinden 1815'e)

Taban v26 (GitHub 5991a95). Banka 5796 → **6395** (+599). Katalog 1743 → 1901 eser (+158), 934 → 959 kişi (+25). Gruplar +17 (k:'smov', art:'sculpture'). Kümeler 77 → **94** (+17, yeni tür: gelenek kümesi).

## Kurulum (araclar/p15)
`build15.py` (orig/katalog.js + works15/people15/groups15/clusters15 + picks15.tsv → data/katalog.js + data15.json) → `gen15.py` (k-01..k-07 → data/sorular-heykel.js; orig yedeğinden okur, k-0* önekli soruları değiştirir) → `apply15.py` (orig/index.html + learn27.js + DATA15 → index.html, APP_VER v27, ?v=27). Test `t27.js` (araclar/ev.py ile): 599 soru × 3 dil render, 17 küme × 3 seviye slayt/ısınma/kontrol/derin panel, üreticiler — hata yok.
Not: orig/ = v26'nın data/*.js ve index.html kopyası (repo dışında, /home/claude/w/p15/orig). Yeniden kurmak için önce v26 dosyaları orig/'e kopyalanmalı.

## Gruplar (adlarda dönem + coğrafya)
s-pre Tarih öncesi heykel (dünya) · s-egy Antik Mısır · s-mes Antik Mezopotamya ve İran · s-anat Antik Anadolu: Hititlerden Kommagene'ye · s-gre Arkaik ve Klasik Yunan · s-hel Helenistik (Doğu Akdeniz) · s-rom Antik Roma · s-gand Erken Güney Asya: Maurya, Gandhara, Mathura, Gupta · s-ind Hindistan Hindu tapınak heykeli · s-sea Güneydoğu Asya: Khmer ve Cava · s-chn Antik ve ortaçağ Çin · s-jpn Japon: Kofun'dan Kamakura'ya · s-afr Batı ve Orta Afrika: Nok'tan Benin'e · s-amer Mezoamerika ve And · s-rmq Avrupa Otto dönemi ve Romanesk · s-goth Avrupa Gotik · s-ibe İspanya ve Latin Amerika Barok heykeli.
18 eski eser bu gruplara eklendi (Willendorf, Narmer, Sfenks, Katip, Ur Sancağı, Lamassu, Diskobolos→p:myron, Laokoon, Ölen Galyalı, Augustus, Pişmiş Toprak Ordu, Ife, İdia, Nkisi, Olmek başları, Güneş Taşı, Raimondi).

## Eserler ve görseller
158 yeni eser, hepsi açık Commons dosyası (Chrome'da Commons arama API'siyle seçildi, genişlik ≥800, dosya adları imageinfo/hash ile doğrulandı). Anonim eserlerde `cu` (en) + `cul` (3 dil kültür adı; wName bunu gösterir), her eserde `mat` (malzeme) ve 1–2 cümlelik slayt notu (data15.notes). Başlıklardan sanatçı adı çıkarıldı (“Doriforos (Roma kopyası)”), “kim yaptı” sorusu ele vermesin diye.
25 yeni heykeltıraş: Thutmose, Miron, Polikleitos, Fidias, Praksiteles, Lisippos, Leokhares, Tori Busshi, Unkei, Kaikei, Gislebertus, Usta Mateo, Naumburg Ustası, Nicola/Giovanni Pisano, Claus Sluter, Michael Pacher, Riemenschneider, Peter Vischer, Montañés, Gregorio Fernández, Alonso Cano, Pedro de Mena, Salzillo, Aleijadinho.

## Gelenek kümeleri (learn27.js, kind:'trad')
Anonim geleneklerde sanatçı slaydı olamayacağı için yeni motor: slaytlar eser üzerinden. Akım slaydı (giriş + “Daha fazla bilgi” açılır metni) → 5 eser slaydı (resim, kültür/sanatçı, not, tarih, malzeme, yer, halka etiketi) → toparlama (mozaik + kümenin diğer eserleri). Eser kadrosu seviyeye göre (MIX15: çekirdek/ikinci/derin halka), önce görülmemiş eserler (S.wseen). Isınma: slaytta gösterilmeyen eserlerle “hangi gelenek?”; kontrol: yüzyıl, malzeme, hangisi değil (yalnız başlıklar). Ana sorular grubun bütün sorularından. Kart: “Gelenek kümesi”, görülen eser sayısı. Derin panel: giriş + paragraflar + bütün eserler.
Kümeler: sk-pre, sk-egy, sk-mes, sk-anat, sk-gre, sk-hel, sk-rom, sk-gand, sk-ind, sk-sea, sk-chn, sk-jpn, sk-afr, sk-amer, sk-rmq, sk-goth, sk-ibe (dal: Heykel).
GEN.who / GEN.which yeni gruplarda çeldiricileri aynı ya da komşu gelenekten alır (Gotik heykel için Richard Serra çıkmaz).

## Sorular (599, `k-` öneki, hepsi sorular-heykel.js)
k-01 hangi gelenek/dönem (176, görselli, çeldiriciler komşu gelenekler NEAR) · k-02 kim yaptı (30) · k-03 D/Y gelenek/yüzyıl/sanatçı (115) · k-04 hangi yüzyıl (100) · k-05 malzeme (100; taş/mermer çakışması dışlanır) · k-06 hangisi değil (34, yalnız eser adları) · k-07 el yazısı 44: 8 beş ipuçlu “hangi geleneğim?”, Fransızca terimler (contrapposto, tympan, chapiteau historié, retable, pleurant, gisant, estofado/encarnación, laque sèche, cire perdue, sourire archaïque, drapé mouillé, haut/bas-relief), Türkiye (Göbekli Tepe, Nemrut, Karatepe ve Halet Çambel, Hititler, Pergamon), iadeler (Benin 1897, Bamiyan 2001).

## Sonraki
- Plan: Parti 16 tasarım-grafik, 17 fotoğraf + yeni medya, 18 Avrupa dışı mimarlık.
- Heykelde eksik kalanlar: Okyanusya (Rapa Nui, Maori), Kore (Silla), Bizans fildişi ve kabartması, İslam dünyasında figürlü metal işleri, Osmanlı mezar taşları; Edo dönemi netsuke ve Hindistan Babür sonrası.
- Gelenek kümesi motoru mimarlık (anonim yapılar) ve diğer anonim alanlar için de kullanılabilir.
