# Gereksinim karşılıkları

| Gereksinim | Karşılığı |
|---|---|
| C++11 veya üstü CLI | C++17, src/ ve include/sis/ |
| PostgreSQL/libpqxx | src/database.cpp, libpqxx 6.4 |
| CRUD ve öğrenci alanları | CLI parser, Student modeli, Database yöntemleri |
| Transaction/rollback | pqxx::work, commit ve rollback-demo |
| Doğrulama/hata/logging | validation.cpp, main.cpp, çıkış kodları |
| Ubuntu ve resmî PostgreSQL imajı | Çok aşamalı Dockerfile, postgres:latest |
| Özel ağ ve kalıcı volume | scripts/start.sh, internal bridge ve named volume |
| Tekrar çalıştırılabilir betikler | start/stop/reset, sahiplik kontrolü, kilit ve trap |
| DB hazırlığı | pg_isready TCP döngüsü ve migrate/--db-check |
| Beş yönetim betiği | start.sh, stop.sh, reset.sh, status.sh, push.sh |
| Ortam ayarı | .env.example, literal parser, .gitignore |
| Docker Compose yasağı | Compose dosyası ve çağrısı yok |
| Birim/entegrasyon testleri | 40 birim kontrolü, 18 gerçek DB senaryosu |
| ShellCheck ve yeşil CI | .github/workflows/ci.yml; sonuçlar VERIFICATION.md |
| Kalıcılık ve reset testi | scripts/verify-docker.sh |
| Public Docker Hub imajı | yigitcecens/sis-project-app; yayın sonucu VERIFICATION.md |
| main/develop, commit/PR/inceleme | GitHub geçmişi, docs/PROCESS.md |
| Issues, Wiki, Projects | README bağlantıları ve gerçek görev kayıtları |
| README/INSTALL/MANUAL | Kök dizindeki belgeler |
| LICENSE ve .gitignore | Kök dizindeki dosyalar |
| Release v1.0 | GitHub sürüm etiketi; sonuç VERIFICATION.md |
| Sunum/demo/Q&A | presentation.pdf, DEMO.md, QA.md, SLIDE_NOTES.md |
| Blackboard | Final ZIP ve bağlantılar öğrenci tarafından gönderilir |
| Canlı sunum ve açıklama | 22-29 Aralık; öğrenci katılımı/provası gerekir |

Final son teslimi 18 Aralık 2026'dır. Yönergedeki değerlendirme: GitHub süreçleri 20, Bash/Docker 15, C++/DB/testler 25, CI/Docker Hub/belgeler 10, sunum/canlı demo 30 puan. Geç teslim üst sınırı 50; sunuma katılmamak 0 puandır.
