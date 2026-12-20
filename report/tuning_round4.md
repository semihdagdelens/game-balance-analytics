# Paket denemesi (4. tur)

Seed 110000–114999, her ayar 5.000 maç. Paket, 2. ve 3. turda tek tek denenen değişikliklerin hepsini birlikte uygular:

| Kart | Değişiklik |
|---|---|
| Kesici | hız 1,2 → 1,6, bedel 4 → 3 |
| Kafacı Kule | hız 1,25 → 1,6, bedel 4 → 3 |
| Muz Orta | Kafacı şutu 1,5 → 1,3, bedel 5 → 6 |
| Çift Kanat | bedel 4 → 5 |
| Gözlüklü Avcı | pas kesme mesafesi (interceptReach) 2,1 → 1,6 |

Fark sütunları eşli (aynı seed ve desteler), ± %95 hata payı tek kart için.

## Biriktiren bot (ana ölçü)

- **kontrol:** `23877849c375`
- **paket:** `23877849c375+MuzKafaci.shot=1.3,MuzOrta.cost=6,Kesici.speed=1.6,Kesici.cost=3,Kule.speed=1.6,Kule.cost=3,CiftKanat.cost=5,Rules.interceptReach=1.6`

| Kazanma oranı % (kontrol) ve kontrole göre eşli fark (puan) | kontrol | paket |
|---|--:|--:|
| Muz Orta (5) | 63.2 ± 1.9 | -5.9 ± 2.6 |
| Çift Kanat (4) | 59.7 ± 1.9 | -4.7 ± 2.6 |
| Gözlüklü Avcı (3) | 57.5 ± 2.0 | -3.7 ± 2.6 |
| Gençler (3) | 55.6 ± 2.0 | +0.9 ± 2.6 |
| Tiki-Taka (4) | 54.8 ± 2.0 | +0.8 ± 2.6 |
| Kanat (3) | 52.9 ± 2.0 | -2.4 ± 2.6 |
| Bek (2) | 51.5 ± 2.0 | -0.6 ± 2.5 |
| Golcü (4) | 48.2 ± 2.0 | -0.8 ± 2.6 |
| Orta Saha (3) | 48.0 ± 2.0 | +1.6 ± 2.6 |
| Altın Afro (4) | 47.9 ± 2.0 | -3.2 ± 2.7 |
| Stoper (3) | 47.5 ± 2.0 | -0.9 ± 2.6 |
| Düdük (2) | 47.3 ± 1.9 | +1.5 ± 2.5 |
| Falsocu (4) | 47.1 ± 2.0 | -1.4 ± 2.6 |
| Fırtına (3) | 46.6 ± 2.0 | +0.0 ± 2.6 |
| Baraj (3) | 46.1 ± 2.0 | +1.7 ± 2.6 |
| Akrobat (4) | 46.0 ± 2.0 | +0.6 ± 2.6 |
| Kafacı Kule (4) | 40.4 ± 1.9 | +8.4 ± 2.6 |
| Kesici (4) | 40.0 ± 1.9 | +7.9 ± 2.6 |
| **En zayıf – en güçlü (ham oran)** | 40.0 – 63.2 | 44.7 – 57.3 |
| **Şans payı çıkarılmış std. sapma** | 6.1 | 3.8 |

| Maçın sağlığı | kontrol | paket |
|---|--:|--:|
| Maç | 5000 | 5000 |
| Yarım kalan / hatalı | 0 | 0 |
| Maç başı gol | 3.97 ± 0.02 | 3.98 ± 0.02 |
| Süre (sn) | 82.2 ± 0.7 | 81.9 ± 0.7 |
| Beraberlik | %0.2 ± 0.1 | %0.2 ± 0.1 |
| Uzatma | %6.2 ± 0.7 | %5.5 ± 0.6 |
| A tarafının puanı | %50.6 ± 1.4 | %49.9 ± 1.4 |


## Oyunun kendi botu

- **kontrol:** `23877849c375`
- **paket:** `23877849c375+MuzKafaci.shot=1.3,MuzOrta.cost=6,Kesici.speed=1.6,Kesici.cost=3,Kule.speed=1.6,Kule.cost=3,CiftKanat.cost=5,Rules.interceptReach=1.6`

| Kazanma oranı % (kontrol) ve kontrole göre eşli fark (puan) | kontrol | paket |
|---|--:|--:|
| Gözlüklü Avcı (3) | 63.4 ± 1.9 | -7.8 ± 2.6 |
| Gençler (3) | 61.9 ± 1.9 | +1.0 ± 2.5 |
| Çift Kanat (4) | 57.5 ± 1.9 | -6.1 ± 2.5 |
| Bek (2) | 54.3 ± 2.0 | +1.1 ± 2.5 |
| Muz Orta (5) | 53.7 ± 2.0 | -3.1 ± 2.5 |
| Kanat (3) | 53.7 ± 2.0 | +3.9 ± 2.5 |
| Tiki-Taka (4) | 52.7 ± 2.0 | +2.8 ± 2.6 |
| Orta Saha (3) | 50.1 ± 2.0 | -2.5 ± 2.5 |
| Golcü (4) | 48.5 ± 2.0 | +1.9 ± 2.6 |
| Falsocu (4) | 48.1 ± 2.0 | -1.6 ± 2.5 |
| Altın Afro (4) | 47.7 ± 2.0 | -2.5 ± 2.5 |
| Düdük (2) | 47.3 ± 1.9 | +0.1 ± 2.5 |
| Akrobat (4) | 46.7 ± 2.0 | +0.5 ± 2.6 |
| Kafacı Kule (4) | 43.8 ± 2.0 | +5.4 ± 2.6 |
| Baraj (3) | 43.7 ± 2.0 | -0.6 ± 2.6 |
| Stoper (3) | 43.3 ± 2.0 | -0.6 ± 2.5 |
| Fırtına (3) | 42.2 ± 2.0 | +1.2 ± 2.5 |
| Kesici (4) | 41.7 ± 1.9 | +6.6 ± 2.5 |
| **En zayıf – en güçlü (ham oran)** | 41.7 – 63.4 | 42.7 – 63.0 |
| **Şans payı çıkarılmış std. sapma** | 6.4 | 5.5 |

| Maçın sağlığı | kontrol | paket |
|---|--:|--:|
| Maç | 5000 | 5000 |
| Yarım kalan / hatalı | 0 | 0 |
| Maç başı gol | 3.81 ± 0.03 | 3.75 ± 0.03 |
| Süre (sn) | 91.2 ± 0.8 | 94.8 ± 0.8 |
| Beraberlik | %0.4 ± 0.2 | %0.4 ± 0.2 |
| Uzatma | %10.5 ± 0.8 | %12.3 ± 0.9 |
| A tarafının puanı | %51.5 ± 1.4 | %48.6 ± 1.4 |


## Okuma
- **Biriktiren bot:** en zayıf–en güçlü aralığı %40,0–63,2'den %44,7–57,3'e, şans payı çıkarılmış standart sapma 6,1'den 3,8 puana indi. Değişiklikler birlikte de tek tek olduğu gibi çalıştı.
- **Oyunun kendi botu:** sapma 6,4'ten 5,5'e indi, ama Gençler (~%63) en güçlü kart olarak kaldı. Bu bot ucuz ve çok oyunculu kartları zaten seviyor; Gençler'e bu turda dokunulmadı.
- **Maçın sağlığı:** biriktiren botta değişmedi. Oyunun botunda maçlar 3,6 saniye uzadı, uzatmaya giden maç %10,5'ten %12,3'e çıktı.
- Değerler bu maçlara bakılarak seçildiği için iyimser olabilir; kesin sonuç kilitli maçlardan gelecek.
