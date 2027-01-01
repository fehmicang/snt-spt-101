# Parti 29 (v41): video oyunları

193 oyun, 20 küme (`vk-*`), 777 soru (`vg-01`..`vg-09`), 135 yeni kişi. Dal: "Anlatı ve etkileşim" > Video oyunları.

- Kaynak: `araclar/p29/` (g1-g4.txt oyunlar, c1-c2.txt küme metinleri, groups29.py gruplar/komşular/teknikler/ülkeler, qhand29.txt elle yazılan 60 soru, steam1-2.txt + wiki.txt görsel adresleri, v41g.js motor eki, t29.js test).
- Derleme sırası: `p28/build28.py` → `p29/build29.py` → `p28/apply28.py` (v41.js + v41g.js).
- Görseller kopyalanmaz: Steam mağazasından ve Wikipedia'dan canlı yüklenir. Ek görüntüler `OYUN29.views` içinde tam adrestir; `loadView` bunları açar.
- `w.ti=1`: görüntüde oyunun adı yazıyor; "Bu hangi oyun?" görselle sorulmaz.
- `also(x)` (build29): bir oyunun girebileceği diğer gruplar. Bunlar hiçbir zaman yanlış şık olmaz (motorda `D29.also`).
- "Kim?" yalnız kişi olarak tanınan tasarımcılarda (`P:`) ve düzey 1-4'te; stüdyolar (`S:`) sorulmaz.
- On yıl soruları: yüzyıl/çağ şıkkı verilmez. Film, animasyon ve oyunlarda yılın önündeki "yaklaşık" kaldırıldı.
- Plandan sapma: "Galeri ve müze için yapılan oyunlar" kümesi görsel bulunamadığı için yedekteki "Siyah beyaz" kümesiyle değişti. Yerli halklar kümesine Tchia, Two Falls, Hill Agency eklendi.
- Görseli/kaynağı bulunamadığı için dışarıda kalanlar: Sept 12th, Unmanned, Mainichi, Farsh, Huni Kuin, When Rivers Were Trails, The Night Journey, Velvet-Strike, Untitled Game, Waco Resurrection, Between, Noby Noby Boy, Johann Sebastian Joust, The Great Adventure of Material World, SHE KEEPS ME DAMN ALIVE, Vietnam Romance, Canto IX Apartment.
- Test: 20 küme, 3 düzey, 0 hata; görsel tekrar oranı %4,0 (60 tur).
- Steam bir görüntüyü silerse uygulama o soruyu gizler; adres `steam*.txt` içinde yenilenir.
