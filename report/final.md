# Son doğrulama (kilitli maçlar)

Seed 200000–204999; bu maçlar ayar sırasında hiç oynatılmadı. Ölçüt ve hesap maçlar açılmadan önce yazıldı ([PROTOCOL.md](../PROTOCOL.md)). Eski ayar (kontrol) ve paket, iki botla, her biri 5.000 maç.

## Sonuç
**Ölçüt geçti.** Biriktiren botta kartlar arası fark (şans payı çıkarılmış standart sapma) **5,8 puandan 3,9 puana** indi (−1,9, %95 bootstrap aralığı −2,5 ile −1,3). En zayıf–en güçlü kart aralığı %40,1–62,9'dan %45,1–57,0'a daraldı. Maç başı gol, süre, beraberlik ve uzatma değişmedi.

Oyunun kendi botunda da fark azaldı (6,5 → 5,4, aralık −1,7 ile −0,5), ama Gençler bu botla en güçlü kart olarak kaldı. Bu botla maçlar 3,3 saniye uzadı, uzatmaya giden maç %10,9'dan %13,2'ye çıktı.

Deneme maçlarında (110000–114999) iyileşme −2,3 puandı; kilitli maçlarda −1,9. Aradaki küçük fark, ayarın deneme maçlarına bakılarak seçilmesinden beklenen iyimserlik.

## Biriktiren bot (ana ölçü)

| saving | kontrol | paket |
|---|--:|--:|
| Kartlar arası fark (şans payı çıkarılmış std. sapma, puan) | 5.8 | 3.9 |
| En zayıf – en güçlü | %40.1 – 62.9 | %45.1 – 57.0 |
| Maç | 5000 | 5000 |
| Yarım kalan / hatalı | 0 | 0 |
| Maç başı gol | 3.94 ± 0.02 | 3.96 ± 0.02 |
| Süre (sn) | 81.5 ± 0.7 | 82.0 ± 0.7 |
| Beraberlik | %0.2 ± 0.1 | %0.2 ± 0.1 |
| Uzatma | %5.5 ± 0.6 | %6.0 ± 0.7 |
| A tarafının puanı | %51.8 ± 1.4 | %50.7 ± 1.4 |

Değişim: -1.9 puan, %95 bootstrap aralığı [-2.5, -1.3] (1000 tekrar)

### Kart bazında (eşli fark)

- **kontrol:** `23877849c375`
- **paket:** `23877849c375+MuzKafaci.shot=1.3,MuzOrta.cost=6,Kesici.speed=1.6,Kesici.cost=3,Kule.speed=1.6,Kule.cost=3,CiftKanat.cost=5,Rules.interceptReach=1.6`

| Kazanma oranı % (kontrol) ve kontrole göre eşli fark (puan) | kontrol | paket |
|---|--:|--:|
| Muz Orta (5) | 62.9 ± 1.9 | -6.1 ± 2.6 |
| Çift Kanat (4) | 59.6 ± 1.9 | -2.5 ± 2.6 |
| Gözlüklü Avcı (3) | 57.7 ± 1.9 | -4.7 ± 2.6 |
| Gençler (3) | 54.0 ± 1.9 | +0.9 ± 2.5 |
| Tiki-Taka (4) | 53.3 ± 2.0 | +2.3 ± 2.6 |
| Bek (2) | 52.0 ± 2.0 | -0.2 ± 2.6 |
| Kanat (3) | 51.4 ± 2.0 | +1.2 ± 2.6 |
| Orta Saha (3) | 49.3 ± 2.0 | -1.8 ± 2.6 |
| Golcü (4) | 48.3 ± 2.0 | +0.9 ± 2.6 |
| Fırtına (3) | 48.2 ± 2.0 | -0.5 ± 2.6 |
| Düdük (2) | 47.9 ± 2.0 | +0.3 ± 2.6 |
| Altın Afro (4) | 47.7 ± 2.0 | -0.5 ± 2.6 |
| Falsocu (4) | 47.4 ± 2.0 | -2.4 ± 2.6 |
| Baraj (3) | 46.9 ± 1.9 | -1.1 ± 2.6 |
| Stoper (3) | 46.8 ± 2.0 | +0.1 ± 2.6 |
| Akrobat (4) | 45.5 ± 2.0 | +0.8 ± 2.6 |
| Kesici (4) | 40.9 ± 1.9 | +6.7 ± 2.6 |
| Kafacı Kule (4) | 40.1 ± 1.9 | +6.7 ± 2.6 |
| **En zayıf – en güçlü (ham oran)** | 40.1 – 62.9 | 45.1 – 57.0 |
| **Şans payı çıkarılmış std. sapma** | 5.8 | 3.9 |

| Maçın sağlığı | kontrol | paket |
|---|--:|--:|
| Maç | 5000 | 5000 |
| Yarım kalan / hatalı | 0 | 0 |
| Maç başı gol | 3.94 ± 0.02 | 3.96 ± 0.02 |
| Süre (sn) | 81.5 ± 0.7 | 82.0 ± 0.7 |
| Beraberlik | %0.2 ± 0.1 | %0.2 ± 0.1 |
| Uzatma | %5.5 ± 0.6 | %6.0 ± 0.7 |
| A tarafının puanı | %51.8 ± 1.4 | %50.7 ± 1.4 |


## Oyunun kendi botu

| random | kontrol | paket |
|---|--:|--:|
| Kartlar arası fark (şans payı çıkarılmış std. sapma, puan) | 6.5 | 5.4 |
| En zayıf – en güçlü | %41.3 – 61.7 | %42.3 – 62.9 |
| Maç | 5000 | 5000 |
| Yarım kalan / hatalı | 0 | 0 |
| Maç başı gol | 3.83 ± 0.03 | 3.76 ± 0.03 |
| Süre (sn) | 91.9 ± 0.8 | 95.2 ± 0.8 |
| Beraberlik | %0.3 ± 0.2 | %0.4 ± 0.2 |
| Uzatma | %10.9 ± 0.9 | %13.2 ± 0.9 |
| A tarafının puanı | %51.6 ± 1.4 | %50.5 ± 1.4 |

Değişim: -1.1 puan, %95 bootstrap aralığı [-1.7, -0.5] (1000 tekrar)

### Kart bazında (eşli fark)

- **kontrol:** `23877849c375`
- **paket:** `23877849c375+MuzKafaci.shot=1.3,MuzOrta.cost=6,Kesici.speed=1.6,Kesici.cost=3,Kule.speed=1.6,Kule.cost=3,CiftKanat.cost=5,Rules.interceptReach=1.6`

| Kazanma oranı % (kontrol) ve kontrole göre eşli fark (puan) | kontrol | paket |
|---|--:|--:|
| Gençler (3) | 61.7 ± 1.9 | +1.2 ± 2.5 |
| Gözlüklü Avcı (3) | 61.6 ± 1.9 | -4.1 ± 2.5 |
| Çift Kanat (4) | 60.3 ± 1.9 | -9.1 ± 2.6 |
| Bek (2) | 54.2 ± 2.0 | +1.2 ± 2.5 |
| Muz Orta (5) | 53.1 ± 2.0 | -1.8 ± 2.6 |
| Tiki-Taka (4) | 53.1 ± 2.0 | -0.1 ± 2.6 |
| Kanat (3) | 53.0 ± 2.0 | +3.9 ± 2.6 |
| Golcü (4) | 51.1 ± 2.0 | -0.6 ± 2.5 |
| Orta Saha (3) | 49.7 ± 2.0 | -1.7 ± 2.5 |
| Altın Afro (4) | 47.8 ± 2.0 | +0.1 ± 2.5 |
| Falsocu (4) | 47.1 ± 2.0 | -0.5 ± 2.6 |
| Akrobat (4) | 46.5 ± 2.0 | +0.4 ± 2.6 |
| Düdük (2) | 46.3 ± 2.0 | +0.3 ± 2.6 |
| Fırtına (3) | 44.1 ± 1.9 | -0.4 ± 2.5 |
| Baraj (3) | 44.0 ± 1.9 | -1.7 ± 2.5 |
| Stoper (3) | 43.3 ± 2.0 | +0.0 ± 2.5 |
| Kesici (4) | 41.4 ± 1.9 | +4.9 ± 2.5 |
| Kafacı Kule (4) | 41.3 ± 1.9 | +8.1 ± 2.6 |
| **En zayıf – en güçlü (ham oran)** | 41.3 – 61.7 | 42.3 – 62.9 |
| **Şans payı çıkarılmış std. sapma** | 6.5 | 5.4 |

| Maçın sağlığı | kontrol | paket |
|---|--:|--:|
| Maç | 5000 | 5000 |
| Yarım kalan / hatalı | 0 | 0 |
| Maç başı gol | 3.83 ± 0.03 | 3.76 ± 0.03 |
| Süre (sn) | 91.9 ± 0.8 | 95.2 ± 0.8 |
| Beraberlik | %0.3 ± 0.2 | %0.4 ± 0.2 |
| Uzatma | %10.9 ± 0.9 | %13.2 ± 0.9 |
| A tarafının puanı | %51.6 ± 1.4 | %50.5 ± 1.4 |

