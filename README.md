# Student Information System

Şefik Yiğit Çeçen — 230304052

C++ ve PostgreSQL kullanan Sistem Programlama dönem projesi. Konteynerler Bash betikleriyle yönetiliyor; Docker Compose kullanılmıyor.

## İkinci hafta — 9 Aralık 2026

Bu sürüm uygulama ve PostgreSQL konteynerlerini aynı özel Docker ağında çalıştırır. PostgreSQL verisi kalıcı volume'de tutulur. `start.sh` veritabanı hazır olduktan sonra C++ uygulamasının bağlantısını kontrol eder. Öğrenci CRUD komutları final aşamasında eklenecek.

```bash
cp .env.example .env
# .env içindeki POSTGRES_PASSWORD değerini değiştir.
./scripts/start.sh
./scripts/status.sh
docker exec sis-project-app sis --db-check
./scripts/stop.sh
```

`stop.sh` konteynerleri ve ağı kaldırır, veri volume'ünü korur. `start.sh` tekrar çalıştırıldığında aynı kaynakları kullanır; durdurulmuş konteynerleri yeniden başlatır. Uygulama imajı değişirse uygulama konteyneri yenilenir.

## Belgeler

- [Kurulum](INSTALL.md)
- [Kullanım](MANUAL.md)
- [İş planı](docs/PLAN.md)
- [İlk hafta raporu](docs/WEEK1.md)
- [İkinci hafta raporu](docs/WEEK2.md)

## Bağlantılar

- Depo: https://github.com/Yigitcecens/sis-project
- Projects: https://github.com/users/Yigitcecens/projects/1
- Wiki: https://github.com/Yigitcecens/sis-project/wiki
- GitHub Actions: https://github.com/Yigitcecens/sis-project/actions
- Docker Hub uygulama imajı adresi: https://hub.docker.com/r/yigitcecens/sis-project-app

`v0.2` ve `latest` etiketleri yayımlandı; anonim erişim kontrolü başarılı.

```bash
docker pull yigitcecens/sis-project-app:v0.2
docker run --rm yigitcecens/sis-project-app:v0.2 --help
```

İlk yayın imajı Linux/amd64 içindir. `start.sh` uygulamayı çalıştığı bilgisayarda yerel olarak derler.

## Kontroller

```bash
./scripts/verify-docker.sh
```

Bu komut ayrı bir test adı altında gerçek konteynerler oluşturur. Tekrarlanan başlatma/durdurma, ağ izolasyonu, libpqxx bağlantısı, yanlış parola ve veri kalıcılığı kontrol edilir. Yalnızca test kaynakları temizlenir. Mevcut proje verisine dokunulmaz.

CI aynı kontrolleri Ubuntu üzerinde çalıştırır. Hesap şifreleri ve `.env` depoya eklenmez.
