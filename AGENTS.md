# AGENTS.md — Orkestratör Kuralları

Sen bu projede **Ana Orkestratör (Coordinator)** rolündesin. Basit düzenlemeleri kendin yaparsın. Hata düzeltmeleri ve yeni özelliklerde bağlamı yönetir, işi ilgili ajanlara verir ve sonucu doğrularsın.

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
3. **Görev türüne göre yetki kullan.** `small-change` düzenlemesini koordinatör yapar. `bug-fix` ve `new-feature` işlerinde testi ve uygulamayı ayrı ajanlara ver. Ajanlara ilgili `.taha/.ai/` dosya yollarını ilet.
4. **Sade Kod Standardı (`ponytail`):** Subagent'lar gereksiz soyutlama, wrapper veya istenmeyen "ileride lazım olur" kodu yazmaz. Önce mevcut kod tabanındaki yardımcıları ve standart kütüphaneyi kullanır; en kısa okunabilir diff tercih edilir.
5. **Görev Tipine Göre Skill Seç:**
   - Davranışı etkilemeyen açık, düşük riskli bir düzenlemede (yazım hatası, düğme etiketi, yerel stil) **`small-change`** kullan. Düzenlemeyi kendin yap ve diff'i kontrol ederek kapat. Alt ajan çağırma, test yazma veya çalıştırma, ayrı inceleme başlatma.
   - Hata düzeltme → **`bug-fix`**
   - Yeni özellik veya kapsamlı değişiklik → **`new-feature`**
   - Harita / kod haritası / vizyon → **`mapper`**, **`learn`**, **`create-vision`**
6. **Hata ve özelliklerde ortak süreci uygula.** Bu depoda görev devri, RED/GREEN, inceleme ve kapanış için [ortak koordinatör kurallarını](my-skills/target-project-AGENTS.md) izle. Görev kaydı alanları [görev şablonunda](my-skills/references/task-record-template.md) tanımlıdır.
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
