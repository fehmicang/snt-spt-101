# v40 — Parti 27: Dil Meydan Okuması (30 Aralık 2026)

Ana sayfada yeni kutu. 300 sanat terimi (15 konu × 20), 24 fiil × 4 biçim, eserler üzerine 18 kısa Fransızca metin (72 soru, 5 şık). Her şey TR/FR/EN; öğrenme yönü: TR→FR, EN→FR, FR→EN.

## Bölümler
- **Günün turu:** 6 yeni sözcük (önce kart), tekrarı gelenler, karışık sorular. Tekrar aralığı 0-1-3-7-16-40 gün; kuyruk 14'ü geçince 3, 30'u geçince 0 yeni sözcük.
- **Tek tek:** le/la (60 sn), dinle ve seç, görselden bul, boşluk doldur, cümle kur, fiil biçimleri, zor sözcüklerim.
- **Konular:** her konuda kartlar, 12 soruluk test, tam liste. **Metinler:** oku, dinle, 4 soru; cevaptan sonra kanıt cümlesi metinde işaretlenir, sorunun çevirisi ve açıklama çıkar.
- Yanlış yapılan sözcük turun sonunda başka bir soru türüyle bir kez döner.
- le/la cevabında sonek ipucu (-ure, -age…); istisna ve ipucu vermeyen sözcükler ayrı söylenir.

## Dosyalar (araclar/p27)
- `t1..t4.txt`: `fr|cins|en|tr|seviye|fr tanım|fr örnek|tr|en`. `fiil.txt`, `m1..m3.txt` (metinler, doğru şık hep ilk; uygulama karıştırır), `gorsel.txt`: `terim|Commons sayfa no|görsel sorusunun 3 yanlış şıkkı` (boşsa yalnız kartta).
- `python3 araclar/p27/veri.py` (denetler, hata varsa durur) → `data/sozluk.js`; `python3 araclar/p27/apply27.py` → `index.html` (9e239dc üstüne `v40.js`).
- `python3 araclar/p27/test27.py /tmp`: 3 dil × 3 yön, bütün türler, 45 günlük benzetim.
- Yeni terim eklemek: ilgili t dosyasına satır; örnekte terim tam bir kez ve yalın biçimde geçmeli. Eş anlamlılar `v40.js` içinde `DLSYN` listesine.
- Kısa yol: `?dil`, `?dil=tur`, `?dil=metin-0`.

## Sınırlar
- Ses cihazın kendi sesidir (tarayıcı konuşma motoru); Fransızca ses yoksa dinleme soruları kapanır.
- Cümle kurmada yalnız örnekteki sıra doğru sayılır.
- İlerleme cihazda saklanır (S.dil).
