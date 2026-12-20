# Oyun Dengesi Analizi: Futbol Kart Oyunu

Unity ile yapılmış bir futbol kart oyunu prototipinde hangi kartların fazla güçlü ya da zayıf olduğunu **binlerce otomatik bot maçıyla ölçen** ve kart ayarlarını deney yaparak düzelten bir proje.

> **English summary.** A balance-analytics pipeline for a Unity card-football prototype: 120,000+ headless, reproducible bot matches → JSON lines → SQLite → Python statistics. Found that the game's bot biased results toward cheap cards and separated that with a second bot; tested card changes one at a time against paired control matches; confirmed the final tuning on 5,000 matches locked away beforehand. The spread of card win rates fell from 5.8 to 3.9 points (95% bootstrap CI of the change: −2.5 to −1.3); weakest–strongest card went from 40–63% to 45–57%.

## Sonuç

![Kilitli maçlarda kart kazanma oranı, eski ve yeni ayar](report/final.svg)

Ayar yapılırken **hiç bakılmayan** 5.000 maçta:

| | Eski ayar | Yeni ayar |
|---|--:|--:|
| Kartlar arası güç farkı (şans payı çıkarılmış std. sapma) | 5,8 puan | **3,9 puan** |
| En zayıf – en güçlü kart | %40 – 63 | **%45 – 57** |
| Maç başı gol / süre | 3,94 / 81,5 sn | 3,96 / 82,0 sn |

İyileşmenin %95 güven aralığı −2,5 ile −1,3 puan: şansla açıklanamıyor. Gol, süre ve beraberlik değişmedi. Ayrıntı: [report/final.md](report/final.md)

## Nasıl çalışıyor

```
Unity, ekransız bot maçları  →  maç başına bir JSON satırı  →  SQLite  →  Python istatistik  →  rapor ve grafik
unity-logger/                    data/                         sql/        analysis/              report/
```

1. **Veri toplama (C#).** Unity editörü ekransız çalışır, iki bot rastgele 8'lik destelerle maç yapar. Her maç için seed, oyun sürümü, iki deste, oynanan kartlar ve saniyeleri, goller, süre, uzatma ve kazanan kaydedilir. 1.000 maç yaklaşık bir dakika sürer, beş kopya paralel çalışır.
2. **Tekrarlanabilirlik.** Aynı seed her zaman birebir aynı kaydı verir; bu test edildi. Deste, maç ve iki bot için seed'den ayrı rastgele sayı akışları türetilir (komşu seed'lerin sonuçları birbirine benzemesin diye SplitMix64 ile).
3. **Veritabanı (SQL).** Kayıtlar SQLite'a aktarılır: maçlar, desteler, oynanan kartlar, goller.
4. **İstatistik (Python, ek paket yok).** Kart başına kazanma oranı, %95 hata payı, 18 kart için Bonferroni düzeltmesi, şans payı çıkarılmış kartlar arası fark ve eşli fark.
5. **Rapor.** Markdown tablolar ve SVG grafik.

## Ne bulundu, nasıl karar verildi

**1. Oyunun botu sonuçları çarpıtıyordu.** Bot o an iksiri yeten ilk uygun kartı oynuyor: 2 iksirlik kart destede olduğu maçta 3,5 kez, 5 iksirlik kart 0,5 kez oynanıyordu. Bu yüzden pahalı kartlar zayıf olduğu için değil, az oynandığı için kötü görünebiliyordu. Çözüm olarak önce kartı seçip iksir biriktiren ikinci bir bot yazıldı. Karşı karşıya oynayınca biriktiren bot %53,2 ± 2,0 puan alıyor, yani daha iyi oynuyor. Ana ölçü bu bottan alındı. Örnek: Muz Orta mevcut botla %54, biriktiren botla %63 çıktı.

**2. Doğru ölçü.** Kazanma oranı, kartın **sadece bir tarafın destesinde** olduğu maçlardan hesaplanır; iki tarafta da varsa kart hakkında bilgi vermez. "Oynanan kart" yerine "destedeki kart" sayılır, çünkü uzun maçta her kart daha çok oynanır. Beraberlik 0,5 sayılır.

**3. Önce keşif, sonra deney.** İlk 5.000 maç en güçlü kartları (Muz Orta, Çift Kanat, Gözlüklü Avcı) ve en zayıfları (Kesici, Kafacı Kule) gösterdi. Ayarlar ayrı maçlarda dört turda denendi:

| Tur | Ne denendi | Öğrenilen |
|---|---|---|
| [1](report/tuning_round1.md) | Altı değişiklik birlikte | Hız biraz işe yarıyor. Hepsi birlikte değiştiği için kart bazında sonuç çıkmadı; sonraki turlar tek kartlı. |
| [2](report/tuning_round2.md) | Kesici ve Kule: hız + top kontrolü ya da hız + bedel | İksir bedelini 4'ten 3'e indirmek en etkilisi (+7 puan). |
| [3](report/tuning_round3.md) | İki kişilik kartlarda yetenek ayarları ve bedel | Yetenek ayarları **etkisiz**, bedel etkili. Bu kartların gücü yetenekten değil, tek kartla iki oyuncu gelmesinden. |
| [4](report/tuning_round4.md) | Bütün paket birlikte | Değişiklikler birlikte de tek tek olduğu gibi çalıştı. |

Her deneme, aynı seed ve destelerle oynanan kontrol maçıyla **eşleştirildi**. Değişikliğin dokunmadığı maçlar birebir aynı oynandığı için fark çok daha hassas ölçülüyor.

**4. Kilitli maçlarla doğrulama.** 200000–209999 arası seed'ler en başta ayrıldı; hem maç oynatıcı hem analiz kodu bunları izin olmadan açmıyor. Başarı ölçütü bu maçlar açılmadan önce [yazıldı](PROTOCOL.md). Sonuç ölçütü geçti. Deneme maçlarındaki iyileşme −2,3, kilitli maçlarda −1,9 puan: ayarı deneme maçlarına bakarak seçmenin beklenen küçük iyimserliği.

**Yeni ayar:**

| Kart | Değişiklik |
|---|---|
| Kesici | hız 1,2 → 1,6, iksir 4 → 3 |
| Kafacı Kule | hız 1,25 → 1,6, iksir 4 → 3 |
| Muz Orta | kafacının şutu 1,5 → 1,3, iksir 5 → 6 |
| Çift Kanat | iksir 4 → 5 |
| Gözlüklü Avcı | pas kesme mesafesi 2,1 → 1,6 |

## Sınırlar
- Sonuçlar kartların **botların elindeki** gücü. Gerçek oyuncu verisi yok; iyi bir oyuncu farklı sonuç alabilir.
- Oyunun kendi botuyla da fark azaldı (6,5 → 5,4 puan), ama Gençler bu botla en güçlü kart olarak kaldı. Bu turda Gençler'e dokunulmadı.
- Desteler rastgele; kart ikilileri ölçülmedi (153 çiftin 7–8'i şans eseri "anlamlı" çıkardı).

## Yeniden üret
Python 3 yeter, kurulacak paket yok. Bütün maç verisi `data/` içinde; oyuna gerek yok.

```bash
python3 -m unittest discover tests                              # analiz testleri
python3 analysis/load.py matches.db data/explore_*.jsonl.gz     # keşif verisi → SQLite
python3 analysis/report.py matches.db report                    # keşif raporu ve grafiği
cd analysis
python3 compare.py saving temel=../data/tune3_temel.jsonl.gz muz_bedel=../data/tune3_muz_bedel.jsonl.gz   # iki ayarı eşli karşılaştır
python3 holdout.py saving ../data/final_kontrol.jsonl.gz ../data/final_paket.jsonl.gz                       # son doğrulama
```

| Klasör | İçerik |
|---|---|
| `unity-logger/` | Unity tarafı: maç oynatıcı ve kayıt (`MatchTelemetry.cs`), biriktiren bot (`SavingFootballBot.cs`) |
| `tools/` | Maçları oyunun geçici bir kopyasında paralel oynatan betik |
| `data/` | Bütün maç kayıtları (gzip'li JSON satırları) ve kart listesi |
| `sql/` | Veritabanı şeması ve kart kazanma oranı sorguları |
| `analysis/` | Yükleme, rapor, eşli karşılaştırma, son doğrulama |
| `report/` | Keşif raporu, dört deneme turu, son doğrulama |
| `tests/` | Puanlama, kilit ve eşli fark testleri; sahte veriye gizlenen güçlü kartı bulma testi |

## Not
- Simülasyon, üçüncü taraf bir oyundan geri kurulmuş **özel bir prototipte** çalışıyor. O oyunun kodu ve görselleri burada yok; `unity-logger/` yalnızca okumak içindir, tek başına derlenmez.
