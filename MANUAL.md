# Kullanım kılavuzu

Komutlar proje klasöründen çalıştırılır. Önce INSTALL.md adımlarını tamamla ve `./scripts/start.sh` çalıştır.

## Öğrenci işlemleri

```bash
./sis add --id 1001 --name Ali --surname Yilmaz --dept CSE --email ali@school.edu
./sis list
./sis update --id 1001 --name "Ali Can" --email alican@school.edu
./sis delete --id 1001
```

`add` bütün alanları ister. `update` ID ve en az bir alan ister; verilmeyen alanlar korunur. `list` ID sırasıyla, başlık satırı ve tab ayrımlı kayıtlar döndürür. Boşluk içeren değerler terminalde tırnak içine alınır. Türkçe ad/soyad desteklenir; uzunluklar UTF-8 bayt sayısıdır.

ID 1-2147483647 arasında tam sayı olmalıdır. Ad, soyad ve bölüm 1-100 bayttır; boş veya kontrol karakteri içeren değerler reddedilir. E-posta pratik ASCII adres biçiminde ve en fazla 254 bayt olmalıdır. Aynı ID veya büyük/küçük harften bağımsız aynı e-posta ikinci kez eklenemez.

## Yardım, şema ve bağlantı

```bash
./sis --help
./sis --version
./sis migrate
./sis --db-check
```

Migration ilk tablo ve indeksi oluşturur; tekrar çalıştırılabilir. Start bunu otomatik yapar. `--db-check` öğrenci tablosunu değiştirmeden DB bağlantısını kontrol eder.

## Transaction örneği

```bash
./sis rollback-demo --id 700002 --name Rollback --surname Demo --dept CSE --email rollback700002@example.test
./sis list
```

Kullanılmayan ID/e-posta seç. Aynı transaction içinde iki kez aynı ID eklenir; ikinci işlem hata verdiğinde iki yazma da geri alınır. 700002 listede görünmemelidir. ID zaten varsa komut benzersizlik hatası döndürür; yanlış biçimde başarı bildirmez.

## Çıkış kodları

| Kod | Anlam |
|---|---|
| 0 | Başarılı işlem |
| 1 | Beklenmeyen hata veya wrapper/ortam hatası |
| 2 | Hatalı komut/girdi |
| 3 | Kayıt bulunamadı |
| 4 | ID/e-posta çakışması |
| 5 | DB bağlantısı kurulamadı |
| 6 | SQL/şema işlemi başarısız |

C++ logları UTC tarih, seviye ve olay adıyla stderr'e yazılır. Kayıt alanları ve parola loga eklenmez. Örnek: `level=INFO event=add_success`.

```bash
./sis list 2>>operations.log
```

Wrapper `docker exec` kullandığı için çıktı parent konteynerin `docker logs` akışında tutulmaz; dosya yönlendirmesiyle saklanabilir.

## Konteyner yönetimi ve testler

```bash
./scripts/status.sh
./scripts/stop.sh
./scripts/start.sh
./scripts/verify-docker.sh
```

Stop/start kayıtları korur. `./scripts/reset.sh --yes` bütün proje verilerini siler; yalnızca bu sonucu istiyorsan kullan. Docker testi ayrı geçici kaynaklarda çalışır.

```bash
./scripts/test.sh
./scripts/test.sh --integration
./scripts/push.sh v1.0
```

Native test için Ubuntu derleme paketleri ve entegrasyon çalışmasında ayrı test DB'si gerekir. Push yalnızca yayıncı içindir; Docker Hub oturumu ve yerel derlenmiş imaj ister.
