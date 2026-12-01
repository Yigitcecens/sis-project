# İş planı

## 1. hafta: hazırlık

- GitHub deposunu ve main/develop dallarını oluştur.
- Gereksinimleri issue olarak takip et.
- C++ klasör yapısını ve CMake derlemesini hazırla.
- Kurulum belgelerini ve Bash betiklerinin iskeletini ekle.
- Docker Hub hesabını okul e-postasıyla aç.
- GitHub Projects panosunu oluştur.

## 2. hafta: Docker ve Bash

- Resmî PostgreSQL imajını başlat.
- Konteynerler için özel ağ ve kalıcı veri volume'ü oluştur.
- start.sh içinde pg_isready ile veritabanının hazır olmasını bekle.
- start.sh tekrar çalıştırıldığında kaynakları yeniden oluşturmamasını sağla.
- stop.sh ve status.sh betiklerini tamamla.
- Uygulama imajını Docker Hub'a ilk kez yükle.

## 3. hafta: uygulama ve teslim

- libpqxx ile PostgreSQL bağlantısını kur.
- ID, ad, soyad, bölüm ve e-posta alanları için CRUD komutlarını yaz.
- Transaction, hata yönetimi, giriş doğrulama ve logging ekle.
- Birim ve entegrasyon testlerini yazıp CI'da çalıştır.
- reset.sh ve push.sh betiklerini tamamla.
- Belgeleri, sunumu ve canlı demoyu hazırla.
- Test edilmiş v1.0 sürümünü ve teslim bağlantılarını hazırla.

## GitHub çalışma düzeni

Yeni değişiklikler feature/* dallarında yapılır. PR ile develop'a alınır; kontrol edilen aşamalar develop'dan main'e taşınır. Her PR'da değişiklikler gözden geçirilir ve çalıştırılan kontroller yazılır. Teknik kararlar Issues içinde, ilerleme notları docs ve Wiki'de tutulur.

Ödevin toplam faaliyet hedefleri: 20+ anlamlı commit, 8+ issue, 6+ PR, 5+ inceleme, 10+ Wiki düzenlemesi ve 15+ Projects güncellemesi. Bunlar üç haftalık çalışma boyunca takip edilecek.
