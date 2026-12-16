# Final doğrulama kaydı

CI doğrulaması: 15 Aralık 2026, GitHub Actions Ubuntu ortamı. Yerel Docker provası ayrıca 15-16 Aralık 2026 tarihinde Apple Silicon Mac'te tamamlandı; ayrıntılar DEMO_RESULTS.md içindedir.

## Başarılı kontroller

Kaynak/test PR'ı: https://github.com/Yigitcecens/sis-project/pull/19  
CI: https://github.com/Yigitcecens/sis-project/actions/runs/49580225165

- C++17 uygulaması libpqxx 6.4 ile derlendi.
- CTest birim testi başarılı; birim çalıştırıcısı 40 kontrol içerir.
- Native PostgreSQL entegrasyonunda 18 senaryo geçti.
- Docker wrapper entegrasyonunda 18 senaryodan 17'si geçti; bağlantı-kesinti kontrolü native CI'da çalıştığı için burada atlandı.
- CRUD, benzersizlik, girdi doğrulama, SQL benzeri metnin parametre olarak saklanması, Unicode, transaction rollback ve eşzamanlı kısmi güncelleme doğrulandı.
- ShellCheck bütün Bash betikleri ve sis wrapper'ı için başarılı.
- 11 simülasyon kontrolü başarılı: hata temizliği, DB hazırlığı zaman aşımı, kaynak sahipliği, literal .env ve kilit davranışı dâhil. Simülasyon, gerçek Docker kontrolünün yerine kullanılmadı.
- Gerçek Docker testi: iki kez start/stop/reset, aynı konteynerlerin tekrar kullanılması, stop/start ile verinin korunması ve reset sonrasında eski verinin bulunmaması başarılı.
- Sekiz sayfalık sunum PDF'i yeniden üretildi ve bütün sayfalar görsel olarak kontrol edildi.

## Yayın

15 Aralık 2026 tarihinde main sürümü `2a7dca88a4c836b5fc31a8e41778b344ed4949f0` üzerinden final imajı yayımlandı.

- Main CI: https://github.com/Yigitcecens/sis-project/actions/runs/49583227076 — başarılı.
- Yayın ve anonim erişim kontrolü: https://github.com/Yigitcecens/sis-project/actions/runs/49583430185 — başarılı.
- İmaj: `yigitcecens/sis-project-app:v1.0`; `latest` aynı manifesti gösterir.
- Manifest digest: `sha256:1f610aa847a75daef892f6cd6d3cf329ffe4d09eecf012354da6f15eb60ed940`.
- Docker Hub: https://hub.docker.com/r/yigitcecens/sis-project-app
- GitHub release: https://github.com/Yigitcecens/sis-project/releases/tag/v1.0.2

Yayın öncesi gerçek Docker CRUD/rollback, kalıcılık ve reset kontrolleri tekrar başarılı geçti. Ardından kimlik doğrulaması olmayan ayrı Docker yapılandırmasıyla final manifestine erişildi. Yayın sonrası eklenen sonuç belgeleri uygulama kodunu, Dockerfile'ı, betikleri veya testleri değiştirmez. İngilizce sunum ve konuşma notları 15 Aralık 2026 tarihinde v1.0.1 belge düzeltmesine eklendi. Sade İngilizce sunuma kendi kodumuzun küçük görüntüleri ve gerçek test çıktısı 16 Aralık 2026 tarihinde eklendi. Final ZIP, v1.0.2 etiketinin dosyalarıyla eşleştirilir. Uygulama imajı v1.0 olarak kalır; uygulama kodu değişmedi.

## Sunum ve gönderim

Otomatik CI, kişisel canlı demo provası değildir. Sunum ortamında DEMO.md sırasını önceden çalıştırmak ve kodu açıklayabilmek gerekir. Blackboard gönderimi ile sunum katılımını öğrenci tamamlar.
