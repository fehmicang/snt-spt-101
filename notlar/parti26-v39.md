# v39 — Parti 26: Görsel güçlendirme (30 Aralık 2026)

**Sonuç:** 228 kümenin hepsi seviye 3 turunda 16 ve üstü farklı eser gösteriyor (v38'de 74 küme altındaydı). Tekrar eden görsel oranı %13,8 → yaklaşık %8. Tur başına ortalama 18,2 → 22,5 farklı görsel. Hata 0.

## Eklenenler
- `data/guclendirme.js`: 593 yeni eser, 187 yeni sanatçı (üç dilde kısa "kimdir, neden önemli" metni), 290 ek açı. Görseller Commons'tan canlı gelir; lisans ve yazar alanı çoğunda dolu. 8 fotoğraf eseri yalnız İngilizce Wikipedia'dan canlı gelir (fair use).
- `data/kareler.js`: 423 film ve animasyona 1303 ek kare (yalnız TMDB yolu, dosya kopyası yok, anahtar yok).
- Film karesi gelince "Bu afişteki film…" soruları "Bu film…" oldu.
- Tur, kümenin görülmemiş eseri kaldıkça ve 16 farklı esere ulaşmadan bitmez; eser yetmezse yakın dönemden "Karşılaştırma" etiketiyle tamamlanır.
- Tek sanatçılı kümede (Posada) sanatçı adı artık tekrar sayılmıyor; tur 10 soruda kesilmiyor.

## Nasıl üretilir
1. `araclar/p26/e1..e8.txt` eser satırları, `kisiler.txt`, `kulturler.txt`, `secim.json` (Commons sayfa numarası, dosya adı, yazar, lisans).
2. `python3 araclar/p26/veri.py` → `data/guclendirme.js`
3. `python3 araclar/p26/apply26.py` → `index.html` (v38 = 78aeeaa üstüne `v39.js`)
4. Ölçüm: `araclar/oyuncu/oyna.js` + `rapor.py`. Gözle bakış: `?kontrol=k:KÜME&lv=3&n=24`.

## Kontrol
- Yeni eserlerin asıl görsellerinin büyük bölümüne ve bütün film karelerine gözle bakıldı. Son eklenen birkaç onluk eser yalnız aday sayfasında küçük boyda görüldü. Sitede 6 kümenin turu gözle okundu.
- Türkçe tam ölçüm (seviye 3), Fransızca (seviye 1) ve İngilizce (seviye 5) örnek kümelerde ölçüm.

## Bilinen açıklar
- Nan Goldin'in ve Becher'lerin birer görseli gelmiyor (v38'den kalma).
- Havuzu 6–7 eser olan sinema kümeleri hedefe kare çeşidi ve karşılaştırma sorularıyla ulaşıyor.
