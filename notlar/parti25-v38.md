# Parti 25 — v38 (30 Aralık 2026)
**Müzeleri gezelim** + öğrenme kümeleri alana göre katlanıyor (yalnız seçilen alan açık).
- 8 müze, 26 salon, 143 eser: Louvre 24, Orsay 20, Prado 18, Rijksmuseum 18, Chicago 18, Petit Palais 15, Taipei 15, SMK 15.
- Akış: müze → salon (kart: görsel, hikâye, ipucu, TR/FR/EN düğmesi, dinle) → 6 soruluk salon testi (en az 4) → çıkış sınavı (10 soru, en az 7) → damga. "Hangi müzede?" iki müzede birer salon geçince açılır. Durum: `S.muz[id]={r:{salon:puan},x,d}`.
- Kendi başına çalışır: `V.view='muze'`, `V.mz`; ana motorun sorularına karışmaz.
- Dosyalar: `araclar/p25/m1.txt, m2.txt` (eser satırı: anahtar|arama|sanatçı|yıl[~]|ad×3|hikâye×3|ipucu×3), `secim.txt` (Commons sayfa numaraları, 2. numara = testte kullanılan başka fotoğraf), `veri.py` → `data/muzeler.js`, `v38.js`, `apply25.py` (taban 693ff43). index.html elle değiştirilmez.
- Yeni müze eklemek: metin satırları → `aday.py` → `denetim.html?m=muze&p=N` (4 aday) ya da `&s=arama|arama` → seç → `?m=mjson&ids=` ile DOSYA ADINA bak (kopya eserler çıkıyor: Büyük Odalık'ın Flandrin kopyası, Yselmuiden) → `secim.txt` → `veri.py` → `apply25.py`.
- Gözle kontrol: `index.html?muze=hepsi`; doğrudan müze: `?muze=louvre`.
- Chicago (artic.edu) tarayıcıyı reddediyor, SMK API yanıt vermiyor, Rijksmuseum API çalışıyor. Bütün görseller Commons'tan canlı yükleniyor.
- Picasso "Yaşlı Gitarist" Commons'ta yok (telif); yerine Delaunay "Kırmızı Kule".
