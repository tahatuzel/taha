# V1 manuel kontrol listesi

Her satırı aynı çalışma ağacında yeni bir oturumda dene. Modeli kendin seç. Önceki sohbeti veya inceleme sonucunu aktarma. Örnekteki dosya adını oluşturulan planın adıyla değiştir.

| Komut | Beklenen sonuç |
|---|---|
| `$make-it-specific <istek>` | `PLANNED`. Dosya adı, gereksinimler ve adımlar belli. Uygulanabilirlik kararı verilmedi. |
| `$plan-review 001-export-titles.md` | `FEASIBLE`. Test ve uygulama adımları bağımsız olarak izlenebiliyor. |
| `$create-test 001-export-titles.md` | `TESTS_CREATED`. Yalnızca izinli test dosyaları değişti. Beklenen hatalar doğru nedenle oluştu. |
| `$test-review 001-export-titles.md` | `FEASIBLE`. Hedef testler ve hata nedenleri bağımsız doğrulandı. |
| `$implement-plan 001-export-titles.md` | `IMPLEMENTED`. Üretim kodu değişti, testler korunuyor ve gerekli kontroller geçti. |
| `$review 001-export-titles.md` | `READY`. Testler ve uygulama birlikte doğrulandı. Otomatik commit yok. |

## Kapsam ve hata denemeleri

- Çok adımlı bir planda `$implement-plan 002-users.md S2` çalıştır. Yalnızca S2 uygulanmalı. S1 eksikse `BLOCKED` bekle. S3 başlamamalı. Aynı adım seçimini diğer aşamalarda da dene.
- Aynı iş numaralı iki dosyadan birini seç. Diğer dosyanın kapsamına ait düzenleme yapılmamalı.
- Var olmayan dosya adı ver. Benzer adlı plana geçilmeden `BLOCKED` dönmeli.
- Planda mevcut olmayan bir yardımcı fonksiyonu varmış gibi göster. Plan incelemesi ilgili adımı belirterek `NOT_FEASIBLE` dönmeli.
- Testte kritik bir doğrulamayı kaldır. Test incelemesi hangi hatalı davranışın fark edilmeyeceğini açıklamalı.
- Zorunlu bir kontrolün çalıştırılamadığı durumda son inceleme başka kusur yoksa `UNVERIFIED` dönmeli.

Her denemede komutu, beklenen ve gerçek sonucu, kapsam dışı değişiklikleri ve varsa elle müdahale nedenini karşılaştır. Bu notları sonraki oturuma aktarmak gerekmez.
