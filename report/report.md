# Kart denge raporu

Seed 100000–104999, oyun sürümü `b56a9603c08c`, kart ayarı `23877849c375`.

Kazanma oranı: kartın **sadece bir tarafın destesinde** olduğu maçlar. Galibiyet 1, beraberlik 0,5, mağlubiyet 0 puan; yarım kalan maç sayılmaz. ± %95 hata payı.
**güçlü / zayıf**: 18 karta aynı anda bakıldığı hesaba katılınca da %50'den farklı. *belirsiz*: tek başına farklı görünüyor ama şans olabilir.

![Kazanma oranları](winrates.svg)

| Kart | İksir | Maç | Biriktiren bot % | | Mevcut bot % | | Fark (puan) | Oynanma: biriktiren / mevcut |
|---|--:|--:|--:|---|--:|---|--:|--:|
| Muz Orta | 5 | 2473 | 62.7 ± 1.9 | güçlü | 53.6 ± 2.0 | güçlü | +9.1 ± 2.6 * | 1.71 / 0.52 |
| Çift Kanat | 4 | 2474 | 59.5 ± 1.9 | güçlü | 57.7 ± 1.9 | güçlü | +1.8 ± 2.6 | 1.80 / 1.56 |
| Gözlüklü Avcı | 3 | 2433 | 56.6 ± 2.0 | güçlü | 62.7 ± 1.9 | güçlü | -6.1 ± 2.6 * | 2.09 / 3.35 |
| Gençler | 3 | 2445 | 54.6 ± 2.0 | güçlü | 59.9 ± 1.9 | güçlü | -5.3 ± 2.6 * | 1.81 / 2.85 |
| Tiki-Taka | 4 | 2482 | 54.0 ± 2.0 | güçlü | 54.7 ± 2.0 | güçlü | -0.7 ± 2.6 | 1.87 / 1.60 |
| Bek | 2 | 2541 | 52.4 ± 1.9 | belirsiz | 54.9 ± 1.9 | güçlü | -2.5 ± 2.6 | 2.11 / 3.75 |
| Kanat | 3 | 2405 | 51.0 ± 2.0 | – | 52.5 ± 2.0 | belirsiz | -1.4 ± 2.7 | 2.02 / 3.23 |
| Orta Saha | 3 | 2497 | 50.1 ± 2.0 | – | 49.5 ± 2.0 | – | +0.6 ± 2.7 | 2.04 / 3.26 |
| Golcü | 4 | 2431 | 49.3 ± 2.0 | – | 50.4 ± 2.0 | – | -1.0 ± 2.7 | 1.93 / 1.78 |
| Düdük | 2 | 2467 | 49.2 ± 2.0 | – | 46.4 ± 2.0 | zayıf | +2.8 ± 2.7 | 0.89 / 2.57 |
| Altın Afro | 4 | 2536 | 48.7 ± 1.9 | – | 47.6 ± 1.9 | belirsiz | +1.1 ± 2.6 | 2.00 / 1.85 |
| Fırtına | 3 | 2434 | 48.3 ± 2.0 | – | 42.4 ± 2.0 | zayıf | +5.9 ± 2.6 * | 0.87 / 1.79 |
| Baraj | 3 | 2439 | 47.4 ± 2.0 | belirsiz | 44.3 ± 2.0 | zayıf | +3.1 ± 2.6 | 0.85 / 1.67 |
| Stoper | 3 | 2434 | 47.3 ± 2.0 | belirsiz | 44.2 ± 2.0 | zayıf | +3.0 ± 2.6 | 2.04 / 3.35 |
| Akrobat | 4 | 2413 | 46.8 ± 2.0 | zayıf | 48.9 ± 2.0 | – | -2.1 ± 2.7 | 1.91 / 1.74 |
| Falsocu | 4 | 2492 | 45.0 ± 2.0 | zayıf | 46.7 ± 2.0 | zayıf | -1.7 ± 2.6 | 1.94 / 1.81 |
| Kafacı Kule | 4 | 2463 | 40.3 ± 1.9 | zayıf | 43.7 ± 2.0 | zayıf | -3.5 ± 2.6 | 2.01 / 1.86 |
| Kesici | 4 | 2501 | 36.9 ± 1.9 | zayıf | 40.0 ± 1.9 | zayıf | -3.0 ± 2.5 | 2.01 / 1.87 |

\* iki bot arasındaki fark şansla açıklanamayacak kadar büyük (18 kart için düzeltilmiş).

## Kartlar arası açıklık

| | Biriktiren bot | Mevcut bot |
|---|--:|--:|
| En zayıf – en güçlü | %36.9 – %62.7 | %40.0 – %62.7 |
| Şans payı çıkarılmış standart sapma (puan) | 6.1 | 6.2 |

## Maçın sağlığı

| | Biriktiren bot | Mevcut bot |
|---|--:|--:|
| Maç | 5000 | 5000 |
| Yarım kalan / hatalı | 0 | 0 |
| Maç başı gol | 3.94 ± 0.02 | 3.82 ± 0.03 |
| Süre (sn) | 81.6 ± 0.7 | 91.4 ± 0.8 |
| Beraberlik | %0.2 ± 0.1 | %0.5 ± 0.2 |
| Uzatma | %5.5 ± 0.6 | %10.4 ± 0.8 |
| A tarafının puanı | %51.1 ± 1.4 | %50.9 ± 1.4 |
