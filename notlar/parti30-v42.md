# Parti 30 (v42): radyo, TV ve video 1

175 iş, 15 küme (`tk-*`), 736 soru (`tv-01`..`tv-09`). Dal: "Görsel-işitsel sanatlar" > Radyo, TV, video (`m:'tvradio'`).

- Kaynak: `araclar/p30/` (w1-w3.txt işler, c1-c2.txt küme metinleri, groups30.py gruplar/komşular/teknikler/ülkeler, qhand30.txt elle yazılan 45 soru, kaynak30.txt görsel kaynakları, v42t.js motor eki, t30.js test, rep30.js tekrar ölçümü).
- Derleme: `sh araclar/p30/derle.sh` (Parti 28 → 29 → 30 → apply28 → apply30). `data/sorular-tv.js` ve `data/sorular-oyun.js` derlemeden önce silinir; yoksa build28 durur.
- Görsel adresleri: `kaynak30.txt` → `kaynak30.py <MoMA Artworks.csv>` → `gorsel30.json`. Kaynaklar: MoMA, TMDB, EAI, Wikimedia Commons, Guggenheim, LACMA, Hammer, De Pont ve birkaç galeri. Hiçbiri kopyalanmaz.
- 133 işin görseli var (230 görüntü; hepsi github.io'da yüklendi, gözle bakıldı). 42 işin görseli bulunamadı: bunlar yalnız metin sorusu olur, soruda adı geçer, küme slaytında görünmez.
- `w.ti=1`: görüntüde eserin adı yazıyor; "Bu hangi iş?" görselle sorulmaz.
- `w.pt=1`: radyo oyunu. Slaytta yazarın portresi ya da el yazması görünür; sorularda görsel gösterilmez, oyunun adı yazılır.
- "Hangi on yıl?": TV/video için 1950-2010, radyo için 1920-1970 arası şıklar.
- Ülke sorusu yalnız dört bölge kümesinde (Çin-Tayvan-Kore, Latin Amerika, Türkiye-İran-Arap dünyası, Afrika); "sanatçı hangi ülkeyle anılır?" diye sorulur.
- Eski katalogdan TV Buddha, TV Cello, Semiotics of the Kitchen ve Ever Is Over All ilgili kümelerde de görünür.

## Onaylı listeden farklar
- Pola Weiss: "Flor cósmica" yerine "Ciudad mujer ciudad" (1978), görseli bulunduğu için.
- Moataz Nasr, The Water: 2000 (LACMA). Kudzanai Chiurai, Iyeza: 2012 (RISD Museum).
- Grup adlarındaki yıllar, işlerin başlangıç yıllarına göre daraltıldı.

## Kontrol
- Test: 15 küme, 3 dil, 3 düzey, 0 hata. Görsel tekrar oranı %4,9 (60 tur).
- Bir kaynakta doğrulanamayan yıllar: Present Continuous Past(s), Roma (Plessi), State of the Art.
- Kısa eser notlarının bir bölümü müze/TMDB açıklamalarına, bir bölümü genel bilgiye dayanır; tek tek kaynak gösterilmedi.
