# SNT-SPT 101 — v35: arayüz ve konuya bağlı oyunlar

Taban v34 (e6a9594). Soru bankası aynı; yalnızca `index.html` değişti (araclar/v35/ux35.js, boot öncesine eklenir).

## Konu → oyun
- Seçilen konu `S.scope`ta durur. Oyun anahtarı `mod@konu` (ör. `detail@cubism`): detail, zoom, visual, imgmix. Karışık doğrudan konuyu başlatır.
- Detay/aşamalı açılımda yanlış şıklar da aynı konudan gelir. Akım seçiliyken "hangi akım?" sorulmaz.
- En az 4 uygun eser yoksa kart kapalı görünür ("Bu konuda uygun eser yok").
- Aynı turda tekrar gelen soru `~2` ekli taze kopyadır (cevaplar id ile saklanır).
- "Sanatçıyla tanış" kartı, sorusunu review kuyruğuna koyar: kart reddedilirse sorusu da çıkarılır.

## Görünüm
- Ana menü: ayarlar üstte, 6 renkli oyun kartı, konu sekmeleri (dönem = zaman şeridi, bölge ve alan = bloklar, akım = bölüm renkli etiketler), altta konu çubuğu.
- Renkler: BRC (dallar), SECC (akım bölümleri), PERC (dönemler), REGC (bölgeler), MC (oyunlar).
- Kümeler: her dalın kendi rengi, 24 px başlık, 17 px kart başlığı, üstte dal atlama çubuğu.

## Test
`python3 apply35.py`, sonra `python3 ../ev.py <index.html> t35.js`. ev.py/shot.py artık 1200×900 sahte görsel kullanır (1 piksel, eseri "çok küçük" diye işaretletiyordu).

## Detay için eseri az olan akımlar (sonraki partiler)
Bauhaus, De Stijl, Dada, Konstrüktivizm, Harlem, Sosyalist Gerçekçilik, Art Brut, CoBrA, Gutai, Fluxus, Fotogerçekçilik, Mono-ha, Dansaekhwa, D Grubu, Yeniler, 1914 Kuşağı, Türkiye çağdaş, Selçuklu ve Osmanlı dönemleri.

## v35b
x-68-25, x-68-29, x-68-32: yinelenen şık "İtalyan Yeni Gerçekçiliği" ile değişti. 24 eski sorunun İngilizcesi yok; v35c bunları İngilizce modda gizler.
