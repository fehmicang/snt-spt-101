# SNT-SPT 101 — Parti 16 (v28): Tasarım ve grafik (dünya)

Taban v27.3 (GitHub 4f1a534). Banka 6395 → **7035** (+640). Katalog 1901 → 2032 eser (+131), 959 → 1041 kişi (+82). Gruplar +14 (k:'smov', art:'design'). Kümeler 94 → **108** (+14, Tasarım dalı 8 → 22).

## Kurulum (araclar/p16)
`build16.py` (orig/katalog.js + works16/people16/groups16/clusters16 → data/katalog.js + data16.json) → `gen16.py` (q-01..q-07 → data/sorular-tasarim.js; orig yedeğinden okur, q-0* önekli soruları değiştirir) → `apply16.py` (orig/index.html + learn28.js + DATA16 → index.html, APP_VER v28, ?v=28). Test `t28.js` (araclar/ev.py ile): 640 soru × 3 dil render, 14 küme × 3 seviye slayt/ısınma/kontrol/derin panel, üreticiler — hata yok.
orig/ = v27.3'ün data/katalog.js, data/sorular-tasarim.js ve index.html kopyası (/home/claude/w/p16/orig). Commons dosya adlarının hepsi (131) API ile doğrulandı; dosya adı works16.py'de son alanda.

## Gruplar (adlarda dönem + coğrafya)
d-mbook Ortaçağ Avrupası el yazmaları ve tezhip · d-easia Doğu Asya'da baskı ve kitap (Çin, Kore, Japonya) · d-isl İslam dünyasında kitap sanatı ve hat · d-belle Fransa ve Belçika'da Belle Époque afişi · d-vienna Viyana tasarımı: Thonet'den Wiener Werkstätte'ye · d-sov Sovyet avangard grafiği · d-avant Orta Avrupa ve Hollanda'da avangard grafik ve Yeni Tipografi · d-deco Art Deco ve Streamline (Fransa, ABD, Japonya) · d-usgov ABD kamu afişi (1917–1945) · d-info Bilgi grafiği ve veri görselleştirme · d-logo Kurumsal kimlik ve logo · d-olymp Olimpiyat ve dünya fuarı grafiği · d-couture Paris haute couture'ü · d-radical Radikal tasarım, Memphis ve postmodern tasarım.
6 eski eser yeni gruplara eklendi (La Goulue, Mucha Mevsimler, Kızıl Kama, We Can Do It, I ❤ NY, Londra metro haritası).
Eserlerde yeni alan `ty` (manuscript, printed, calligraphy, poster, magazine, furniture, object, garment, logo, chart, vehicle, textile). Başlıklarda tasarımcı adı yok (kim yaptı sorusu ele vermesin).

## Kümeler (learn28.js)
Parti 15'in gelenek (eser) motoru kullanıldı, `br:'design'`. Kart ve slaytta etiket "Tasarım kümesi"; eser slaydında "Tür". Kontrol soruları: on yıl (1800 sonrası) ya da yüzyıl, tür, hangisi değil (tasarım eserleriyle). Olimpiyat grafiği yıl yazdığı için on yıl sorusu almaz. GEN.who/which tasarım gruplarında çeldiricileri aynı/komşu gruptan alır.
Kümeler: dk-mbook, dk-easia, dk-isl, dk-belle, dk-vienna, dk-sov, dk-avant, dk-deco, dk-usgov, dk-info, dk-logo, dk-olymp, dk-couture, dk-radical.

## Sorular (640, `q-` öneki, hepsi sorular-tasarim.js)
q-01 hangi akım/dönem (137) · q-02 kim tasarladı (105) · q-03 D/Y grup/zaman/tasarımcı (131) · q-04 on yıl ya da yüzyıl (110) · q-05 ne tür tasarım (80) · q-06 hangisi değil (28) · q-07 el yazısı 49: 8 beş ipuçlu "hangi akımım?", 5 "hangisi önce?", 12 Fransızca terim (affiche, mise en page, enluminure, lettrine, empattement, caractère, charte graphique, griffe, prêt-à-porter, maquette, pictogramme, papier marbré), Türkiye (Müteferrika 1727, Harf Devrimi 1928, İhap Hulusi Görey, Necmeddin Okyay, Ayasofya levhaları, tuğra, hilye), Tschichold, Wyman, Dior, Schiaparelli, Rodçenko, Cassandre, Vignelli, Aicher, Rabanne.

## Sonraki
- Plan: Parti 17 fotoğraf + yeni medya, 18 Avrupa dışı mimarlık.
- Tasarımda eksik kalanlar: savaş sonrası Japon grafiği (Yokoo, Tanaka, Fukuda), Polonya afiş okulu, Küba afişi, İsviçre üslubu, psikedelik afiş, albüm kapakları, Londra/Tokyo/Anvers modası (Quant, Westwood, Miyake, Kawakubo, Margiela, Chalayan), Türkiye grafik tasarımı (görselleri bulunursa). Bunların çoğu telifli; görsel yerine metin sorusu ya da enwiki `wk` gerekebilir.
- dk-avant halkası ince (6 eser): Commons'ta Tschichold, Bayer, Heartfield, Teige, Zwart görseli bulunamadı.
