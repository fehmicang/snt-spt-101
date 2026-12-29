# SNT-SPT 101 — Parti 24 (v37): tekrar, görsel havuzu ve kalite kontrolü

Taban v36 (77c265f). Soru bankası aynı (10275); değişen: soru seçimi, görsel havuzu, kontrol araçları.

## Ölçüm (otomatik oyuncu, 228 küme, orta seviye)
Aynı turda tekrar eden görsel: v36 %52 → v37 yaklaşık %13. Arka arkaya aynı görsel: 0. Küme içinde "hangi akım/dönem?" sorusu: 0.

## Kurallar (araclar/p24/v37.js)
- "Yönetmen" (organize): her soru için birkaç aday üretir, turdaki geçmişe göre en az tekrar edeni sorar (cost37). Görülmemiş eser varken görülen eser gelmez.
- Küme içinde akım/dönem/gelenek adı soran sorular yasak (isCat). Şehir kümelerinde "hangi şehirde?" de yasak.
- Şıklar önce kümenin kendi sanatçı ve eserlerinden, sonra aynı alanda en yakın yıllardan (opts37).
- Komşu eser ("Karşılaştırma" etiketi) en çok üç soruda bir.
- Küme tükenince tur sonuç ekranıyla biter; aynı görseller dönmez.
- Isınmada dönem sorusu yok: kim / nerede / ne zaman / hangisi.

## Görsel havuzu
- data/havuz.js: 1791 eser, 240 sanatçı (National Gallery of Art 1314, Cleveland 477; hepsi serbest). Kaynak CSV'ler GitHub'da; Cleveland ve Met LFS → media.githubusercontent.com. Üretim: havuz.py (girdi m.json, eslestir.py ile). Başlıklar özgün dilde olduğu için "Bu eser hangisi?" ve sıralamada kullanılmaz.
- data/acilar.js: 475 eser için 1110 ek açı (Commons sayfa numarası; adres gösterilirken API'den çözülür). acilar*.txt ham liste, acilar_red.txt gözle elenenler ("ad#13" = 1. ve 3. açı).
- data/sokak.js: 18 sokak sanatı eseri + 4 yeni sanatçı (sokak.py).
- FIX37 (v37.js): gözle bakıp değiştirilen asıl görseller; null = kullanılabilir serbest görsel yok (JR).

## Kontrol sistemi
- araclar/oyuncu/oyna.js + rapor.py: kümeleri oynar, tekrarı ölçer. 228 küme için 4 parçaya böl (~8 dk).
- denetim.html (site): ?m=sayfa&p=N asıl + ek açılar yan yana; ?m=havuz&p=N müze havuzu; ?m=ara&s=a|b Commons araması; ?m=tara ad uyumu; ?m=acilar&med=... yeni açı bul; parametresiz: Fehmican görselleri işaretleyip listeyi kopyalar.
- index.html?kontrol=k:KÜME&lv=3&n=24: bir turu soru + görsel + şıklarla yan yana dizer.
- **Kural: yeni görsel ya da soru yayınlanmadan önce bu sayfalarla GÖZLE bakılır.** Dosya adına güvenmek ek açıların yaklaşık beşte birinde yanlış ya da kötü görsel verdi.

## Sınırlar / sonraki
- Wikidata sorgu servisi yapay zekâ istemcilerini reddediyor; kullanılmıyor. The Met API'si tarayıcı sayfasından yanıt vermedi (Met kataloğunda ~670 uygun resim/heykel/fotoğraf bekliyor).
- Rijksmuseum, Smithsonian, Europeana, LoC, NYPL, Internet Archive henüz bağlı değil.
- Müze havuzundan 378 görsele gözle bakıldı, geri kalanı bakılmadı.
- Çok küçük kümeler (5–7 eser) kısa tur verir: ds-type1, ct-povera, ph-con, ar-ank, ds-ital, ck-iran, ck-sov. Sinema/animasyonda film başına birkaç TMDB karesi iyi bir sonraki adım.
