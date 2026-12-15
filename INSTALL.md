# Kurulum

## Docker ile

Docker Engine çalışan bir Linux ortamı veya macOS/Windows'ta Docker Desktop kullanılabilir. Windows komutları Bash/WSL üzerinden çalıştırılır. Python 3 entegrasyon testleri, ShellCheck ise lint kontrolü için gerekir. İlk imaj derlemesinde internet erişimi gerekir.

```bash
docker version
docker info
cp .env.example .env
chmod 600 .env
chmod +x sis scripts/*.sh
```

`.env` içindeki `POSTGRES_PASSWORD=change-this-password` değerini değiştir. Dosya `KEY=value` biçimindedir; anahtar çevresinde boşluk veya `export` kullanma. Değerler shell olarak çalıştırılmaz ve tırnaklar olduğu gibi saklanır. Ortamdan verilen değişkenler dosyadan önceliklidir. Gerçek `.env` ve erişim anahtarları Git'e eklenmez.

```bash
./scripts/start.sh
./scripts/start.sh
./scripts/status.sh
./sis --db-check
./sis list
```

Varsayılan kaynaklar: `sis-project-db`, `sis-project-app`, `sis-project-net`, `sis-project-data`. Başka bir kurulum için `SIS_PROJECT` değiştirilebilir. Uygulama imajı `sis-project-app:local` adında yerel olarak derlenir.

DB portu bilgisayara açılmaz. Veri volume'ü `/var/lib/postgresql` yoluna bağlanır; `PGDATA=/var/lib/postgresql/data` kullanılır. Resmî `postgres:latest` ödev gereğidir. Etiket ileride ana sürüm değiştirebileceği için mevcut veri dizinini uyumsuz PostgreSQL sürümüyle açma; yükseltmelerde yedekleme ve uygun taşıma gerekir.

## Durdurma ve sıfırlama

```bash
./scripts/stop.sh
# Yalnızca bütün proje verilerini silmek istiyorsan:
./scripts/reset.sh --yes
```

Stop konteynerleri ve ağı kaldırır, volume'ü korur. Reset volume'ü ve içindeki veriyi de siler. Bu komutlar tekrar çalıştırılabilir; başka projeye ait etiketli kaynaklara müdahale etmez.

## Native Ubuntu 22.04 derlemesi

```bash
sudo apt-get update
sudo apt-get install -y g++ make cmake pkg-config libpqxx-dev python3 shellcheck
./scripts/test.sh
```

Libpqxx 6.4'ün `exec_params` API'si hedeflenir. Ayrı bir PostgreSQL test DB'si için PGHOST, PGPORT, PGUSER, PGDATABASE, PGPASSWORD ve PGCONNECT_TIMEOUT değişkenlerini ayarla; ardından `./scripts/test.sh --integration` çalıştır. Docker içindeki özel DB'ye native uygulama localhost'tan erişemez; Docker testinde `./sis` wrapper'ı kullanılır.

## Docker doğrulaması

```bash
shellcheck scripts/*.sh sis
python3 tests/orchestration_simulated.py
./scripts/verify-docker.sh
```

Son komut geçici `sis-test-*` kaynaklarını oluşturur. CRUD/transaction testleri, tekrar start/stop/reset, veri kalıcılığı ve sıfırlama kontrolünden sonra yalnızca kendi test kaynaklarını temizler. Gerçek proje volume'ünü kullanmaz.

## Sorun giderme

- Docker erişilemiyorsa daemon'u başlat; `docker info` sonucunu kontrol et.
- Hazırlık zaman aşımında `docker logs sis-project-db` çıktısını incele. Başlatma hatasında veri volume'ü silinmez.
- `.env` parolasını değiştirmek mevcut volume'deki DB kullanıcısının parolasını değiştirmez. Mevcut doğru ayarı kullan veya PostgreSQL içinde bilinçli olarak değiştir.
- `.sis-lock` kalmışsa başka işlem çalışmadığını doğruladıktan sonra boş dizini `rmdir .sis-lock` ile kaldır. Ayrı checkout'lardan aynı kaynaklara eşzamanlı işlem yapma.
- Kaynak başka projeye aitse farklı bir `SIS_PROJECT` seç.
- Şema eksikse `./sis migrate` çalıştır. Bu ilk şemayı idempotent oluşturur; genel bir sürüm yükseltme sistemi değildir.

## Yayın

`./scripts/push.sh v1.0`, önceden derlenen uygulamayı `v1.0` ve `latest` olarak gönderir. GitHub'daki `Publish final image` akışı önce gerçek Docker testini yapar, sonra imajı derler ve mevcut `DOCKERHUB_TOKEN` Actions secret'ıyla yayımlar. Son adım boş Docker kimlik bilgisi dizininden manifest sorgulayarak anonim erişimi doğrular. Anahtar kaynak koda veya ZIP'e eklenmez.
