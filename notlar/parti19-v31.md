# SNT-SPT 101 — Parti 19 (v31): Baskı sanatları

Taban v30 (GitHub 21aa559). Banka 7761 → **8258** (+497, `u-` öneki, yeni dosya data/sorular-baski.js). Katalog 2156 → 2316 eser (+160), 1126 → 1188 kişi (+62). Gruplar +15 (k:'smov'). Kümeler 139 → **154**; yeni dal: **Baskı sanatları (br:'print') 15 küme**.

## Kurulum (araclar/p19)
`python3 gen19.py` → `python3 apply19.py`. Taban dosyalar `git show 21aa559:…` ile okunur. Test: `python3 ../ev.py <index.html> t31.js` (497 soru × 3 dil, 15 küme × 3 seviye × 3 dil, hata yok).
Metinler: works19.txt (eser + teknik + not + Commons dosyası), people19.txt, retag19.txt (kümelere eklenen 19 eski baskı), clusters19.txt, qhand19.txt; near19.json, tech19.json (17 baskı tekniği).

## Kümeler
bk-early (1420–1560), bk-bar (1589–1655), bk-c18 (1720–1820), bk-lit (Fransa'da taşbaskı), bk-uk1 ve bk-uk2 (ukiyo-e), bk-jmod (Meiji → shin-hanga), bk-rev (asitli baskının dirilişi), bk-fin (yüzyıl sonu), bk-exp (Alman dışavurumcu), bk-mex (Meksika), bk-usa (ABD), bk-scr (serigrafi), bk-ott (Osmanlı ve İran), bk-asia (Çin, Vietnam, Hindistan).

## Sorular
u-01 hangi dönem/gelenek 180 · u-02 kimin baskısı 139 · u-03 hangi teknik 75 · u-04 hangisi değil 30 · u-05 eşleştirme 13 · u-06 sıralama 15 · u-07 el yazısı 45 (15 beş ipuçlu, 30 terim/olay; Fransızca: burin, eau-forte, épreuve, état, manière noire, raclette).

## Motor
- "Baskı sanatları" ayrı alan (Alan sekmesi, 3. sanat) ve ayrı küme dalı. MED_TAG.print eklendi; eski baskı eserleri ve soruları da bu alana girer.
- v30 küme motoru artık PMB listesindeki bütün dallarda çalışır; yeni dal için PMB'ye ad ve LW18'e metin eklemek yeter.
- Büyük Dalga katalogda "resim" görünüyordu, baskı olarak düzeltildi.
- 1800 öncesi baskılarda on yıl sorusunun şıkları 30'ar yıl aralıklıdır.

## Eksikler / sonraki
- 1950 sonrası baskı telif nedeniyle az: Corita Kent, Lichtenstein, Hockney, TGP (Méndez), Türkiye özgün baskısı (Mustafa Aslıer, Aliye Berger).
- Yeni sanatçıların çoğunda HINT metni yok; bu yüzden aşamalı açılım (zoom) sorusuna girmezler.
- Sırada: Avrupa dışı mimarlık.
