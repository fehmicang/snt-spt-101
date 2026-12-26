# SNT-SPT 101 — Parti 20 (v32): Avrupa dışı mimarlık

Taban v31 (GitHub 2c0b62f). Banka 8258 → **8764** (+506, `j-` öneki, data/sorular-mimari.js sonuna eklendi). Katalog 2316 → 2494 eser (+178), 1188 → 1227 kişi (+39 mimar). Gruplar +18 (k:'smov', art:'architecture'). Kümeler 154 → **172**; mimarlık 12 → 30.

## Kurulum (araclar/p20)
`python3 mkgen.py` (gen19.py'den gen20.py üretir) → `python3 gen20.py` → `python3 apply20.py`. Taban dosyalar `git show 2c0b62f:…` ile okunur. Test: `python3 ../ev.py <index.html tam yolu> t32.js` (506 soru × 3 dil, 18 küme × 3 seviye × 3 dil, hata yok).
Metinler: works20.txt (eser, not, yer@ülke), retag20.txt (kümelere eklenen 38 eski yapı), cul20.txt (anonim yapıların kültür adı), countries20.txt, people20.txt, clusters20.txt, qhand20.txt; near20.json, tech20.json (19 yapım yöntemi).

## Kümeler (ay-)
egy (Mısır ve Nubya), mes (Mezopotamya, Pers, Nebati), isl (Şam'dan Endülüs'e), sel (Selçuklu ve Beylikler), irn (İran ve Orta Asya), ind (Hindistan stupa ve tapınak), mug (sultanlık, Babür, Racput), sea (Güneydoğu Asya), chn (Çin ve Tibet), jpk (Japonya ve Kore), mso (Mezoamerika), and (And Dağları), afr (Sahra altı Afrika), ver (mimarsız mimarlık), lam (İspanyolca konuşulan Amerika, modern), sam (Güney Asya, modern), waf (Afrika ve Batı Asya, modern), eam (Doğu ve Güneydoğu Asya, çağdaş).

## Sorular
j-01 hangi gelenek/dönem 216 · j-02 kim tasarladı 48 · j-03 hangi yapım yöntemi 55 · j-04 hangisi değil 36 · j-05 yer ya da mimar eşleştirme 18 · j-06 sıralama 17 · j-07 el yazısı 55 (18 beş ipuçlu) · j-08 bugün hangi ülkede 61.

## Motor
- c.br 'architecture', eserlerde w.m 'arch'; PMB listesine ikisi de eklendi. Mimarlık için ayrı kontrol soruları (learn32.js): yöntem ya da mimar, ülke ya da yüzyıl/on yıl, hangisi değil.
- Eserlerde yeni alan: w.cc (ülke kodu). Yapım yöntemi çeldiricileri döneme göre seçilir (antik yapıda "betonarme" şıkkı çıkmaz).
- 4 eser Vikipedi görseli kullanır (wk): Burj Al Arab, Kuveyt Kuleleri, II. Hasan Camii, Katar Ulusal Müzesi.
- Kubbetüs-Sahra'da ülke sorusu bilerek yok.

## Eksikler / sonraki
- 9 eski kümede kayıtlı küçük resim yok, çalışırken Vikipedi'den yüklenir: ct-china, ct-street, sk-pre, sk-mes, sk-rom, sk-chn, sk-afr, sk-amer, dk-sov.
- Himalaya (Nepal, Bhutan), Ermeni ve Gürcü mimarlığı, Okyanusya ve Avustralya çağdaş mimarlığı eksik.
- Az kümeli dallar: performans 2, yeni medya 5, enstalasyon 6, animasyon 9. Müzik, edebiyat, çizgi roman ve oyun boş.
