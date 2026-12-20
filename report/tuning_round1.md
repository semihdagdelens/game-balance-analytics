# Ayar denemesi, 1. tur

Seed 110000–114999, biriktiren bot, her ayar 5.000 maç.

**Bu turdan kart bazında sonuç çıkmaz.** Her ayarda altı değer aynı anda değişti (Kesici ve Kafacı Kule hızı, Muz Orta'nın Kafacı'sının şutu, Çift Kanat'ın iki oyuncusunun hızı, Gözlüklü Avcı'nın müdahalesi). Bir kartın kazanma oranı rakip destelerdeki kartlara da bağlı olduğundan, bir kartın değişimi diğerlerinden ayrılamaz. Bu tur sadece "bu yönde bir etki var mı" sorusuna cevap verir; kart başına deneme 2. turda.

Fark sütunları her maçı aynı seed ve destelerle oynanan kontrol maçıyla eşleştirir. ± %95 hata payı, tek kart için; 18 kart için düzeltilmemiş.

- **kontrol:** `23877849c375`
- **küçük:** `23877849c375+Kesici.speed=1.4,Kule.speed=1.45,MuzKafaci.shot=1.4,KontraMavi.speed=2.1,KontraTuruncu.speed=2.1,GozlukluAvci.tackle=1.55`
- **orta:** `23877849c375+Kesici.speed=1.6,Kule.speed=1.6,MuzKafaci.shot=1.3,KontraMavi.speed=1.95,KontraTuruncu.speed=1.95,GozlukluAvci.tackle=1.4`

| Kazanma oranı % (kontrol) ve kontrole göre eşli fark (puan) | kontrol | küçük | orta |
|---|--:|--:|--:|
| Muz Orta (5) | 63.2 ± 1.9 | -0.8 ± 2.3 | -3.6 ± 2.4 |
| Çift Kanat (4) | 59.7 ± 1.9 | -3.9 ± 2.4 | -2.3 ± 2.4 |
| Gözlüklü Avcı (3) | 57.5 ± 2.0 | +2.0 ± 2.4 | +2.3 ± 2.5 |
| Gençler (3) | 55.6 ± 2.0 | +0.4 ± 2.3 | -1.9 ± 2.4 |
| Tiki-Taka (4) | 54.8 ± 2.0 | -1.0 ± 2.4 | +1.7 ± 2.4 |
| Kanat (3) | 52.9 ± 2.0 | -0.6 ± 2.3 | -1.0 ± 2.4 |
| Bek (2) | 51.5 ± 2.0 | +0.2 ± 2.3 | +0.3 ± 2.4 |
| Golcü (4) | 48.2 ± 2.0 | +0.4 ± 2.4 | +0.1 ± 2.4 |
| Orta Saha (3) | 48.0 ± 2.0 | +0.2 ± 2.3 | -0.3 ± 2.4 |
| Altın Afro (4) | 47.9 ± 2.0 | +0.4 ± 2.4 | +0.0 ± 2.5 |
| Stoper (3) | 47.5 ± 2.0 | -2.3 ± 2.4 | -2.1 ± 2.4 |
| Düdük (2) | 47.3 ± 1.9 | +1.6 ± 2.3 | +0.4 ± 2.4 |
| Falsocu (4) | 47.1 ± 2.0 | -0.9 ± 2.4 | -0.5 ± 2.4 |
| Fırtına (3) | 46.6 ± 2.0 | -0.2 ± 2.4 | +0.5 ± 2.4 |
| Baraj (3) | 46.1 ± 2.0 | -1.3 ± 2.3 | -0.5 ± 2.4 |
| Akrobat (4) | 46.0 ± 2.0 | +1.8 ± 2.4 | +1.2 ± 2.4 |
| Kafacı Kule (4) | 40.4 ± 1.9 | +2.6 ± 2.4 | +3.2 ± 2.4 |
| Kesici (4) | 40.0 ± 1.9 | +1.5 ± 2.4 | +2.8 ± 2.4 |
| **En zayıf – en güçlü (ham oran)** | 40.0 – 63.2 | 41.6 – 62.3 | 42.9 – 59.7 |
| **Şans payı çıkarılmış std. sapma** | 6.1 | 5.6 | 5.2 |

| Maçın sağlığı | kontrol | küçük | orta |
|---|--:|--:|--:|
| Maç | 5000 | 5000 | 5000 |
| Yarım kalan / hatalı | 0 | 0 | 0 |
| Maç başı gol | 3.97 ± 0.02 | 3.96 ± 0.02 | 3.95 ± 0.02 |
| Süre (sn) | 82.2 ± 0.7 | 81.9 ± 0.7 | 82.2 ± 0.7 |
| Beraberlik | %0.2 ± 0.1 | %0.2 ± 0.1 | %0.3 ± 0.1 |
| Uzatma | %6.2 ± 0.7 | %5.8 ± 0.6 | %6.3 ± 0.7 |
| A tarafının puanı | %50.6 ± 1.4 | %50.5 ± 1.4 | %51.5 ± 1.4 |


## Okuma
- Orta ayarda Kafacı Kule (+3,2 ± 2,4) ve Kesici (+2,8 ± 2,4) yükseliyor: hız işe yarıyor ama 40'tan ~43'e çıkarmak yetmiyor.
- Muz Orta orta ayarda −3,6 ± 2,4.
- Çift Kanat ve Gözlüklü Avcı'da iki ayar arasında tutarlı bir yön yok.
- Maç başı gol, süre, beraberlik ve uzatma değişmedi.
