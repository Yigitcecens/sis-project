# Kullanım

## Başlatma

```bash
./scripts/start.sh
```

Özel ağ ve veri volume'ü yoksa oluşturulur. PostgreSQL başlatılır, TCP üzerinden `pg_isready` beklenir, uygulama imajı derlenir ve uygulama konteyneri aynı ağda çalıştırılır. Son olarak C++/libpqxx bağlantı kontrolü yapılır.

Komut tekrar çalıştırılabilir. Aynı imaj ve ağ kullanılıyorsa mevcut konteynerler korunur. PostgreSQL durdurulmuşsa yeniden başlatılır. Uygulama konteyneri komut çalıştırmak için açık tutulur; aşağıdaki CLI komutları `docker exec` ile çağrılır.

## Durum

```bash
./scripts/status.sh
```

İki konteynerin durumunu, ağ/volume varlığını ve PostgreSQL'in bağlantı kabul edip etmediğini gösterir.

## C++ komutları

```bash
docker exec sis-project-app sis --help
docker exec sis-project-app sis --version
docker exec sis-project-app sis --db-check
```

`--db-check` başarılıysa `Database connection: OK` döner. Hatalı bağlantıda parola içermeyen hata mesajı ve 1 çıkış kodu verir. Bilinmeyen komut/argüman 2 çıkış kodu verir. Bu sürüm öğrenci kayıtlarına CRUD işlemi uygulamaz; bunlar final aşamasında eklenecek.

## Durdurma

```bash
./scripts/stop.sh
```

Konteynerleri ve ağı kaldırır. Veriler volume'de kalır. İkinci kez çalıştırmak da güvenlidir. Daha sonra `start.sh` ile aynı veriler yeniden kullanılır.

## Otomatik kontrol

```bash
./scripts/verify-docker.sh
```

Test kendi `sis-check-*` kaynaklarını oluşturur ve çıkarken bunları temizler. Tekrarlanan start/stop, durmuş konteynerlerin açılması, konteynerlerin yeniden kullanılabilmesi, yanlış parolanın reddi ve stop/start sonrasında SQL test kaydının korunması kontrol edilir.

## İmajı yayımlama

```bash
./scripts/push.sh v0.2
```

Docker Hub oturumu ve önceden derlenmiş yerel uygulama imajı gerekir. Yalnızca yayıncı bu komutu kullanır; sistemi çalıştırmak için imaj yayımlamak gerekmez.
