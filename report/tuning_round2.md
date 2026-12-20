# Ayar denemesi, 2. tur

Seed 110000–114999 (1. turla aynı maçlar), biriktiren bot, her ayar 5.000 maç. Her denemede **tek kart** değişti; Muz Orta'nın Kafacı şutu (1,5 → 1,3) hepsinde sabit.
Fark sütunları her maçı aynı seed ve destelerle oynanan referans maçıyla eşleştirir. ± %95 hata payı, tek kart için.

| Ad | Değişiklik (Muz Orta şut 1,3'e ek olarak) |
|---|---|
| muz | – (referans) |
| kes_ktr | Kesici hız 1,2 → 1,6, top kontrolü 0,8 → 1,1 |
| kes_bdl | Kesici hız 1,2 → 1,6, bedel 4 → 3 |
| kule_ktr | Kafacı Kule hız 1,25 → 1,6, top kontrolü 0,9 → 1,2 |
| kule_bdl | Kafacı Kule hız 1,25 → 1,6, bedel 4 → 3 |
| cift | Çift Kanat'ın iki oyuncusu hız 2,25 → 1,95 |

## Muz Orta şutu tek başına (kontrole göre)

- **kontrol:** `23877849c375`
- **muz:** `23877849c375+MuzKafaci.shot=1.3`

| Kazanma oranı % (kontrol) ve kontrole göre eşli fark (puan) | kontrol | muz |
|---|--:|--:|
| Muz Orta (5) | 63.2 ± 1.9 | -1.5 ± 1.4 |
| Çift Kanat (4) | 59.7 ± 1.9 | -0.2 ± 1.3 |
| Gözlüklü Avcı (3) | 57.5 ± 2.0 | +1.3 ± 1.3 |
| Gençler (3) | 55.6 ± 2.0 | -0.1 ± 1.3 |
| Tiki-Taka (4) | 54.8 ± 2.0 | -0.4 ± 1.3 |
| Kanat (3) | 52.9 ± 2.0 | +0.0 ± 1.3 |
| Bek (2) | 51.5 ± 2.0 | -1.4 ± 1.3 |
| Golcü (4) | 48.2 ± 2.0 | +0.7 ± 1.3 |
| Orta Saha (3) | 48.0 ± 2.0 | +0.7 ± 1.3 |
| Altın Afro (4) | 47.9 ± 2.0 | +0.4 ± 1.3 |
| Stoper (3) | 47.5 ± 2.0 | -0.4 ± 1.3 |
| Düdük (2) | 47.3 ± 1.9 | +0.8 ± 1.3 |
| Falsocu (4) | 47.1 ± 2.0 | +0.6 ± 1.3 |
| Fırtına (3) | 46.6 ± 2.0 | -0.1 ± 1.3 |
| Baraj (3) | 46.1 ± 2.0 | -0.8 ± 1.3 |
| Akrobat (4) | 46.0 ± 2.0 | -0.5 ± 1.3 |
| Kafacı Kule (4) | 40.4 ± 1.9 | +0.7 ± 1.2 |
| Kesici (4) | 40.0 ± 1.9 | +0.1 ± 1.3 |
| **En zayıf – en güçlü (ham oran)** | 40.0 – 63.2 | 40.1 – 61.7 |
| **Şans payı çıkarılmış std. sapma** | 6.1 | 5.9 |

| Maçın sağlığı | kontrol | muz |
|---|--:|--:|
| Maç | 5000 | 5000 |
| Yarım kalan / hatalı | 0 | 0 |
| Maç başı gol | 3.97 ± 0.02 | 3.95 ± 0.02 |
| Süre (sn) | 82.2 ± 0.7 | 82.7 ± 0.7 |
| Beraberlik | %0.2 ± 0.1 | %0.2 ± 0.1 |
| Uzatma | %6.2 ± 0.7 | %6.3 ± 0.7 |
| A tarafının puanı | %50.6 ± 1.4 | %51.2 ± 1.4 |


## Tek kart denemeleri (muz referansına göre)

- **muz:** `23877849c375+MuzKafaci.shot=1.3`
- **kes_ktr:** `23877849c375+MuzKafaci.shot=1.3,Kesici.speed=1.6,Kesici.control=1.1`
- **kes_bdl:** `23877849c375+MuzKafaci.shot=1.3,Kesici.speed=1.6,Kesici.cost=3`
- **kule_ktr:** `23877849c375+MuzKafaci.shot=1.3,Kule.speed=1.6,Kule.control=1.2`
- **kule_bdl:** `23877849c375+MuzKafaci.shot=1.3,Kule.speed=1.6,Kule.cost=3`
- **cift:** `23877849c375+MuzKafaci.shot=1.3,KontraMavi.speed=1.95,KontraTuruncu.speed=1.95`

| Kazanma oranı % (kontrol) ve kontrole göre eşli fark (puan) | muz | kes_ktr | kes_bdl | kule_ktr | kule_bdl | cift |
|---|--:|--:|--:|--:|--:|--:|
| Muz Orta (5) | 61.7 ± 1.9 | -0.3 ± 1.8 | +0.4 ± 2.0 | -0.6 ± 1.8 | -0.6 ± 1.9 | +0.6 ± 1.9 |
| Çift Kanat (4) | 59.5 ± 1.9 | +0.1 ± 1.8 | -1.4 ± 2.0 | -0.5 ± 1.8 | -1.8 ± 2.0 | -2.3 ± 2.2 |
| Gözlüklü Avcı (3) | 58.8 ± 2.0 | -0.3 ± 1.9 | +0.4 ± 2.0 | +0.3 ± 1.9 | -2.0 ± 2.0 | +0.2 ± 1.9 |
| Gençler (3) | 55.5 ± 2.0 | +0.3 ± 1.8 | +0.5 ± 1.9 | -0.6 ± 1.8 | -0.2 ± 1.9 | -1.2 ± 1.9 |
| Tiki-Taka (4) | 54.4 ± 2.0 | +0.5 ± 1.9 | -0.1 ± 2.1 | -1.6 ± 1.8 | +0.7 ± 2.0 | -1.0 ± 1.9 |
| Kanat (3) | 52.9 ± 2.0 | +0.8 ± 1.8 | +0.2 ± 2.0 | +0.7 ± 1.8 | +0.8 ± 2.0 | +0.2 ± 1.9 |
| Bek (2) | 50.1 ± 2.0 | +0.2 ± 1.8 | +0.3 ± 2.0 | +1.1 ± 1.8 | +0.5 ± 2.0 | +1.8 ± 1.8 |
| Golcü (4) | 48.9 ± 2.0 | -0.2 ± 1.9 | -0.2 ± 2.1 | -0.8 ± 1.8 | -0.1 ± 2.0 | +0.1 ± 1.8 |
| Orta Saha (3) | 48.7 ± 2.0 | -1.2 ± 1.9 | -1.3 ± 2.0 | +0.3 ± 1.8 | -0.1 ± 2.0 | +1.1 ± 1.9 |
| Altın Afro (4) | 48.3 ± 2.0 | +0.9 ± 1.9 | -0.2 ± 2.0 | -0.8 ± 1.8 | -2.4 ± 2.0 | -1.1 ± 1.9 |
| Düdük (2) | 48.1 ± 1.9 | +0.9 ± 1.8 | +0.7 ± 2.0 | +1.9 ± 1.8 | +1.5 ± 1.9 | +0.6 ± 1.8 |
| Falsocu (4) | 47.7 ± 2.0 | -1.4 ± 1.9 | -1.4 ± 2.0 | -0.9 ± 1.9 | -1.5 ± 2.0 | +0.5 ± 1.9 |
| Stoper (3) | 47.1 ± 2.0 | -2.1 ± 1.9 | -1.5 ± 2.0 | -1.9 ± 1.9 | -1.1 ± 2.0 | -0.9 ± 1.9 |
| Fırtına (3) | 46.5 ± 2.0 | -0.5 ± 1.9 | -1.0 ± 2.0 | -0.1 ± 1.8 | -0.8 ± 2.0 | +0.2 ± 1.9 |
| Akrobat (4) | 45.6 ± 2.0 | -1.0 ± 1.9 | -1.3 ± 2.0 | -1.4 ± 1.9 | +0.0 ± 2.0 | +0.8 ± 1.9 |
| Baraj (3) | 45.3 ± 2.0 | +0.8 ± 1.9 | +0.8 ± 2.0 | +1.0 ± 1.8 | +1.5 ± 2.0 | +1.8 ± 1.8 |
| Kafacı Kule (4) | 41.1 ± 1.9 | -1.1 ± 1.8 | -2.2 ± 2.0 | +4.9 ± 2.1 | +7.2 ± 2.3 | -1.6 ± 1.8 |
| Kesici (4) | 40.1 ± 1.9 | +3.5 ± 2.1 | +7.2 ± 2.4 | -1.2 ± 1.9 | -1.8 ± 2.0 | +0.1 ± 1.9 |
| **En zayıf – en güçlü (ham oran)** | 40.1 – 61.7 | 40.0 – 61.4 | 38.9 – 62.1 | 38.9 – 61.1 | 38.3 – 61.1 | 39.5 – 62.3 |
| **Şans payı çıkarılmış std. sapma** | 5.9 | 5.9 | 5.9 | 5.7 | 5.5 | 5.8 |

| Maçın sağlığı | muz | kes_ktr | kes_bdl | kule_ktr | kule_bdl | cift |
|---|--:|--:|--:|--:|--:|--:|
| Maç | 5000 | 5000 | 5000 | 5000 | 5000 | 5000 |
| Yarım kalan / hatalı | 0 | 0 | 0 | 0 | 0 | 0 |
| Maç başı gol | 3.95 ± 0.02 | 3.94 ± 0.02 | 3.93 ± 0.02 | 3.95 ± 0.02 | 3.96 ± 0.02 | 3.95 ± 0.02 |
| Süre (sn) | 82.7 ± 0.7 | 82.9 ± 0.7 | 82.8 ± 0.7 | 81.1 ± 0.7 | 81.4 ± 0.7 | 82.9 ± 0.7 |
| Beraberlik | %0.2 ± 0.1 | %0.4 ± 0.2 | %0.3 ± 0.1 | %0.1 ± 0.1 | %0.1 ± 0.1 | %0.2 ± 0.1 |
| Uzatma | %6.3 ± 0.7 | %6.8 ± 0.7 | %6.3 ± 0.7 | %5.7 ± 0.6 | %5.5 ± 0.6 | %6.5 ± 0.7 |
| A tarafının puanı | %51.2 ± 1.4 | %51.1 ± 1.4 | %51.4 ± 1.4 | %52.0 ± 1.4 | %51.8 ± 1.4 | %51.2 ± 1.4 |


## Okuma
- **Kesici:** bedel 3 ile +7,2 ± 2,4 (→ ~%47), kontrolle +3,5 ± 2,1.
- **Kafacı Kule:** bedel 3 ile +7,2 ± 2,3 (→ ~%48), kontrolle +4,9 ± 2,1.
- **Muz Orta:** şut 1,3 tek başına −1,5 ± 1,4, hâlâ ~%62. 1. turdaki −3,6'nın bir kısmı başka kartların değişiminden geliyordu.
- **Çift Kanat:** hız 1,95 ile −2,3 ± 2,2, hâlâ ~%57.
- Değişiklikler başka kartları belirgin oynatmadı; maç başı gol, süre, beraberlik ve uzatma aynı.

**Sınır:** Ayarlar bu maçlara bakılarak seçildi; büyüklükler biraz iyimser olabilir. Kesin sonuç kilitli 200000–209999 maçlarından gelecek.
