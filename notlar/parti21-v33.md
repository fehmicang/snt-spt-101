# SNT-SPT 101 — Parti 21 (v33): küme dengesi (performans, enstalasyon, yeni medya, fotoğraf)

Taban v32 (GitHub 5195aa5). Banka 8764 → **9237** (+473, `n-` öneki). Katalog 2494 → 2675 eser (+181), 1227 → 1344 kişi (+117). Kümeler 172 → **192** (+20).
Karar (Fehmican): boş dal açma, önce var olan kümeleri homojen hale getir.

## Dal → küme (v32 → v33)
performans 2 → 9 · enstalasyon 6 → 10 · yeni medya 5 → 10 · fotoğraf 16 → 20. Değişmeyen: mimarlık 30, heykel 27, resim 24, tasarım 22, sinema 16, baskı 15, animasyon 9.

## Yeni kümeler
- Performans (pk-): avant (avangard sahne), dance (modern dansın doğuşu), asia (Asya sahne gelenekleri), mask (maske, geçit, tören), tr (Türkiye), post (savaş sonrası dans), pub (kamusal alan).
- Enstalasyon (ik-): thr (iplik, kumaş), mem (anıt), per (algı), pub (kamusal pop).
- Yeni medya (nk-): opt (sinema öncesi optik), kin (kinetik), syn (elektronik çalgılar), snd (ses enstalasyonu), vr (VR/AR öncüleri).
- Fotoğraf (fk-): chr (kronofotoğraf), str (saf fotoğraf, eski f-straight grubu), afr (Afrika stüdyoları), war (savaş).
- Piktoryalizm grubuna 7 eser, Çin çağdaş sanatı grubuna 2 eser eklendi.

## Sorular
n-01 hangi grup 203 · n-02 kimin 101 · n-03 araç/malzeme/teknik 55 · n-04 hangisi değil 17 · n-05 eşleştirme 20 · n-06 sıralama 17 · n-07 el yazısı 48 (20 beş ipuçlu) · n-08 hangi ülke 12.
Dosyalar: sahne 155, yenimedya 115, fotograf 104, genel (enstalasyon) 99.

## Kurulum (araclar/p21)
`python3 mkgen.py` → `python3 gen21.py` → `python3 apply21.py`. Test: `python3 ../ev.py <index.html tam yolu> t33.js` (473 soru × 3 dil, 20 küme × 3 seviye × 3 dil, hata 0).

## Motor
- learn33.js: dört dal için tek kontrol sorusu motoru (kim, araç, nerede, ne zaman, hangisi değil).
- `w.nd=1`: yaşayan geleneklerde yıl fotoğrafın yılıdır; tarih ve sıralama sorusu üretilmez.
- Enstalasyon eserleri w.m 'concept', performans 'performance': Detay moduna girmez.

## Eksikler / sonraki
- Eser notları ve tarihler model bilgisinden yazıldı, kaynakla tek tek denetlenmedi.
- En az kümeli dal artık animasyon ve performans (9'ar). Müzik, edebiyat, çizgi roman ve oyun boş.
- Kayıtlı küçük resmi olmayan 9 eski küme aynı.
