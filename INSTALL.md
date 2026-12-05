# Kurulum

Ubuntu 22.04 için derleme araçları:

```bash
sudo apt-get update
sudo apt-get install -y g++ make cmake pkg-config libpqxx-dev shellcheck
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

GitHub ve Docker Hub hesapları için ödevde okul e-postası şartı vardır. GitHub hesabındaki okul e-postası doğrulandı. Docker Hub `yigitcecens` hesabı da okul e-postasıyla oluşturuldu ve doğrulandı. İmaj yayını sonraki aşamada yapılacak.

## Geliştirme ortamı kontrolü

GitHub Actions akışı Ubuntu üzerinde C++ derleyicisini, CMake'i, Docker'ı ve libpqxx geliştirme paketini kontrol eder. Ardından Dockerfile'dan başlangıç imajını derler, imaj içinde CLI'ı çalıştırır ve libpqxx başlıklarının mevcut olduğunu doğrular.

Yerelde aynı kontrol:

```bash
docker version
docker build -t sis-project-app:week1 .
docker run --rm sis-project-app:week1 --help
docker run --rm sis-project-app:week1 --version
```

`.devcontainer/devcontainer.json`, VS Code Dev Containers veya GitHub Codespaces ile aynı Ubuntu/C++ ortamının açılması için eklenmiştir. Yerel bilgisayarda konteyner açmak için Docker kurulu ve açık olmalıdır. Bu yapılandırma kendi başına Codespace oluşturmaz.
