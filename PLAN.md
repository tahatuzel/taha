# Skill Repository Mimari ve Uygulama Planı

Bu doküman, kişisel skill ve kural ekosistemini (`skill-improve`) adım adım kurmak için hazırlanmış ana tasarım planıdır. Amaç; ajanların her projede sıfırdan keşif yapmak yerine kalıcı bir hafıza (`.taha/.ai/`) üzerinden, net spesifikasyonlarla ve işin türüne uygun doğrulama kapılarıyla çalışmasını sağlamaktır.

> **Güncel Aşama (v1 — Manuel Orkestrasyon & Test):** Skill'ler ilk etapta **Codex** ile kullanılacak ve kurulum/akış yönetimi kullanıcı tarafından **manuel** yürütülecektir. Tüm `SKILL.md` dosyaları (ve şablonlar) **İngilizce**, sorular, ara güncellemeler ve raporlar dahil tüm kullanıcı iletişimi **İngilizce** olacaktır. Skill'ler arası otomatik tetikleme, zorunlu ön-koşul kapıları ve kurulum otomasyonu v1 saha testlerinden sonra **v2** aşamasında eklenecektir.

---

## 1. Mimari Yaklaşım ve Temel Prensipler

1. **Spec-Driven Development (Önce Netleştir, Sonra Kodla):** Büyük veya orta ölçekli işler doğrudan kodlanmaz; önce `vision.md`, `decisions.json` ve `repo_map.md` ışığında `{id}-{slug}.md` planına dökülür. *(v1'de manuel test esnekliği için zorlayıcı kapı kapalıdır; dosyalar varsa okunur, yoksa mevcut bağlamla ilerlenir.)*
2. **Deterministik Haritalama (`learn`):** Kod tabanını LLM'e taratıp token harcamak yerine `learn` skill'i içindeki Python betiği (`repo_map.py`) ile statik dosya, sembol ve bağımlılık haritası üretilir.
3. **Context Tasarrufu (Progressive Disclosure):**
   * `AGENTS.md` dosyaları her oturumda doğrudan bağlama (context) girdiği için kısa ve yoğun tutulur.
   * Domain sözlüğü (`glossary.md`), vizyon (`vision.md`), kararlar (`decisions.json`) ve planlar (`plans/`) yalnızca ilgili skill tarafından ihtiyaç duyulduğunda okunur.
4. **İş Türüne Göre Doğrulama Kapısı:** Her iş aynı ağırlıkta değildir. Küçük bir metin değişikliği ile yeni özellik ekleme veya UI bug çözümü aynı doğrulama adımlarına zorlanmaz.
5. **Karar Hafızası (ADR):** "Neden böyle yaptık?" sorusunun cevabı `decisions.json` içinde korunur. Eski kararlar silinmez, yeni karar geldiğinde `superseded` olarak işaretlenir.
6. **Dil Standardı:** Tüm `SKILL.md` talimatları ve şablonlar **İngilizce** yazılır; ajan kullanıcıyla her aşamada **İngilizce** iletişim kurar.

---

## 2. Dizin ve Dosya Yapısı

### 2.1. Skill Reposu Yapısı (`skill-improve/`)

Skill klasör adlarının araç/CLI keşfiyle tam uyumlu olması için küçük harf `kebab-case` kullanılması önerilir:

```text
skill-improve/
├── PLAN.md                      # Bu plan dokümanı
├── templates/                   # Yeni projelere kopyalanacak başlangıç şablonları
│   ├── global-AGENTS.md         # Makine geneli evrensel kurallar taslağı
│   ├── local-AGENTS.md          # Proje bazlı kural şablonu
│   ├── plan-example.md         # plans/{id}-{slug}.md için örnek
│   └── ai-workspace/            # .taha/.ai/ başlangıç şablonları
│       ├── glossary.md
│       ├── vision.md
│       └── decisions.json
├── learn/                       # (Hazır) Repo haritası çıkaran skill
│   ├── SKILL.md
│   └── repo_map.py
├── create-vision/
│   └── SKILL.md
├── make-it-specific/
│   └── SKILL.md
├── create-test/
│   └── SKILL.md
├── add-feature/
│   └── SKILL.md
├── update-feature/
│   └── SKILL.md
├── bug-fix/
│   └── SKILL.md
├── small-change/
│   └── SKILL.md
└── review/
    └── SKILL.md
```

### 2.2. Hedef Proje İçi Çalışma Alanı (`.taha/.ai/`)

Skill'lerin çalıştığı her hedef projede aşağıdaki yapı oluşur:

```text
<target-repo>/
├── AGENTS.md                    # Projeye özel zorunlu kurallar ve komutlar
└── .taha/
    └── .ai/
        ├── repo_map.md          # `learn` çıktısı (otomatik üretilir)
        ├── vision.md            # `create-vision` çıktısı
        ├── glossary.md          # Domain terimleri sözlüğü
        ├── decisions.json       # Mimari Karar Kayıtları (ADR)
        └── plans/
            ├── 001-auth-flow.md
            └── 002-export-csv.md
```

### 2.3. Kurulum, `.taha/.ai/` Git Takibi ve `repo_map.py` Notu

* **Kurulum Modeli (v1 — Manuel):** Skill'ler bu repoda (`skill-improve/`) geliştirilir; hedef projede `.agents/skills/` altına, Global `AGENTS.md` ve Local `AGENTS.md` dosyaları ise ilgili konumlara kullanıcı tarafından **manuel** kurulur. Kurulum/dağıtım otomasyonu test ve ince ayarlardan sonra **v2** aşamasında yapılacaktır.
* **Takip Kararı:** `.taha/.ai/` klasörünün Git'e dahil edilip edilmeyeceğine proje bazında karar verilmelidir:
  * **Git'e dahil edilirse:** Takım arkadaşları veya farklı cihazlar kararları (`decisions.json`) ve planları (`plans/`) görür.
  * **Local kalacaksa:** Hedef projenin `.gitignore` dosyasına `.taha/` eklenir.
* **Teknik Not (`repo_map.py`):** Mevcut `learn/repo_map.py` içindeki `SKIP_DIRS` kümesi `{".git", ".venv", "node_modules", "__pycache__", ".nuxt", ".output"}` klasörlerini atlar. `.agents` klasörü `SKIP_DIRS` listesine **eklenmeyecektir**. `.taha` klasörünün `SKIP_DIRS` listesine eklenip eklenmeyeceği ise `.taha/` takip tercihine bağlı olarak opsiyonel bırakılmıştır (şimdilik `repo_map.py`'ye dokunulmaz).

---

## 3. Kurallar Katmanı (`AGENTS.md` ve `glossary.md`)

### 3.1. Global `AGENTS.md` (Evrensel Kodlama Standartları)
Makine genelindeki tüm projelerde geçerlidir. Context şişmesini önlemek için **maksimum ~80-120 satır** tutulmalıdır.

**İçermesi gerekenler:**
* Temel kod kalitesi ilkeleri (küçük ve tek sorumluluklu fonksiyonlar, erken return, tekrar eden mantığı soyutlama, gereksiz karmaşıklıktan kaçınma).
* Hata yönetimi felsefesi (sessizce hata yutmama, anlamlı hata mesajları).
* Dokümantasyon ve yorum yaklaşımı ("ne" yaptığını değil "neden" yaptığını açıklama, mevcut ilgisiz yorumları bozmama).
* `.taha/.ai/` çalışma disiplini: Büyük işe başlamadan önce `.taha/.ai/repo_map.md`, `vision.md` ve `decisions.json` varlığını kontrol etme; dosya yapısını tahmin etmek yerine önce `repo_map.md` okuma.

**İçermemesi gerekenler:**
* Tek bir framework'e veya dile özel uzun rehberler (bunlar proje Local `AGENTS.md` içinde olmalı).
* Proje iş terimleri veya uzun özellik listeleri.

### 3.2. Local `AGENTS.md` (Proje Kuralları)
Her hedef projenin kök dizininde bulunur.

**İçermesi gerekenler:**
* Teknoloji yığını (stack) ve klasör sorumlulukları (kısa özet).
* Çalıştırma, build, lint, typecheck ve test komutları (örn. `pnpm test`, `pytest`, `dotnet test`).
* Güvenlik / bağımlılık denetim komutu (proje diline göre `npm audit`, `pnpm audit`, `pip-audit`, `dotnet list package --vulnerable` vb. — `review` skill'i bu komutu kullanır).
* Projeye özgü kırmızı çizgiler (örn. "migration dosyalarını elle düzenleme", "API şemasını güncellemeden endpoint değiştirme").
* Varsa `.taha/.ai/glossary.md` dosyasına referans: *"Domain terimleri için `.taha/.ai/glossary.md` dosyasını referans al."*

> **Dil Notu:** `templates/` altındaki `global-AGENTS.md`, `local-AGENTS.md` ve `.taha/.ai/` başlangıç şablonları Codex ile yüksek tutarlılık için **İngilizce** hazırlanır.

### 3.3. `.taha/.ai/glossary.md` (Domain Sözlüğü)
Local `AGENTS.md` içine uzun sözlük yazmak yerine ayrı dosya tutulur. Böylece her basit soruda yüzlerce satır sözlük context'e yüklenmez.

**Önerilen format:**
```markdown
# Domain Glossary

| Terim | Kod Karşılığı / Sembol | Açıklama |
| :--- | :--- | :--- |
| Workspace | `ProjectRoot` | Kullanıcının aktif çalıştığı ana klasör |
| Plan | `.taha/.ai/plans/{id}-{slug}.md` | Onaylanmış teknik uygulama spesifikasyonu |
```

---

## 4. `.taha/.ai/` Veri Modelleri ve Şemaları

### 4.1. `vision.md` Şablonu
Projenin nihai hedefini ve sınırlarını tanımlar (`create-vision` üretir/günceller).

```markdown
# Project Vision — <Proje Adı>

- **Son Güncelleme:** YYYY-MM-DD
- **Durum:** Draft | Active | Revised

## 1. Amaç ve Çözülen Problem
Bu proje kimin hangi problemini nasıl çözer?

## 2. Hedef Kullanıcılar ve Kullanım Senaryoları
- Kullanıcı tipi 1: ...
- Temel akışlar: ...

## 3. Çekirdek Özellikler (Scope)
### Faz 1 (MVP)
- [ ] Özellik A
- [ ] Özellik B

### Gelecek Fazlar
- [ ] Özellik C

## 4. Kapsam Dışı (Non-Goals)
Bu projede özellikle yapılmayacak şeyler nelerdir?

## 5. Teknik ve UX Prensipleri
- Performans, güvenlik, offline çalışma, UI yaklaşımı vb.
```

### 4.2. `decisions.json` Şeması (ADR)
Mimari kararların kaydıdır. Eski kararlar silinmez; değiştiğinde yeni kayıt eklenir ve eskisinin `status` alanı `"superseded"` yapılır.

```json
{
  "version": 1,
  "decisions": [
    {
      "id": "ADR-001",
      "date": "2026-12-03",
      "status": "accepted",
      "superseded_by": null,
      "title": "Plan dosyalarının dosya tabanlı Markdown olarak tutulması",
      "problem": "Özellik spesifikasyonlarının hem insan hem ajan tarafından kolay okunup diff alınabilmesi gerekiyor.",
      "decision": "Planlar `.taha/.ai/plans/{id}-{slug}.md` formatında, yapılandırılmış Markdown başlıklarıyla tutulacaktır.",
      "rationale": "Markdown Git diff dostudur, versiyonlanabilir ve ek araç gerektirmeden doğrudan okunabilir.",
      "alternatives_considered": [
        "SQLite veritabanı (diff alınamaz)",
        "Tek bir dev JSON dosyası (uzun metinlerde okunabilirlik düşük)"
      ],
      "affected_areas": ["skills", ".taha/.ai/plans"],
      "plan_ids": ["001"]
    }
  ]
}
```

**Ne zaman `decisions.json`'a kayıt eklenir?**
* Veri modeli / veritabanı şeması değiştiğinde
* Yeni bir kütüphane, servis veya framework seçildiğinde
* Auth, yetkilendirme, state yönetimi veya API sözleşmesi belirlendiğinde
* Mevcut bir mimari yaklaşım değiştirildiğinde
* *Not:* Küçük UI düzenlemeleri, tekil yardımcı fonksiyonlar veya önemsiz refactor'lar için ADR oluşturulmaz (`decision_ids: []` bırakılır).

### 4.3. `plans/{id}-{slug}.md` Şeması
Her somut iş paketinin spesifikasyonudur (`make-it-specific` üretir, `update-feature` günceller). Büyük işler `part_no` ile birden fazla parçaya bölünebilir (`003-auth-part-1.md`, `003-auth-part-2.md` veya aynı plan içinde parça numaraları).

```markdown
---
id: "001"
slug: "user-authentication"
title: "Kullanıcı Girişi ve Oturum Yönetimi"
status: "draft" # draft | in_progress | completed | archived
part_no: "1/2"
decision_ids:
  - "ADR-001"
  - "ADR-004"
created_at: "2026-12-03"
updated_at: "2026-12-03"
---

# 001 — Kullanıcı Girişi ve Oturum Yönetimi (Part 1/2)

## Amaç
Kısa iş özeti ve `vision.md` ile ilişkisi.

## Etkilenecek Dosyalar (Target Files)
- `src/auth/login.ts` (yeni)
- `src/routes/index.ts` (güncelleme)

## Kapsam Dışı (Non-Goals)
- OAuth / Sosyal medya girişi bu parçada yapılmayacaktır.

## Yapılacak İş (Implementation Steps)
1. ...
2. ...

## Yazılacak Testler (Test Spec)
- Geçerli bilgilerle giriş -> 200 ve token döner.
- Hatalı şifre -> 401 döner, brute-force sayacı artar.

## Kabul Kriterleri (Acceptance Criteria)
- [ ] Tüm yeni ve mevcut testler geçer.
- [ ] Build hatasız tamamlanır.
```

---

## 5. Skill Kataloğu ve Detaylı Davranış Kuralları

Her `SKILL.md` dosyasının YAML frontmatter (`name` ve `description`) alanı **İngilizce** ve net yazılmalıdır; ajan hangi skill'i açacağına bu açıklamaya göre karar verir. Her `description` içinde **"When to use"** ve gerekirse **"When not to use"** bilgisi açıkça yer almalıdır.

> **v1 Uygulama Kuralları (Tüm Skill'ler İçin Geçerli):**
> * **Dil:** `SKILL.md` yönergeleri **İngilizce**, tüm kullanıcı iletişimi **İngilizce** olur.
> * **Bağımsız Çalışma (Otomatik Tetikleme Yok):** v1'de skill'ler birbirini otomatik tetiklemez (`learn`, `create-test`, `make-it-specific` vs. kullanıcı tarafından manuel çağrılır).
> * **Zorunlu Kapı Yok:** `.taha/.ai/vision.md` veya `plans/{id}-{slug}.md` dosyası henüz yoksa skill hata verip işi durdurmaz; varsa okur ve uygular, yoksa kullanıcının verdiği bağlamla devam eder.
> * **Computer Use Tanımı:** Codex'in kullanıcının bilgisayarını veya tarayıcıyı (browser) kontrol ederek arayüz/ekran doğrulaması yapmasıdır. "Computer use yok" denilen durumlarda bilgisayar/browser kontrolüne girilmez; yalnızca mevcut/yazılan testler, CLI komutları ve build çalıştırılır.

### 5.1. `learn` (Mevcut)
* **Amaç:** Hedef Git reposunun statik dosya, sembol ve bağlantı haritasını `.taha/.ai/repo_map.md` olarak üretmek.
* **Girdi:** Hedef repo yolu (varsayılan: CWD Git kökü).
* **Akış:** `repo_map.py` çalıştırılır -> `.taha/.ai/repo_map.md` yazılır -> dosya ve bağlantı sayısı raporlanır.
* **Not:** `.agents` klasörü `SKIP_DIRS` listesine eklenmez.

### 5.2. `create-vision`
* **Amaç:** Henüz kodlamaya geçmeden, kullanıcıyla sohbet ederek projenin nihai vizyonunu netleştirmek ve `.taha/.ai/vision.md` dosyasını oluşturmak/güncellemek.
* **Tetikleme:** "Proje vizyonu oluşturalım", "uygulamanın son hali ne olacak netleştirelim" istendiğinde.
* **Girdiler:** Kullanıcı fikirleri + varsa `.taha/.ai/repo_map.md` ve `.taha/.ai/glossary.md`.
* **Akış:**
  1. Mevcut `vision.md` veya `repo_map.md` varsa oku.
  2. Kullanıcıya yapılandırılmış netleştirici sorular sor (problem, hedef kitle, MVP özellikleri, kapsam dışı maddeler, teknik kısıtlar).
  3. Belirsizlik kalmayınca `vision.md` taslağını sun ve onay al.
  4. Onay sonrası `.taha/.ai/vision.md` dosyasını yaz; yeni domain terimleri çıktıysa `.taha/.ai/glossary.md` dosyasına ekle.
* **Kısıt:** Bu skill kod yazmaz, sadece vizyon ve gereksinim çerçevesi çıkarır.

### 5.3. `make-it-specific`
* **Amaç:** Yeni eklenecek bir özelliği veya büyük değişikliği; varsa `repo_map.md`, `vision.md`, `glossary.md` ve geçmiş `decisions.json` kayıtlarına bakarak uçtan uca netleştirmek, parçalara bölmek ve uygulanabilir plana dönüştürmek.
* **Girdiler:** Kullanıcının talebi + varsa `.taha/.ai/repo_map.md`, `.taha/.ai/vision.md`, `.taha/.ai/decisions.json`, `.taha/.ai/glossary.md`.
* **Akış:**
  1. `.taha/.ai/` altındaki mevcut bağlam dosyalarını (`repo_map.md`, `vision.md`, `decisions.json`, `glossary.md`) varsa oku; yoksa engelleme, eksik bağlamı not et. *(v1'de `learn` otomatik tetiklenmez.)*
  2. Mevcut kararlar veya vizyonla çelişki varsa tespit et.
  3. Kullanıcıya belirsiz noktalar, edge-case'ler ve mimari tercihler hakkında soru sor. (Netleşmeden plan yazma!)
  4. İş büyükse mantıklı parçalara böl (`part_no`, ayrı plan dosyaları: `003-slug-part-1.md`, `003-slug-part-2.md`).
  5. Mimari bir karar alındıysa `decisions.json`'a yeni ADR ekle (`plan_ids` ile ilişkilendir).
  6. `.taha/.ai/plans/{id}-{slug}.md` plan dosyasını oluştur.
* **Çıktı:** Plan dosyası + (gerekliyse) güncellenmiş `decisions.json`. Kod değişikliği yapılmaz.

### 5.4. `create-test`
* **Amaç:** Kodlama önyargısından (confirmation bias) uzak şekilde, yalnızca plan (`{id}-{slug}.md`), `decisions.json` ve mevcut test yapısına bakarak testleri yazmak.
* **Neden Ayrı Bir Skill?** Kodu yazan ajan kendi bug'ına göre test yazma eğilimindedir. `create-test` ayrı bir adım olarak çalıştırıldığında testler gerçek spesifikasyona (`Test Spec` + `Acceptance Criteria`) sadık kalır.
* **Akış:**
  1. İlgili `.taha/.ai/plans/{id}-{slug}.md` ve `decisions.json` kayıtlarını varsa oku (yoksa kullanıcı isteğini temel al).
  2. Local `AGENTS.md` içindeki test framework'ünü, klasör konvansiyonunu ve test komutunu tespit et.
  3. Mevcut benzer test dosyalarından stil referansı al.
  4. Planın "Test Spec" ve "Acceptance Criteria" maddelerini (veya istenen senaryoları) kapsayan testleri yaz.
  5. Testleri çalıştır (`computer use` kullanılmaz):
     * TDD modunda (kod henüz yazılmamışsa): Testlerin beklenen şekilde başarısız olduğunu (Red) doğrula.
     * Kod sonrası modda: Testlerin geçtiğini (Green) doğrula.

### 5.5. `add-feature`
* **Amaç:** İstenen (veya `{id}-{slug}.md` planında tanımlanan) özelliği koda dökmek ve testlerle doğrulamak.
* **Girdi:** İlgili `.taha/.ai/plans/{id}-{slug}.md` (varsa), `decisions.json` (varsa), Local `AGENTS.md` ve kullanıcı talebi. *(v1'de plan yoksa durdurmaz, doğrudan talebe göre ilerler.)*
* **Akış (`create-test` ile bağımsız ve uyumlu akış):**
  1. Varsa plan dosyasını (`{id}-{slug}.md`), ilgili ADR'leri (`decisions.json`) ve Local `AGENTS.md` kurallarını oku.
  2. Öncesinde manuel olarak `create-test` çalıştırılmışsa projedeki yeni yazılmış testleri tespit et ve referans al; `create-test` çalıştırılmadıysa mevcut test konvansiyonuna uygun temel doğrulama testlerini ekle (veya planın test maddelerini karşıla).
  3. Plan adımlarına/isteğe sadık kalarak özelliği implemente et (kapsam dışına çıkma).
  4. Tüm ilgili testleri ve build'i çalıştır (**`computer use` kullanılmaz** — bilgisayar/tarayıcı kontrolü olmadan sadece test ve build koşulur).
  5. *(v1'de `learn` otomatik çalıştırılmaz; yeni dosya eklendiyse/silindiyse kullanıcıya İngilizce raporda `learn` çalıştırması önerilir.)*
  6. Plan dosyası varsa `status` değerini `completed` (parçalı işte yalnızca tamamlanan parça dosyasını) olarak güncelle.

### 5.6. `update-feature`
* **Amaç:** Mevcut bir özelliği değiştirmek veya genişletmek; varsa eski plan ve karar kayıtlarını güncel tutmak.
* **Akış:**
  1. İlgili eski planı `.taha/.ai/plans/` içinde ara (başlık, slug veya etkilenen dosya eşleşmesiyle) ve varsa bağlı `decisions.json` kayıtlarını oku.
  2. Değişikliğin mimari bir kararı değiştirip değiştirmediğini kontrol et:
     * Değiştiriyorsa `decisions.json` içinde eski ADR'yi `"superseded"` yapıp `superseded_by` ile yeni ADR'yi ekle.
  3. Varsa mevcut `{id}-{slug}.md` planını güncelle (veya büyük revizyonsa yeni parça ekle). Tek dosyalı bir plan bölünürse ilk dosya `{id}-{slug}.md` adını korur. Yeni parçayı `{id}-{slug}-part-2.md` olarak ekle ve serideki bütün `part_no` değerlerini güncelle.
  4. Mevcut etkilenen testleri güncelle ve yeni davranış için test senaryolarını ekle.
  5. Yeni davranışı implemente et.
  6. Testleri ve build'i çalıştır (**`computer use` varsayılan olarak kapalıdır**; yalnızca görsel regresyon riski yüksek UI işlerinde kullanıcı isterse açılır).
  7. *(v1'de `learn` otomatik çalıştırılmaz; dosya yapısı değiştiyse kullanıcıya İngilizce raporda bilgi verilir.)*

### 5.7. `bug-fix`
* **Amaç:** Bir hatayı önce yeniden üreterek (reproduce) kök nedenini bulmak, çözmek ve regresyon olmadığından emin olmak.
* **Ortam Bazlı Yeniden Üretim:**
  Her hata bilgisayar/tarayıcı kontrolü gerektirmez. Skill ortama ve kullanıcı tercihine göre dallanmalıdır:
  * **UI / Frontend / Masaüstü hatası ise (varsayılan olarak `computer use`):** Bilgisayar/tarayıcı kontrolü (`computer use`) ile hatayı canlı ortamda yeniden üret -> düzelt -> test + build çalıştır -> `computer use` ile arayüzde hatanın çözüldüğünü doğrula.
  * **Backend / API / CLI / Kütüphane hatası ise (veya UI için `computer use` kapalı ya da kullanılamıyorsa):** Bilgisayara/tarayıcıya erişmeden hatayı yeniden üreten başarısız bir unit/integration test veya CLI/HTTP isteği yaz -> düzelt -> yalnızca mevcut/yazılan testleri ve build'i çalıştır.
* **Ortak Akış:**
  1. İlgili modülle ilişkili `.taha/.ai/plans/{id}-{slug}.md` veya `decisions.json` varsa oku (özelliğin kasıtlı davranışını bozmamak için).
  2. Hatayı yeniden üret (repro).
  3. Kök nedeni düzelt; kalıcı regresyon testi ekle.
  4. Test suite + Build çalıştır (UI yeniden üretiminde `computer use` kullanıldıysa aynı adımlarla doğrula).
  5. Hata eski bir plandaki yanlış varsayımdan kaynaklandıysa ilgili plan/ADR'ye kısa not düş.

### 5.8. `small-change` (Hızlı Şerit / Fast Lane)
* **Amaç:** Plan/ADR/kapsamlı test döngüsü gerektirmeyen çok küçük düzenlemeleri hızlıca yapmak.
* **Kapsam Sınırı:**
  * İzin verilenler: Metin/çeviri düzenlemesi, küçük CSS/stil ayarı, basit config değişikliği, tek dosyada ufak isimlendirme/refactor, tek satırlık bariz typo/label düzeltmesi.
  * **Eskalasyon Kuralı:** Değişiklik 2-3 dosyadan fazlasına yayılıyorsa, iş mantığı/veri modeli/API değişiyorsa, kök neden analizi gerektiriyorsa veya yeni bir davranış ekleniyorsa `small-change` **durur** ve kullanıcıya hangi skill ile (`update-feature`, `add-feature` veya `bug-fix`) devam etmesi gerektiğini İngilizce raporlar (otomatik başka skill tetiklemez).
* **Akış:**
  1. Varsa ilgili `{id}-{slug}.md` veya `repo_map.md`'den bağlamı hızlıca kontrol et.
  2. Değişikliği yap.
  3. Yeni test yazma ve tam test suite koşma **yoktur**; syntax/type hatası bırakmamak için hafif bir kontrol (lint/typecheck) veya build kontrolü yapılabilir (**`computer use` yoktur**).

### 5.9. `review`
* **Amaç:** Değişiklikleri birleştirmeden/commit etmeden önce bağımsız bir kalite ve güvenlik kapısı çalıştırmak. v1'de takip edilen dosyaları, mevcut kullanıcı dosyalarını, Git indeksini ve ref'lerini ve `.taha/.ai/` dosyalarını korur.
* **Tetikleme:** İş bittiğinde kullanıcı tarafından manuel çağrılır (**`computer use` kullanılmaz**).
* **Kontrol Kapsamı ve Akış:**
  1. `git status` ve `git diff` (staged + unstaged veya hedef branch'e göre) incele.
  2. Değişiklikleri şu 4 referansa göre denetle:
     * **Global & Local `AGENTS.md`:** Kodlama standartları ve proje yasaklarına uyulmuş mu?
     * **Aktif `{id}-{slug}.md` Planı (varsa) ve Kullanıcı İsteği:** Sonuç gerçekten istenen davranışı karşılıyor mu (`outcome check`), kabul kriterleri sağlanmış mı, kapsam dışı (`non-goals`) taşma var mı?
     * **`decisions.json` (varsa):** Mevcut mimari kararlarla çelişen bir yaklaşım var mı?
     * **Güvenlik, Kalite ve Kenar Durumlar:** Sızdırılmış secret, eksik hata kontrolü, ölü kod, regresyon riski veya açık bug var mı?
  3. Doğrulama komutlarını Local `AGENTS.md` tanımlarına göre çalıştır. İncelenen anlık görüntü mevcut çalışma dizinindeyse standart test ve build komutlarını orada çalıştırabilirsin. Git tarafından yok sayılan normal çıktı ve önbellekler oluşturulabilir. Korunan dosyalara veya depo dışına yazabilecek komutların çıktılarını yönlendir ya da yalıtılmış kopya kullan. Farklı bir anlık görüntü inceleniyorsa doğrulamayı o anlık görüntünün yalıtılmış kopyasında çalıştır.
     * **Testler & Regresyon Kontrolü** (test suite)
     * **Type Check & Build Check**
     * **Güvenlik / Bağımlılık Taraması (Security Check):** Projenin diline uygun ve Local `AGENTS.md`'de belirtilen komutla çalıştırılır (örn. `npm audit`, `pnpm audit`, `pip-audit`, `dotnet list package --vulnerable`; komut tanımlı değilse bunu raporda belirt ve statik güvenlik incelemesi yap).
  4. Dosya eklenip silindiyse `.taha/.ai/repo_map.md` güncelliğini kontrol et *(v1'de `learn` çalıştırmaz; yalnızca kullanıcıya `learn` çalıştırmasını önerir)*.
  5. Bulguları önem derecesine göre (`Critical`, `Warning`, `Note`) **İngilizce** raporla. *(v2'de review onayı sonrası `learn` otomatik tetiklenecektir.)*

---

## 6. Uçtan Uca İş Akışı ve Karar Tablosu

### 6.1. Skill'ler Arası Yaşam Döngüsü

> **Not:** v1'de aşağıdaki oklar otomatik zincirleme değildir; kullanıcı her adımı kendi senaryosuna göre manuel tetikler. Otomatik tetikleme v2'de aktif edilecektir.

```mermaid
flowchart TD
    V["create-vision -> vision.md"] --> M
    L["learn -> repo_map.md"] --> M
    M["make-it-specific -> plans/id-slug.md + decisions.json"] --> D{"İşin Türü Nedir?"}
    D -->|"Yeni Özellik"| AF["add-feature"]
    D -->|"Özellik Güncelleme"| UF["update-feature"]
    D -->|"Hata Çözümü"| BF["bug-fix"]
    D -->|"Ufak Müdahale"| SC["small-change"]
    AF -.->|"v1: Manuel / v2: Oto Test"| CT["create-test"]
    UF -.->|"v1: Manuel / v2: Oto Test"| CT
    AF --> R["review (test + build + type + security)"]
    UF --> R
    BF --> R
    R -.->|"v2: Onay sonrası oto"| L
```

### 6.2. Hangi Durumda Hangi Skill?

| Senaryo | Kullanılacak Skill | Plan (`{id}-{slug}.md`) | Test Yazımı | Test & Build Koşma | Computer Use |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Repo yapısını çıkarma / güncelleme | `learn` | Hayır | Hayır | Hayır | Hayır |
| Projenin genel hedefini belirleme | `create-vision` | Hayır (`vision.md`) | Hayır | Hayır | Hayır |
| Yeni bir işi netleştirip planlama | `make-it-specific` | Üretir | Spec yazar | Hayır | Hayır |
| Sıfırdan özellik geliştirme | `add-feature` (isteğe bağlı önce `create-test`) | Varsa okur | Evet / Mevcutsa kullanır | Evet | Hayır |
| Mevcut özelliği değiştirme | `update-feature` | Varsa günceller | Günceller | Evet | Opsiyonel (UI) |
| Bug çözme (UI) | `bug-fix` | Varsa okur | Regresyon testi | Evet | Varsayılan olarak evet (yeniden üretim + doğrulama) |
| Bug çözme (Backend / CLI / computer use kapalı) | `bug-fix` | Varsa okur | Regresyon testi | Evet | Hayır (Test/CLI) |
| Küçük metin / CSS / config ayarı | `small-change` | Varsa okur | Hayır | Sadece hafif lint/yok | Hayır |
| Sadece test üretme | `create-test` | Varsa okur | Evet | Evet (doğrulama) | Hayır |
| Commit / PR öncesi son kontrol | `review` | Varsa kontrol eder | Hayır | Evet (+ Security Audit) | Hayır |

---

## 7. Netleşen Tasarım Kararları ve v2 Otomasyon Backlog'u

### 7.1. v1 İçin Netleşen Kararlar
1. **Hedef Ortam ve Kurulum:** Skill'ler ilk aşamada **Codex** ile kullanılacak ve proje lokalinde `.agents/skills/` altına (Global/Local `AGENTS.md` ile birlikte) **manuel** kurulacaktır.
2. **Dil Standardı:** Tüm `SKILL.md` dosyaları ve `templates/` şablonları **İngilizce**, tüm kullanıcı iletişimi **İngilizce** olacaktır.
3. **Manuel Orkestrasyon (v1):** Skill'ler arası otomatik tetikleme yoktur; `vision.md` veya plan dosyası eksikse durdurucu hata verilmez (varsa okunur, yoksa talebe göre ilerlenir).
4. **Computer Use Sınırı:** Bilgisayar veya tarayıcı kontrolünü ifade eder; `computer use` kapalı olduğunda ajan yalnızca mevcut/yazılan otomatik testleri, CLI komutlarını ve build'i çalıştırır.
5. **`review` Kapsamı ve Güvenlik:** `review` proje dosyalarını ve Git durumunu koruyarak test, build, typecheck, regresyon ve sonuç kontrollerini ve Local `AGENTS.md` içinde tanımlanan güvenlik denetimini çalıştırır. Standart yok sayılan çıktılara izin verir. `learn` manuel çağrılır.
6. **`SKIP_DIRS`:** `learn/repo_map.py` içindeki `SKIP_DIRS` listesine `.agents` **eklenmeyecektir**.

### 7.2. v2 Backlog (Manuel Testler Sonrası Eklenecekler)
* **Kurulum / Bootstrap Otomasyonu:** Skill'leri ve `AGENTS.md` / `.taha/.ai/` şablonlarını yeni projelere otomatik kuran betik veya `init` skill'i.
* **Skill'ler Arası Otomatik Tetikleme:** `make-it-specific` -> `learn`, `add-feature`/`update-feature` -> `create-test` (izole subagent olarak) ve `review` onayı sonrası otomatik `learn` tetiklenmesi.
* **Zorunlu Ön-Koşul Kapıları:** `vision.md` ve plan dosyası olmadan `add-feature` başlatılamaması gibi sıkı kontroller.
* **Plan Arama / İndeksleme & Bayat Harita Kontrolü:** Çok sayıda plan biriktiğinde otomatik index/arama ve `repo_map.md` için commit hash tabanlı bayatlık tespiti.

---

## 8. Uygulama Yol Haritası (Adım Adım İnşa Sırası)

### v1 — Temel Skill Seti ve Manuel Test
1. **Faz 1 — Şablonlar (`templates/`):**
   * `templates/global-AGENTS.md`, `templates/local-AGENTS.md` (security audit ve test komut alanlarıyla), `templates/ai-workspace/` (`glossary.md`, `vision.md`, `decisions.json`) ve `templates/plan-example.md` dosyalarının İngilizce olarak oluşturulması.
2. **Faz 2 — Keşif ve Planlama Skill'leri:**
   * `create-vision/SKILL.md` yazımı.
   * `make-it-specific/SKILL.md` yazımı (soru sorma disiplini, parçalama ve ADR üretim kurallarıyla; v1'de otomatik `learn` tetiklemeden).
3. **Faz 3 — Test ve Özellik Geliştirme Skill'leri:**
   * `create-test/SKILL.md` yazımı.
   * `add-feature/SKILL.md` ve `update-feature/SKILL.md` yazımı (manuel akışa uygun, esnek ön-koşullu, `computer use` sınırlarıyla).
4. **Faz 4 — Hızlı Müdahale, Hata Çözümü ve Kalite Kapısı:**
   * `small-change/SKILL.md` (eskalasyon bildirim sınırlarıyla).
   * `bug-fix/SKILL.md` (`computer use` açık UI vs kapalı test/CLI dallanmasıyla).
   * `review/SKILL.md` (diff + plan/ADR + test/build/type/security audit + İngilizce raporlama).
5. **Faz 5 — Codex Üzerinde Manuel Saha Testi:**
   * Hazırlanan skill'lerin hedef projede `.agents/skills/` altına manuel kurulup tek tek test edilmesi ve sürtünme noktalarının tespit edilmesi.

### v2 — Otomasyon ve Agentic Orkestrasyon (Sonraki Aşama)
6. **Faz 6 — İyileştirme ve Otomasyon:**
   * Saha testinden gelen bulgulara göre skill'lerin revize edilmesi, otomatik skill zincirlemelerinin (`review` -> `learn`, `add-feature` -> `create-test` vb.), zorunlu plan kapılarının ve kurulum otomasyonunun eklenmesi.
