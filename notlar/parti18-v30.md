# SNT-SPT 101 — Parti 18 (v30): Fotoğraf ve yeni medya kümeleri

Taban v29 (GitHub 881d59c). Banka 7346 → **7761** (+415). Katalog 2033 → 2156 eser (+123), 1042 → 1126 kişi (+84). Gruplar +15 (k:'smov'). Kümeler 124 → **139**: Fotoğraf dalı 5 → 16, Yeni medya dalı 1 → 5.

## Kurulum (araclar/p18)
`python3 gen18.py` (katalog, sorular, data18.json) → `python3 apply18.py` (index.html, APP_VER v30, ?v=30). Taban dosyalar `git show 881d59c:…` ile okunur. Test: `python3 ../ev.py <index.html> t30.js`: 415 soru × 3 dil, 15 küme × 3 seviye × 3 dil, hata yok.
Metinler: works18.txt (eser + not + teknik + Commons dosyası), people18.txt, retag18.txt (yeni kümelere eklenen 19 eski eser), clusters18.txt, qhand18.txt; near18.json (çeldirici komşular), tech18.json (teknik adları ve açıklamaları).

## Kümeler
Fotoğraf (br:'photo'): fk-calo, fk-paris, fk-vic, fk-west, fk-sci, fk-ott, fk-asia, fk-latin, fk-color, fk-nv, fk-fsa.
Yeni medya (br:'newmedia'): nk-light (ışık), nk-robot (etkileşimli ve robotik), nk-gen (bilgisayar sanatından yapay zekâya), nk-proj (projeksiyon, medya cephesi, sürükleyici mekân).
Akış: dönem → 2 fikir slaytı ("Fotoğraf dili" / "Kavram") → 5 eser (8 ve daha az eserli kümede 4) → toparlama. Eser slaydında teknik ya da araç yazar. Kontrol: teknik ya da yapan, on yıl, hangisi değil.

## Sorular (`v-` öneki; sorular-fotograf.js +297, sorular-yenimedya.js +118)
v-01 hangi dönem/alan 138 · v-02 kim çekti/yaptı 114 · v-03 hangi teknik/araç 66 (yeni tür) · v-04 hangisi değil 30 · v-05 eşleştirme 15 · v-06 sıralama 13 · v-07 el yazısı 39 (15 beş ipuçlu, 24 terim/olay; Fransızca: cliché, tirage, plongée/contre-plongée, mission héliographique).
Çeldirici komşular birbiriyle örtüşmeyen gruplardan seçildi (ör. f-pio, f-calo'ya şık olarak gelmez).

## Hata düzeltmesi
İngilizce metinde "constructor" sözcüğü geçince kelime sözlüğü çöküyordu (Object.prototype). Sözlükler prototipsiz nesne yapıldı.

## Eksikler / sonraki
- Telif nedeniyle görseli olmayanlar: Afrika stüdyo fotoğrafı (Seydou Keïta, Malick Sidibé), Ara Güler ve Türkiye'nin 20. yüzyıl fotoğrafı, Sander, Renger-Patzsch, Rodçenko, Brassaï, Kertész, Martín Chambi, Japonya'da Provoke.
- Yeni medyada net art ve video için kendi eser kümesi yok (Commons'ta görsel az); ct-video ve netart grubu duruyor.
- Eski sanatçı kümeleri ph-pio, ph-pict, ph-doc, ph-press, ph-con aynen kaldı.
- Sırada: Parti 19 baskı sanatları (gravür, ağaç baskı, litografi, ukiyo-e, serigrafi) ve kümeleri; sonra Avrupa dışı mimarlık.
