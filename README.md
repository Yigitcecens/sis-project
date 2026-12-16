# Student Information System

Şefik Yiğit Çeçen - 230304052

C++17 ve libpqxx ile PostgreSQL üzerinde çalışan komut satırı öğrenci bilgi sistemi. Ubuntu uygulama imajı ve resmî PostgreSQL imajı ayrı konteynerlerde çalışır. Ağ, veri volume'ü ve konteynerler Bash betikleriyle yönetilir. Docker Compose kullanılmaz.

## Çalıştırma

Bash, çalışan Docker ve internet erişimi gerekir. Proje klasöründe:

```bash
cp .env.example .env
# POSTGRES_PASSWORD değerini değiştir.
chmod +x sis scripts/*.sh
./scripts/start.sh
./scripts/status.sh
./sis add --id 1001 --name Ali --surname Yilmaz --dept CSE --email ali@school.edu
./sis list
./sis update --id 1001 --email ali.yilmaz@school.edu
./sis delete --id 1001
./scripts/stop.sh
```

`start.sh` ağı ve volume'ü oluşturur, `pg_isready` ile DB hazırlığını bekler, uygulamayı derler, şemayı hazırlar ve bağlantıyı kontrol eder. Aynı imajla tekrar çalıştırıldığında mevcut konteynerler korunur. `stop.sh` verileri saklar; `reset.sh --yes` verileri de siler.

## Uygulama

Öğrenci alanları: ID, ad, soyad, bölüm ve e-posta. ID pozitif tam sayı; metin alanları en fazla 100 UTF-8 bayt, e-posta en fazla 254 bayttır. E-posta doğrulaması pratik ASCII adreslerini destekler. ID ve büyük/küçük harften bağımsız e-posta benzersizdir.

SQL değerleri parametrelerle bağlanır. Yazma işlemleri `pqxx::work` içinde yapılır ve yalnızca başarıda commit edilir. Hata durumunda transaction geri alınır. `rollback-demo`, aynı transaction içindeki ikinci INSERT'in başarısız olmasıyla ilk kaydın da kalmadığını gösterir. Kısmi güncellemede satır kilidi kullanılır.

UTC tarihli işlem/hata logları stderr'e, kayıt sonuçları stdout'a yazılır. Loglara öğrenci alanları veya bağlantı parolası eklenmez. Hata durumlarında anlamlı çıkış kodları döner.

## Yapı

```text
./sis -> docker exec -> Ubuntu / C++17 / libpqxx
                              | TCP 5432
                        özel internal bridge
                              |
                       postgres:latest
                              |
                       kalıcı named volume
```

DB portu ana makineye açılmaz. Uygulama konteyneri komutlar arasında açık tutulur; `./sis` wrapper'ı C++ programını konteyner içinde çalıştırır. Uygulama root olmayan kullanıcıyla çalışır.

## Testler

```bash
# Ubuntu'da birim testleri:
./scripts/test.sh
# PG* değişkenleriyle ayrı bir test DB'si üzerinde:
./scripts/test.sh --integration
# Gerçek Docker ile ayrı ve geçici test kaynaklarında:
./scripts/verify-docker.sh
shellcheck scripts/*.sh sis
```

40 birim kontrolü ve 18 PostgreSQL entegrasyon senaryosu bulunur. Entegrasyon testleri CRUD, benzersizlik, geçersiz giriş, SQL benzeri metnin güvenli saklanması, Unicode, rollback, logging ve eşzamanlı kısmi güncellemeyi kapsar. Docker wrapper çalışmasında bağlantı-kesinti senaryosu atlanır; native CI'da çalışır. Docker yaşam döngüsü ayrıca tekrar başlatma, kalıcılık ve reset sonrasında verinin silindiğini kontrol eder. Testler sentetik veri ve ayrı kaynaklar kullanır.

Gerçek sonuç ve çalışma bağlantıları: [Doğrulama kaydı](docs/VERIFICATION.md).

## Bağlantılar

- GitHub: https://github.com/Yigitcecens/sis-project
- Docker Hub: https://hub.docker.com/r/yigitcecens/sis-project-app
- Actions: https://github.com/Yigitcecens/sis-project/actions
- Projects: https://github.com/users/Yigitcecens/projects/1
- Wiki: https://github.com/Yigitcecens/sis-project/wiki

GitHub ve Docker Hub hesapları okul e-postasıyla oluşturuldu ve doğrulandı. Final imajı `yigitcecens/sis-project-app:v1.0` ve `latest` etiketleriyle 15 Aralık 2026 tarihinde yayımlandı; anonim erişim kontrolü başarılı. [v1.0.2 teslim sürümü](https://github.com/Yigitcecens/sis-project/releases/tag/v1.0.2) ve yayın kanıtları doğrulama kaydında bulunur. İmajın bağımsız komutları DB ayarları verilerek çalıştırılabilir; normal kullanım için yukarıdaki Bash akışı kullanılır.

## Belgeler ve teslim

[INSTALL](INSTALL.md) - [MANUAL](MANUAL.md) - [Gereksinimler](docs/REQUIREMENTS.md) - [Çalışma süreci](docs/PROCESS.md) - [Demo](docs/DEMO.md) - [Soru-cevap](docs/QA.md)

İlk iki kontrolün raporları `docs/WEEK1.md` ve `docs/WEEK2.md` içindedir. Sade İngilizce PDF sunumu `docs/presentation.pdf`, İngilizce konuşma notları `docs/SLIDE_NOTES.md` dosyasındadır. Sunumdaki küçük kod görüntüleri bu projenin dosyalarından alınmıştır; gerçek yerel test sonuçları `docs/DEMO_RESULTS.md` içindedir. Final ZIP adı: `230304052 - ŞEFİK YİĞİT - ÇEÇEN - FINAL.zip`. Geçerli takvim: 18 Aralık 2026 final teslimi, 22-29 Aralık 2026 sunum ve canlı demo. Sunuma katılım ve Blackboard gönderimi öğrenci tarafından tamamlanır.
