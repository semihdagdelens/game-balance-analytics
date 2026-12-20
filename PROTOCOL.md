# Ölçüm kuralları

İlk sürümü keşif sonuçlarına bakılmadan önce yazıldı (2026-12-20); seed aralıkları ve son doğrulamanın ölçütü, ilgili maçlar oynatılmadan önce eklendi.

| Seed aralığı | Ne için |
|---|---|
| 1–199 | Kayıt kodunu deneme. Analize girmez. |
| 100000–104999 | Keşif: kart tablosu ve ayar kararı bu maçlarla verilir. |
| 110000–114999 | Ayar denemeleri: aday ayarlar ve değişmemiş kontrol burada karşılaştırılır. |
| 120000–121999 | İki botun birbirine karşı maçları; her seed taraflar değiştirilerek iki kez. |
| 200000–209999 | **Kilitli.** Kart ayarı bittikten sonra bir kez açılır. |

Kilit iki yerde: maç oynatıcı `-telemetryHoldout` olmadan bu seed'leri reddeder, `load.py` de içeri almaz.

## Ölçü
- Bir kartın kazanma oranı, **sadece bir tarafın destesinde** olduğu maçlardan hesaplanır. İki tarafta da varsa kart hakkında bilgi vermez.
- Galibiyet 1, beraberlik 0,5, mağlubiyet 0. Yarım kalan ve hatalı maçlar kaydedilir, sayıları raporlanır, orana girmez.
- "Oynanan kart" değil "destedeki kart" sayılır: uzun maçta her kart daha çok oynanır.
- Hata payı %95. 18 karta birden bakıldığı için "güçlü/zayıf" demek Bonferroni düzeltmesinden geçmeyi gerektirir.
- Ana sonuç biriktiren bottan okunur: mevcut bot pahalı kartları az oynadığı için onların gücünü ölçemez.

## Son doğrulama
1. Kilitli seed'ler **hem eski hem yeni** kart ayarıyla oynatılır. Eski ayar kontrol grubudur: aralık orada da daralıyorsa sebep ayar değil şanstır.
2. Kartlar arası açıklık, şans payı çıkarılmış standart sapmayla karşılaştırılır.
3. Maç başı gol, süre, beraberlik ve uzatma oranı da karşılaştırılır; denge uğruna oyun bozulmamalı.

Kart çiftleri bu sürümde yok: 153 çiftin 7–8'i şans eseri "anlamlı" çıkardı.

## Son doğrulamanın ölçütü (kilitli maçlar açılmadan önce yazıldı)
- **Maçlar:** 200000–204999. Eski ayar (kontrol) ve paket ([4. tur](report/tuning_round4.md)), iki botla: 4 × 5.000 maç. 205000–209999 ileride bir doğrulama için kilitli kalır.
- **Paket:** `MuzKafaci.shot=1.3, MuzOrta.cost=6, Kesici.speed=1.6, Kesici.cost=3, Kule.speed=1.6, Kule.cost=3, CiftKanat.cost=5, Rules.interceptReach=1.6`. Gençler'e dokunulmadı.
- **Ana ölçü:** Biriktiren botta kartlar arası fark (şans payı çıkarılmış standart sapma). Paket–kontrol farkının %95 bootstrap aralığı (aynı maçlar birlikte yeniden örneklenir, 1.000 tekrar) tamamen sıfırın altındaysa denge **iyileşti** denir. Aralık sıfırı içeriyorsa sonuç "kanıtlanamadı" olarak raporlanır.
- **Yan ölçüler:** Aynı ölçü oyunun kendi botuyla; en zayıf–en güçlü aralığı; maç başı gol, süre, beraberlik ve uzatma. Bunlar karar ölçütü değildir, olduğu gibi raporlanır.
- Sonuç ne çıkarsa çıksın raporlanır; kilitli maçlar görüldükten sonra paket değiştirilmez.
- Hesap: `analysis/holdout.py`.
