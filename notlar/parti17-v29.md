# SNT-SPT 101 — Parti 17 (v29): Sinema kümeleri, akım paneli, Detay kuralı

Taban v28 (GitHub 8416823). Banka 7005 → **7346** (+341). Katalog 2032 → 2033 eser (Yol), 1041 → 1042 kişi (Şerif Gören). Gruplar +6 (k:'cper'). Kümeler 108 → **124** (+16, Sinema dalı 0 → 16).

## Kurulum (araclar/p17)
`python3 gen17.py` (build17.py'yi çağırır: data/katalog.js, data17.json, data/sorular-*.js) → `python3 apply17.py` (index.html, APP_VER v29, ?v=29). Taban dosyalar `git show 8416823:…` ile okunur, ayrı orig/ klasörü gerekmez. Test: `python3 ../ev.py <index.html> t29.js` — 341 soru × 3 dil, 16 küme × 3 seviye × 3 dil, 109 akım paneli, 480 detay/zoom üretimi: hata yok.
Metin dosyaları: clusters17.txt (küme), notes17.txt (80 film notu), info17.txt (54 akım paragrafı), qhand17.txt (57 el yazısı soru).

## Kümeler (br:'cinema', gelenek motoru, film slaytları)
ck-silent, ck-germexp, ck-sov, ck-poetic, ck-classic, ck-noir, ck-neoreal, ck-jap, ck-nv, ck-eumod, ck-cenw (Polonya + Çekoslovakya), ck-third (Latin Amerika + Afrika), ck-newhw, ck-sin (Çin, Tayvan, Hong Kong), ck-iran, ck-tr (üç dönem; Yeşilçam'ın akım olmadığını anlatır).
Akış: akım → 2 "Film dili" slaytı (k:'cs', c.cs) → 5 film (7 filmden küçük kümelerde 4, ısınmaya görülmemiş film kalsın diye) → toparlama. Film slaydında yönetmen, ülke, konu, YouTube fragman araması. Kontrol: yönetmen, on yıl, hangisi değil.
Yeni gruplar: silent, eumod, cenw, third, sinnw, trcin. Filmler ve ilgili 352 eski soru küme gruplarıyla etiketlendi. 17 film başlığının Türkçesi/Fransızcası düzeltildi (katalogda İngilizce kalmıştı).

## Sorular (`r-`, sorular-sinema.js)
r-01 hangi akım/dönem 108 · r-02 konudan filmi bul 91 · r-03 hangisi değil 32 · r-04 film–yönetmen eşleştirme 24 · r-05 sıralama 16 · r-06 film dili 12 · r-07 el yazısı 57 (16 beş ipuçlu, 41 terim/olay) · r-08 Yol 1.

## Motor
- Akım paneli: cevaptaki "Akım: …" satırına dokununca tanım + tarih paragrafı, Google, Wiki (uygulama dilinde), YouTube ("What is art movement X?"; sinema akımlarında "What is film movement X?"). Metin sırası: info17 → o akımın kümesi → grup cümlesi. Filmlerde ve "hangi akım?" sorularında da çıkar.
- Detay ve Aşamalı açılım: DET_MED = resim, baskı, fotoğraf, heykel. Animasyon çıkarıldı, eski oturumlardan kalan animasyon detayları da gösterilmez. Fotoğraf ve heykelde kırpma ayrıntının yoğun olduğu, konuya yakın bölgeden (cropPoint 'dense', tohum 'D:').

## Eksikler / sonraki
- Bu oturumda TMDB yalnız sayfa sayfa açılabildi; toplu film eklenmedi. İnce kümeler: ck-sov, ck-neoreal, ck-cenw, ck-iran (6'şar film), ck-poetic, ck-third (7'şer).
- Kümesi olmayan sinema grupları: Yeni Alman Sineması, Dogma 95, Mutfak lavabosu gerçekçiliği, Kore, Paralel sinema, Bollywood, Hong Kong, Mısır (panelleri var).
- Sırada: Parti 18 fotoğraf kümeleri (dal 5) + yeni medya (1); Parti 19 baskı sanatları (gravür, ağaç baskı, litografi, ukiyo-e, serigrafi) ve kümeleri; sonra Avrupa dışı mimarlık.
