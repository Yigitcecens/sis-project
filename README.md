# Student Information System

Şefik Yiğit Çeçen - 230304052

Sistem Programlama dönem projesi için C++ ile bir öğrenci bilgi sistemi geliştirilecek. Uygulama PostgreSQL kullanacak ve Docker konteynerlerinde çalışacak. Konteynerler Bash betikleriyle yönetilecek; Docker Compose kullanılmayacak.

## İlk hafta

Bu aşamada proje planı, C++ başlangıç uygulaması, derleme dosyası ve kurulum belgeleri bulunuyor. `start.sh` ve `stop.sh` henüz iskelet halinde. Veritabanı bağlantısı ve öğrenci ekleme/listeleme/güncelleme/silme işlemleri sonraki aşamalarda eklenecek.

```bash
cmake -S . -B build
cmake --build build
./build/sis --help
```

Kurulum: [INSTALL.md](INSTALL.md)  
Kullanım: [MANUAL.md](MANUAL.md)  
İş planı: [docs/PLAN.md](docs/PLAN.md)  
İlerleme notu: [docs/WEEK1.md](docs/WEEK1.md)

## Planlanan yapı

- `src/` ve `include/`: C++ uygulaması
- PostgreSQL: öğrenci kayıtları ve transaction yönetimi
- Docker: uygulama ve veritabanı için ayrı konteynerler
- Bash: ağ, volume ve konteynerlerin yönetimi
- GitHub Actions: derleme ve testler

İlk CI akışı C++ iskeletini derler ve Bash dosyalarını ShellCheck ile kontrol eder. Veritabanı ve Docker entegrasyon testleri, ilgili kod tamamlandığında eklenecek.

Depo: https://github.com/Yigitcecens/sis-project

Proje panosu: https://github.com/users/Yigitcecens/projects/1

## Sonraki işler

Önce Docker ağı, kalıcı volume ve PostgreSQL başlatma adımları tamamlanacak. Ardından libpqxx bağlantısı, CRUD komutları, doğrulama, logging ve testler eklenecek. Docker Hub imajı henüz yayımlanmadı.
