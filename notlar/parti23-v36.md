# SNT-SPT 101 — Parti 23 (v36): eseri az olan akımlar ve dönemler

Taban v35c (GitHub fff109a). Banka 9840 → **10275** (+435, `p-` öneki, hepsi data/sorular-resim.js). Katalog 2877 → 3012 eser (+135), 1484 → 1527 kişi (+43). Kümeler 213 → **228** (+15, `rk-`).

## Yeni kümeler (var olan akım/dönem gruplarına bağlı, yeni grup yok)
Bauhaus, De Stijl, Dada, Rus Konstrüktivizmi, Süprematizm, Harlem Rönesansı, Sosyalist Gerçekçilik, Art Brut, 1914 Kuşağı, Klasik Osmanlı, Lale Devri ve Osmanlı Barok'u, Anadolu Selçuklu (dal: heykel), Timurlu, Safevi, Babür.

## Detay'a uygun eser (önce → sonra)
Bauhaus 2→12 · De Stijl 2→9 · Dada 1→13 · Konstrüktivizm 1→10 · Süprematizm 4→12 · Harlem 1→12 · Sosyalist Gerçekçilik 2→9 · Art Brut 0→11 · 1914 Kuşağı 2→12 · Klasik Osmanlı 0→7 · Lale Devri 7→11 · Selçuklu 0→9 · Timurlu 1→9 · Safevi 2→9 · Babür 4→13.
61 sanatçıya HINT metni yazıldı (Malevich, Mondrian, Behzad, Levni… dahil); aşamalı açılım artık bu akımlarda sanatçıyı da sorabilir.

## Sorular
p-01 hangi akım/dönem 172 · p-02 kimin 107 · p-03 teknik 42 · p-04 hangisi değil 30 · p-05 eşleştirme 10 · p-06 sıralama 14 · p-07 el yazısı 60 (15 beş ipuçlu).

## Kurulum (araclar/p23)
`python3 mkgen.py` → `python3 gen23.py` → `python3 apply23.py`. Test: `python3 ../ev.py <index.html tam yolu> t36.js`, `cnt.js` (akım başına Detay sayısı), `../v35/t35.js`.
- MV23: dalı resim/heykel olan ama fikir slaytlı küme motorunu kullanan kümeler (isPM'e eklendi).
- Offline testte 27 soru "noexp" verir: görseli Wikipedia'dan gelen eski eserler.
- Chrome yoksa Commons görselleri bulut tarayıcıyla denetlenir: `Special:ExpandTemplates&useskin=apioutput&wpInput=<gallery>…` sayfası ızgara gösterir; bir sayfada en çok 12 görsel, arada 25 sn (yoksa 429).

## Eksikler / sonraki
- Açılamayanlar: CoBrA, Gutai, Mono-ha, Dansaekhwa, Fotogerçekçilik, D Grubu, Yeniler, Türkiye çağdaş, Fluxus. Eserler telifli; Commons'ta yeterli serbest görsel yok. Seçenek: Wikipedia'daki adil kullanım görselleri.
- 135 yeni görselin hepsi ızgarada gözle denetlendi (iki yanlış dosya düzeltildi).
- Eser notları ve tarihler model bilgisinden yazıldı, kaynakla tek tek denetlenmedi.
- Resim dalı 38 kümeye çıktı (dengesizlik); müzik, edebiyat, çizgi roman, oyun boş.
- Boş soru önekleri: a, b, d, e, f, g, i, l, s, t.
