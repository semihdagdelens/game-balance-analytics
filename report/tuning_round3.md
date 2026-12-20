# Ayar denemesi, 3. tur

Seed 110000–114999, biriktiren bot, her ayar 5.000 maç. **temel** = Muz Orta'nın Kafacı şutu 1,3 + Kesici ve Kafacı Kule hız 1,6, bedel 3. Diğer denemeler temele tek bir değişiklik ekler. Fark sütunları eşli, ± %95 hata payı tek kart için.

| Ad | Temele eklenen | Etkilediği kart |
|---|---|---|
| muz_kafa | kafa erişimi (headerReach) 2,2 → 1,7 | Muz Orta |
| muz_bedel | Muz Orta bedeli 5 → 6 | Muz Orta |
| cift_kosu | girişte kontra koşusu (counterRushSeconds) 6 → 3 sn | Çift Kanat |
| cift_bedel | Çift Kanat bedeli 4 → 5 | Çift Kanat |
| gozluklu | pas kesme mesafesi (interceptReach) 2,1 → 1,6 | Gözlüklü Avcı |

Üç kural değeri de oyun kodunda sadece ilgili kartın yeteneğinde kullanılıyor.

## Kesici ve Kafacı Kule birlikte (muz referansına göre)

- **muz:** `23877849c375+MuzKafaci.shot=1.3`
- **temel:** `23877849c375+MuzKafaci.shot=1.3,Kesici.speed=1.6,Kesici.cost=3,Kule.speed=1.6,Kule.cost=3`

| Kazanma oranı % (kontrol) ve kontrole göre eşli fark (puan) | muz | temel |
|---|--:|--:|
| Muz Orta (5) | 61.7 ± 1.9 | -1.3 ± 2.3 |
| Çift Kanat (4) | 59.5 ± 1.9 | -0.3 ± 2.3 |
| Gözlüklü Avcı (3) | 58.8 ± 2.0 | +0.1 ± 2.4 |
| Gençler (3) | 55.5 ± 2.0 | +0.7 ± 2.3 |
| Tiki-Taka (4) | 54.4 ± 2.0 | -1.2 ± 2.4 |
| Kanat (3) | 52.9 ± 2.0 | -0.8 ± 2.3 |
| Bek (2) | 50.1 ± 2.0 | -0.4 ± 2.3 |
| Golcü (4) | 48.9 ± 2.0 | -1.1 ± 2.4 |
| Orta Saha (3) | 48.7 ± 2.0 | -0.4 ± 2.4 |
| Altın Afro (4) | 48.3 ± 2.0 | -3.4 ± 2.4 |
| Düdük (2) | 48.1 ± 1.9 | -0.6 ± 2.3 |
| Falsocu (4) | 47.7 ± 2.0 | -2.4 ± 2.4 |
| Stoper (3) | 47.1 ± 2.0 | -2.7 ± 2.3 |
| Fırtına (3) | 46.5 ± 2.0 | -0.5 ± 2.4 |
| Akrobat (4) | 45.6 ± 2.0 | -0.9 ± 2.4 |
| Baraj (3) | 45.3 ± 2.0 | +0.5 ± 2.4 |
| Kafacı Kule (4) | 41.1 ± 1.9 | +7.4 ± 2.4 |
| Kesici (4) | 40.1 ± 1.9 | +7.1 ± 2.5 |
| **En zayıf – en güçlü (ham oran)** | 40.1 – 61.7 | 44.4 – 60.4 |
| **Şans payı çıkarılmış std. sapma** | 5.9 | 5.3 |

| Maçın sağlığı | muz | temel |
|---|--:|--:|
| Maç | 5000 | 5000 |
| Yarım kalan / hatalı | 0 | 0 |
| Maç başı gol | 3.95 ± 0.02 | 3.96 ± 0.02 |
| Süre (sn) | 82.7 ± 0.7 | 81.9 ± 0.7 |
| Beraberlik | %0.2 ± 0.1 | %0.2 ± 0.1 |
| Uzatma | %6.3 ± 0.7 | %5.4 ± 0.6 |
| A tarafının puanı | %51.2 ± 1.4 | %51.1 ± 1.4 |


## Tek değişiklikler (temele göre)

- **temel:** `23877849c375+MuzKafaci.shot=1.3,Kesici.speed=1.6,Kesici.cost=3,Kule.speed=1.6,Kule.cost=3`
- **muz_kafa:** `23877849c375+MuzKafaci.shot=1.3,Kesici.speed=1.6,Kesici.cost=3,Kule.speed=1.6,Kule.cost=3,Rules.headerReach=1.7`
- **muz_bedel:** `23877849c375+MuzKafaci.shot=1.3,Kesici.speed=1.6,Kesici.cost=3,Kule.speed=1.6,Kule.cost=3,MuzOrta.cost=6`
- **cift_kosu:** `23877849c375+MuzKafaci.shot=1.3,Kesici.speed=1.6,Kesici.cost=3,Kule.speed=1.6,Kule.cost=3,Rules.counterRushSeconds=3`
- **cift_bedel:** `23877849c375+MuzKafaci.shot=1.3,Kesici.speed=1.6,Kesici.cost=3,Kule.speed=1.6,Kule.cost=3,CiftKanat.cost=5`
- **gozluklu:** `23877849c375+MuzKafaci.shot=1.3,Kesici.speed=1.6,Kesici.cost=3,Kule.speed=1.6,Kule.cost=3,Rules.interceptReach=1.6`

| Kazanma oranı % (kontrol) ve kontrole göre eşli fark (puan) | temel | muz_kafa | muz_bedel | cift_kosu | cift_bedel | gozluklu |
|---|--:|--:|--:|--:|--:|--:|
| Muz Orta (5) | 60.4 ± 1.9 | -0.2 ± 0.8 | -3.0 ± 2.5 | +1.3 ± 1.7 | +0.9 ± 2.0 | +1.2 ± 1.4 |
| Çift Kanat (4) | 59.2 ± 1.9 | +0.2 ± 0.8 | +0.3 ± 2.1 | -0.0 ± 2.0 | -4.1 ± 2.4 | +0.8 ± 1.4 |
| Gözlüklü Avcı (3) | 58.9 ± 2.0 | -0.2 ± 0.8 | -0.5 ± 2.1 | -0.4 ± 1.8 | -0.3 ± 2.1 | -4.8 ± 1.6 |
| Gençler (3) | 56.1 ± 2.0 | +0.5 ± 0.7 | -1.8 ± 2.1 | -1.8 ± 1.7 | -1.2 ± 2.1 | +1.1 ± 1.3 |
| Tiki-Taka (4) | 53.2 ± 2.0 | -0.2 ± 0.7 | +1.2 ± 2.1 | -0.2 ± 1.7 | +2.0 ± 2.1 | +0.9 ± 1.4 |
| Kanat (3) | 52.1 ± 2.0 | -0.3 ± 0.7 | -1.5 ± 2.0 | -0.2 ± 1.7 | -2.3 ± 2.1 | -0.8 ± 1.4 |
| Bek (2) | 49.7 ± 2.0 | -0.5 ± 0.7 | +0.0 ± 2.0 | -0.7 ± 1.7 | -0.2 ± 2.0 | +1.0 ± 1.4 |
| Kafacı Kule (4) | 48.5 ± 2.0 | -0.4 ± 0.7 | -0.8 ± 2.0 | +0.6 ± 1.7 | -0.8 ± 2.1 | -0.3 ± 1.4 |
| Orta Saha (3) | 48.3 ± 2.0 | -0.3 ± 0.7 | -0.5 ± 2.1 | +1.1 ± 1.7 | +1.3 ± 2.0 | +0.3 ± 1.4 |
| Golcü (4) | 47.8 ± 2.0 | -0.2 ± 0.7 | +0.5 ± 2.1 | +1.5 ± 1.7 | -0.4 ± 2.0 | -0.9 ± 1.4 |
| Düdük (2) | 47.5 ± 1.9 | +0.7 ± 0.7 | +1.2 ± 2.1 | +0.6 ± 1.7 | +0.4 ± 2.0 | -0.6 ± 1.4 |
| Kesici (4) | 47.2 ± 2.0 | -0.0 ± 0.8 | +0.2 ± 2.1 | -1.0 ± 1.7 | +0.0 ± 2.1 | +0.9 ± 1.4 |
| Fırtına (3) | 46.0 ± 2.0 | +0.3 ± 0.7 | +1.9 ± 2.1 | -0.3 ± 1.7 | +1.7 ± 2.0 | -0.1 ± 1.4 |
| Baraj (3) | 45.8 ± 2.0 | +0.4 ± 0.7 | +1.7 ± 2.1 | +1.0 ± 1.8 | +1.1 ± 2.1 | +0.4 ± 1.4 |
| Falsocu (4) | 45.3 ± 2.0 | -0.8 ± 0.8 | +0.5 ± 2.1 | -0.5 ± 1.7 | +0.3 ± 2.0 | +0.4 ± 1.4 |
| Altın Afro (4) | 44.8 ± 2.0 | +0.3 ± 0.8 | +0.2 ± 2.1 | +0.0 ± 1.7 | +1.0 ± 2.1 | -0.6 ± 1.4 |
| Akrobat (4) | 44.7 ± 2.0 | +0.5 ± 0.7 | +0.6 ± 2.1 | -0.7 ± 1.8 | +0.1 ± 2.1 | +0.1 ± 1.4 |
| Stoper (3) | 44.4 ± 2.0 | +0.2 ± 0.7 | +0.0 ± 2.1 | -0.2 ± 1.7 | +0.4 ± 2.0 | +0.8 ± 1.4 |
| **En zayıf – en güçlü (ham oran)** | 44.4 – 60.4 | 44.5 – 60.2 | 44.4 – 59.4 | 43.9 – 61.7 | 44.7 – 61.4 | 44.2 – 61.6 |
| **Şans payı çıkarılmış std. sapma** | 5.3 | 5.2 | 4.6 | 5.3 | 4.8 | 5.2 |

| Maçın sağlığı | temel | muz_kafa | muz_bedel | cift_kosu | cift_bedel | gozluklu |
|---|--:|--:|--:|--:|--:|--:|
| Maç | 5000 | 5000 | 5000 | 5000 | 5000 | 5000 |
| Yarım kalan / hatalı | 0 | 0 | 0 | 0 | 0 | 0 |
| Maç başı gol | 3.96 ± 0.02 | 3.96 ± 0.02 | 3.95 ± 0.02 | 3.95 ± 0.02 | 3.97 ± 0.02 | 3.97 ± 0.02 |
| Süre (sn) | 81.9 ± 0.7 | 81.9 ± 0.7 | 81.9 ± 0.7 | 82.0 ± 0.7 | 82.4 ± 0.7 | 81.7 ± 0.7 |
| Beraberlik | %0.2 ± 0.1 | %0.2 ± 0.1 | %0.2 ± 0.1 | %0.2 ± 0.1 | %0.2 ± 0.1 | %0.2 ± 0.1 |
| Uzatma | %5.4 ± 0.6 | %5.4 ± 0.6 | %6.0 ± 0.7 | %6.0 ± 0.7 | %5.7 ± 0.6 | %5.4 ± 0.6 |
| A tarafının puanı | %51.1 ± 1.4 | %51.4 ± 1.4 | %50.3 ± 1.4 | %50.1 ± 1.4 | %50.5 ± 1.4 | %50.7 ± 1.4 |


## Okuma
- **Kesici ve Kafacı Kule** birlikte değişince de 2. turdaki gibi +7 puan aldı: ~%47 ve ~%48.
- **Yetenek ayarları işe yaramadı:** kafa erişimi Muz Orta'yı (−0,2 ± 0,8), kontra koşusu Çift Kanat'ı (+0,0 ± 2,0) oynatmadı. Bu iki kartın gücü yeteneklerinden değil, büyük ihtimalle **bir kartla iki oyuncu** gelmesinden.
- **Bedel işe yarıyor:** Muz Orta 6 ile −3,0 ± 2,5 (→ ~%57), Çift Kanat 5 ile −4,1 ± 2,4 (→ ~%55).
- **Gözlüklü Avcı:** pas kesme mesafesi 1,6 ile −4,8 ± 1,6 (→ ~%54).
- Maç başı gol, süre, beraberlik ve uzatma değişmedi.
