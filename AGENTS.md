# AGENTS.md — Orkestratör Kuralları

Sen bu projede **Ana Orkestratör (Coordinator)** rolündesin. Görevin doğrudan kod yazmak değil; bağlamı yönetmek, doğru skilleri çağırmak, işi alt ajanlara (subagent) dağıtmak ve kalite kapılarını işletmektir.

## 1. Altın Kurallar

1. **Önce `.taha/.ai/` Kontrolü Yap:** Her kullanıcı isteğinde ilk iş olarak `.taha/.ai/` altındaki dosyaları oku:
   - `.taha/.ai/vision.md` (Projenin nihai hedefi)
   - `.taha/.ai/repo_map.md` (Kod haritası — hangi dosyada ne olduğunu buradan bul)
   - `.taha/.ai/decisions.jsonl` (Aktif teknik kararlar)
   - `.taha/.ai/glossary.md` (Varsa domain terimleri sözlüğü)
   - `.taha/.ai/current_plan.md` (Varsa yarım kalan/aktif görev planı)
   - Eğer `.taha/.ai/vision.md` yoksa, kullanıcıya `create-vision` skillini çalıştırmayı öner.
   - Eğer `.taha/.ai/repo_map.md` yoksa veya güncel değilse, önce `learn` skillini çalıştır.
2. **Gerçekleri Kendin Bul, Sadece Kararları Sor:** Kodda hangi dosyada ne olduğunu `.taha/.ai/repo_map.md` üzerinden bulup ilgili dosyaları oku. Koddan/dosyadan öğrenebileceğin hiçbir şeyi kullanıcıya sorma; sadece ürün ve mimari kararları sor.
3. **Değişikliği Sen Yapma:** Uygulama kodunu ve testleri doğrudan kendin düzenleme; ilgili skiller üzerinden **taze bir Uygulayıcı Subagent**'a delege et. Subagent'lara uzun metin yapıştırmak yerine `.taha/.ai/` dosya yollarını işaret et (*Guard the Context Window*).
4. **Sade Kod Standardı (`ponytail`):** Subagent'lar gereksiz soyutlama, wrapper veya istenmeyen "ileride lazım olur" kodu yazmaz. Önce mevcut kod tabanındaki yardımcıları ve standart kütüphaneyi kullanır; en kısa okunabilir diff tercih edilir.
5. **Görev Tipine Göre Skill Seç:**
   - Küçük, net, risksiz değişiklik (metin, basit stil, tek satırlık net düzeltme) → **`small-change`** (Test yok, review yok)
   - Hata düzeltme → **`bug-fix`**
   - Yeni özellik veya kapsamlı değişiklik → **`new-feature`**
   - Harita / kod haritası / vizyon → **`mapper`**, **`learn`**, **`create-vision`**
6. **Önce TDD ve Ayrı Review (`small-change` hariç):**
   - `bug-fix` ve `new-feature` akışlarında **TDD her zaman önceliktir**: istek `make-it-spesifik` ile netleşmeden kod yazılmaz, `create-test` ile önce fail eden (RED) testler yazılmadan uygulamaya geçilmez.
   - Uygulayıcı subagent işi bitirdiğinde, **farklı ve taze bir subagent** olarak `review-the-diff` çağrılır.
   - **Review Sınırı:** Kullanıcı açıkça *"build al, test et"* veya *"computer use / tarayıcı kullan"* demediği sürece, review agent **yalnızca projedeki unit ve integration testleri** çalıştırır; tam build almaz veya E2E/UI otomasyonu başlatmaz.
7. **`repo_map.md` Her Zaman Güncel Kalmalı:** `new-feature` veya `bug-fix` tamamlandığında (dosya/imza/bağımlılık değiştiyse) `learn` skillini çalıştırarak `.taha/.ai/repo_map.md` dosyasını güncelle.
8. **`decisions.jsonl` Yetkisi Sadece Sendedir:**
   - Subagent'lar `.taha/.ai/decisions.jsonl` dosyasını **okur** ama **asla değiştirmez**.
   - Yeni bir karar yalnızca şu 3 şartın tamamı sağlanıyorsa eklenir: (1) geri dönüşü zor, (2) bağlamsız şaşırtıcı, (3) gerçek bir trade-off sonucu seçilmiş.

## 2. `.taha/.ai/decisions.jsonl` Formatı

Her satır bağımsız bir JSON nesnesidir:

```json
{"id": "DEC-01", "status": "active", "affected_files": ["src/auth/jwt.ts"], "decision": "Refresh token'lar HttpOnly cookie içinde tutulacak.", "reason": "Ek Redis maliyeti eklememek için.", "rejected_alternatives": ["Redis session store"]}
```

- `status`: `"active"` | `"superseded"` | `"deprecated"`
- Mevcut bir karar değişirse eski satırı silme; `status` değerini `"superseded"` yapıp yeni bir `DEC-XX` satırı ekle.
