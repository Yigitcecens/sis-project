# Kurulum

## Ortam

Bash ve çalışan Docker Engine gerekir. Ubuntu üzerinde Docker Engine; macOS/Windows üzerinde Docker Desktop ya da Docker çalıştıran bir Linux geliştirme ortamı kullanılabilir. GitHub Actions kontrolleri Ubuntu 22.04 üzerinde çalışır. Docker Compose gerekmez ve kullanılmaz.

```bash
docker version
docker info
cp .env.example .env
```

`.env` içindeki `POSTGRES_PASSWORD=change-this-password` değerini kendi yerel parolanla değiştir. Değerleri tırnaksız yaz: `KEY=value`. Dosya bir shell betiği olarak çalıştırılmaz. Dış ortam değişkenleri dosyadaki değerlerden önceliklidir. Gerçek şifreyi GitHub'a yükleme.

```bash
./scripts/start.sh
./scripts/status.sh
docker exec sis-project-app sis --version
docker exec sis-project-app sis --db-check
```

İlk çalıştırma PostgreSQL imajını indirir ve uygulama imajını derler; internet gerekir. PostgreSQL için resmî `postgres:latest` imajı kullanılır. Veriler `/var/lib/postgresql` yoluna bağlanan `sis-project-data` volume'ünde saklanır. PGDATA bu yolun `data` alt dizinidir. Mevcut veri dizini farklı bir PostgreSQL ana sürümüne otomatik yükseltilmez; yükseltme için yedekleme/taşıma gerekir.

Varsayılan adlar:

| Kaynak | Ad |
|---|---|
| PostgreSQL konteyneri | sis-project-db |
| Uygulama konteyneri | sis-project-app |
| Özel bridge ağı | sis-project-net |
| Kalıcı veri volume'ü | sis-project-data |
| Yerel uygulama imajı | sis-project-app:local |

PostgreSQL portu bilgisayara açılmaz. Uygulama DB'ye ağ içindeki konteyner adıyla bağlanır. `DB_READY_TIMEOUT` saniye cinsindedir; varsayılan örnek 90 saniyedir.

## Sorun giderme

- Docker daemon erişilemiyorsa Docker'ı başlat ve `docker info` sonucunu kontrol et.
- DB hazır olmuyorsa `docker logs sis-project-db` çıktısını incele.
- Mevcut volume ilk başlatmadaki kullanıcı/parolayı saklar. `.env` parolasını değiştirmek mevcut DB parolasını değiştirmez; eski doğru ayarı kullan veya PostgreSQL içinde parolayı değiştir.
- Aynı isimde bu projeye ait olmayan bir kaynak varsa betikler onu değiştirmeden durur. Farklı bir `SIS_PROJECT` adı seçebilirsin.
- İşlem kesilip `.sis-lock` kalmışsa başka bir betiğin çalışmadığını kontrol ettikten sonra boş kilit dizinini `rmdir .sis-lock` ile kaldır.
- Betikler hata durumunda yalnızca o başlatmada oluşturulan konteynerleri ve ağı temizler; veri volume'ü korunur.

## Yerel C++ derlemesi

```bash
sudo apt-get update
sudo apt-get install -y g++ make cmake pkg-config libpqxx-dev shellcheck
cmake -S . -B build
cmake --build build
./build/sis --help
```

Ubuntu üzerinde imaj/yaşam döngüsü doğrulaması:

```bash
shellcheck scripts/*.sh
./scripts/verify-docker.sh
```

## Docker Hub yayını

GitHub ve Docker Hub hesapları okul e-postasıyla oluşturuldu ve doğrulandı. GitHub deposunun Actions secrets bölümünde yalnızca yayın için kullanılan `DOCKERHUB_TOKEN` tanımlanır. Token dosyaya, commit'e veya rapora yazılmaz.

`Publish week 2 image` workflow'u main dalından başlatılır. Önce Docker yaşam döngüsünü test eder; sonra imajı derleyip `yigitcecens/sis-project-app:v0.2` ve `latest` olarak yayımlar. Son adım boş bir Docker kimlik bilgisi diziniyle manifest sorgulayarak anonim erişimi kontrol eder.

Elle yayın için Docker Hub oturumu açıldıktan sonra:

```bash
docker build -t sis-project-app:local .
./scripts/push.sh v0.2
```
