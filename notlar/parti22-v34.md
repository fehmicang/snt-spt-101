# SNT-SPT 101 — Parti 22 (v34): animasyon, performans, enstalasyon, yeni medya

Taban v33 (GitHub f10b29b). Banka 9237 → **9840** (+603, `o-` öneki). Katalog 2675 → 2877 eser (+202), 1344 → 1484 kişi (+140). Kümeler 192 → **213** (+21).

## Dal → küme (v33 → v34)
animasyon 9 → 15 · performans 9 → 14 · enstalasyon 10 → 15 · yeni medya 10 → 15. Değişmeyen: mimarlık 30, heykel 27, resim 24, tasarım 22, fotoğraf 20, sinema 16, baskı 15.

## Yeni kümeler
- Animasyon (ak-): upa, ren (eski anupa / anren grupları), ind (anindie), tv (antv), asia (anasia: Çin, Kore, Hindistan), sud (ansouth: Latin Amerika, Afrika).
- Performans (pk-): cir (sirk, sihir), bal (klasik bale), the (modern tiyatro), opr (opera sahnesi), soc (balo ve sokak dansları).
- Enstalasyon (ik-): tot (enstalasyondan önce), env (okulsuz sanatçılar), eco (doğa ve iklim), obj (biriktirme), mon (dev mekân siparişleri).
- Yeni medya (nk-): aut (otomatlar), lab (bilgisayar grafiği), tel (televizyon ve video), sky (gök gösterileri), scr (kent ve sahne ekranları).

## Sorular
o-01 hangi grup 247 · o-02 kimin 107 · o-03 teknik 95 · o-04 hangisi değil 37 · o-05 eşleştirme 18 · o-06 sıralama 20 · o-07 el yazısı 63 (21 beş ipuçlu) · o-08 hangi ülke 16.

## Kurulum (araclar/p22)
`python3 mkgen.py` → `python3 gen22.py` → `python3 apply22.py`. Test: `python3 ../ev.py <index.html tam yolu> t34.js`.
- ev.py artık görselleri 1 piksellik sahte görselle doldurur; görsel yüklenmezse uygulama soruyu gizler. t34 her 25 soruda bir bekler (yoksa bellek dolar).
- Offline testte 6 soru "noexp" verir: görseli Wikipedia'dan gelen eski eserler (wk), ağ olunca çalışır.
- works22 dosya alanı `tm:movie/ID:YOL.jpg` ya da `tm:tv/ID:YOL.jpg` = TMDB karesi. TMDB sayfaları Chrome sekmesinden okunur, API anahtarı gerekmez.
- q- öneki dolu; boş önekler: a, b, d, e, f, g, i, l, p, s, t.

## Eksikler / sonraki
- Eser notları ve tarihler model bilgisinden yazıldı, kaynakla tek tek denetlenmedi.
- Türk animasyonu ve animasyon teknikleri/aygıtları kümesi yok (serbest görsel az).
- Müzik, edebiyat, çizgi roman ve oyun boş. 9 eski kümenin kayıtlı küçük resmi yok.
