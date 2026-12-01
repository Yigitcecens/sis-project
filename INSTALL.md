# Kurulum

Ubuntu 22.04 için derleme araçları:

```bash
sudo apt-get update
sudo apt-get install -y g++ cmake pkg-config libpqxx-dev shellcheck
cmake -S . -B build
cmake --build build
./build/sis --help
```

macOS veya Windows'ta Docker kullanılabilir. Windows için Bash komutları WSL üzerinden çalıştırılmalıdır.

## İlk Docker imajı

Docker kurulu ve açık bir bilgisayarda:

```bash
docker build -t sis-project-app:dev .
docker run --rm sis-project-app:dev --help
```

Bu imaj yalnızca başlangıç CLI uygulamasını içerir. Henüz PostgreSQL konteynerini başlatmaz veya veritabanına bağlanmaz.

Sonraki aşamada `.env.example` dosyası `.env` olarak kopyalanacak ve yerel veritabanı ayarları doldurulacak. Gerçek şifreler Git'e eklenmemelidir.

GitHub ve Docker Hub hesapları için ödevde okul e-postası şartı vardır. GitHub hesabındaki okul e-postası doğrulandı. Docker Hub hesabı ve imaj yayını henüz tamamlanmadı.
