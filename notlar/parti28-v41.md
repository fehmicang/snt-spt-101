# v41 — Parti 28: Sinema kümeleri (YAYINDA; 171 filmin kareleri TMDB adresinden canlı yüklenir, `reassemblage` görselsiz)

19 yeni küme (sinema 16 → 35), 172 yeni film, 632 yeni soru (`s-01`..`s-09`). Britanya kümesinin yerine Avustralya ve Yeni Zelanda kondu (Fehmican onayı, 1 Ocak 2027).

## Dosyalar (araclar/p28)
- `f1.txt`, `f2.txt`: filmler (`kısa ad|en|tr|fr|yıl|yönetmen|ülke|seviye|not tr|fr|en`). `c1..c3.txt`: küme metinleri. `qhand28.txt`: el yazısı sorular. `groups28.py`: gruplar, kümeye katılan eski filmler, zanaat künyeleri. `ulke28.json`: ülke adları.
- `kareler28.txt` (171 satır): `kısa ad|TMDB no|yol yol yol`, ilk yol asıl kare.
- `TMDB_TOKEN=... python3 tmdb28.py bul` sonra `sayfa`: aday kareleri toplar, temas sayfası yapar. Anahtar depoya yazılmaz.
- `python3 build28.py` → data/; `python3 apply28.py` → index.html (34bf129 üstüne `v41.js`). Test: `python3 ../ev.py <index.html tam yolu> t41.js` (yaklaşık 18 dk; başına `(window.HIZLI=1),` konursa 5 dk).

## Kurallar
- Görüntü, kurgu, müzik ve yapım tasarımı kümelerinde yönetmen sorulmaz, o işi yapan kişi sorulur (`craft`).
- Filmlerde yüzyıl şıkkı çıkmaz.

## Kalan
