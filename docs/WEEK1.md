# İlk hafta ilerleme notu

Şefik Yiğit Çeçen - 230304052  
İlk kontrol: 2 Aralık 2026  
Hazırlanma tarihi: 1 Aralık 2026

## Tamamlananlar

- Okul e-postasıyla GitHub hesabı açıldı ve e-posta doğrulandı.
- Proje deposu, main/develop dalları ve özellik dalı oluşturuldu.
- Üç aşamalı iş planı hazırlandı.
- C++ başlangıç uygulaması, öğrenci modeli ve CMake derlemesi eklendi.
- İlk Dockerfile ve ortam ayarı örneği hazırlandı.
- start.sh ve stop.sh iskeletleri eklendi.
- GitHub Projects panosu oluşturuldu.
- Üç issue açıldı; ilk hazırlık görevi tamamlandı.
- Beş geliştirme commiti iki PR üzerinden ana dala alındı.
- Depo Public yapıldı; Wiki ilerleme notu yayımlandı.
- Ubuntu tabanlı Docker geliştirme ortamı ve Dev Container ayarı eklendi.

## Kontroller

Bash sözdizimi ve yardım çıktıları yerelde kontrol edildi. GitHub Actions üzerinde Ubuntu C++ derlemesi, --help/--version çıktıları ve ShellCheck başarılı geçti.

Docker kontrolünde eksik `make` paketi bulundu ve Dockerfile'a eklendi. Düzeltmeden sonra Ubuntu üzerinde C++ derlemesi, ShellCheck, Docker imajı derlemesi, konteyner içinde --help/--version ve libpqxx geliştirme paketi kontrolü başarılı geçti.

Başarılı ortam kontrolü: https://github.com/Yigitcecens/sis-project/actions/runs/46550344953

Bu sonuç GitHub Actions ortamında doğrulandı; yerel Mac'e Docker kurulmuş olduğu anlamına gelmez. `.devcontainer/devcontainer.json` aynı geliştirme ortamının tekrar açılması için hazırdır. Bu sürüm başlangıç iskeletidir; PostgreSQL bağlantısı ve CRUD işlemleri sonraki aşamalarda tamamlanacak.

## Bağlantılar

- Depo: https://github.com/Yigitcecens/sis-project
- Proje panosu: https://github.com/users/Yigitcecens/projects/1
- Geliştirme PR'ı: https://github.com/Yigitcecens/sis-project/pull/4
- Ana dala aktarım: https://github.com/Yigitcecens/sis-project/pull/5
- Ortam doğrulaması ve düzeltmesi: https://github.com/Yigitcecens/sis-project/pull/7
- Wiki: https://github.com/Yigitcecens/sis-project/wiki

## İlk kontrol için kalan hesap işlemi

Docker Hub hesabının okul e-postasıyla oluşturulması ve doğrulanması henüz tamamlanmadı. Bu hesap işlemi bitmeden ilk hafta şartlarının tamamı karşılandı denemez. Uygulama imajının yayımlanması ikinci hafta planındadır.

## Sonraki haftalar

- Docker ağı, kalıcı volume ve PostgreSQL başlatma adımlarını tamamlamak.
- libpqxx bağlantısı, CRUD ve uygulama testlerini eklemek.
