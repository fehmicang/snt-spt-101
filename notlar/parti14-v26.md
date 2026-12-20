# SNT-SPT 101 — Parti 14 (v26): Çağdaş sanat (1960 sonrası) + YouTube

Taban v25 (GitHub ec73597). Banka 5261 → **5796** (+535). Katalog 1663 → 1743 eser (+80), 879 → 934 kişi (+55). Kümeler 63 → **77** (+14).

## Kurulum (araclar/p14)
`build14.py` (katalog.orig.js + works14/people14/groups14/hints14/clusters14 → data/katalog.js + data14.json) → `gen14.py` (soru üretimi + qhand14 → data/sorular-*.js; orig/ yedeklerinden okur, c-0* önekli soruları değiştirir) → `apply14.py` (index.orig.html + learn26.js + DATA14 → index.html, APP_VER v26, ?v=26). Artifact için `const WEB=false;`. Test: `t26.js` (ev.py ile): 535 soru × 3 dil render, 14 küme × 3 seviye akış, YouTube blokları, üreticiler — hata yok. Not: t25.js tüm kümelerde iki seviyede bellek yetmiyor; tek seviyede eski kümeler hatasız.

## İçerik
- Yeni akım/grup (k:movement): perfart, videoart, installation ("Çağdaş enstalasyon ve dev ölçekli işler (1990 sonrası)"), chinacont, afrcont, trcont (Türkiye çağdaş sanatı 1975 sonrası). Açıklama (s) eklendi: fluxus, nouveaurealisme, monoha, relational, picturesgen, neoconcrete, netart, gutai. Kadın bayrağı düzeltildi (Judy Chicago, Atsuko Tanaka, Doris Salcedo, Nancy Holt, Kara Walker, Mona Hatoum, Eva Hesse…).
- 80 yeni eser: 45'i Commons görseli (Chrome'da Commons API ile doğrulandı, genişlik ≥600), 35'i enwiki pageimage (`wk`). Görseli olmayan çok sayıda performans/kavramsal iş metin sorusu oldu.
- 14 küme (`ct-`): concept, min, flux, perf, land, povera, nr, yba, fem, china, afr, street (akım) + inst, video (tema, R25.only halkası). Yeni dal: Plastik sanatlar → "Enstalasyon ve kavramsal sanat". 64 çekirdek sanatçıya HINT (h/f × 3 dil).
- Sorular: c-01 kim yaptı (80) · c-02 hangi akım (146) · c-03 D/Y (85) · c-04 on yıl (62) · c-05 hangisi değil (36) · c-06 el yazısı 126 (10 beş ipuçlu "hangi akımım?", Fransızca terimler: in situ, commissaire d'exposition, vernissage, accumulation, tableau-piège, art corporel, éphémère, Soleau zarfı; Türkiye: İstanbul Bienali 1987, Yeni Eğilimler 1977, Füsun Onur, Sarkis, Nil Yalter, Kutluğ Ataman, Halil Altındere, Refik Anadol, Ayşe Erkmen).

## YouTube (learn26.js)
- Doğrulanmış 10 video kimliği (Chrome'da YouTube aramasından): Spiral Jetty (Dia), Paik (Tate), Rosler (MCA), Floating Piers (PBS), Gutai/Shiraga (Christie's), Klein Antropometri, Tinguely, Beuys tavşan, Abramović–Ulay, Cut Piece.
- Web sürümünde küçük resim + tıklayınca youtube-nocookie gömülü oynatıcı; her yerde "YouTube'da izle" linki. Silinmiş video kontrolü: küçük resim 120 px gelirse video `ytbad` listesine girer, kutu kaldırılır.
- Performans/video/Fluxus/Gutai eserlerinde (25 eser) bozulmayan "YouTube'da ara" linki. Cevaptan sonra (linksBlock) ve küme slaytlarında (sanatçı videosu ya da imza eserin videosu).

## Sonraki
- Halkalar ince: povera, nr, china, street, flux 0 ikinci halka (görselli eser eksik). Kounellis, Merz, Penone, Spoerri, Cai Guo-Qiang, Invader için Commons görseli bulunursa halka büyür.
- Plan: Parti 15 heykel (derinlemesine), 16 tasarım-grafik, 17 fotoğraf + yeni medya, 18 Avrupa dışı mimarlık.
