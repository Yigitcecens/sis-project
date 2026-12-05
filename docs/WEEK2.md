# İkinci hafta faaliyet raporu

Şefik Yiğit Çeçen — 230304052  
İkinci kontrol: 9 Aralık 2026  
Hazırlanma tarihi: 6 Aralık 2026

## Yapılanlar

- Ubuntu tabanlı çok aşamalı C++ uygulama imajı hazırlandı.
- Resmî PostgreSQL konteyneri, özel bridge ağı ve kalıcı veri volume'ü Bash ile yönetiliyor.
- `start.sh`, TCP üzerinden `pg_isready` ile DB hazırlığını bekliyor; aynı kaynakları tekrar oluşturmuyor.
- `stop.sh`, konteynerleri ve ağı kaldırıyor; verileri saklıyor.
- `status.sh`, konteynerleri, ağı, volume'ü ve DB hazırlığını gösteriyor.
- `.env.example` güncellendi; gerçek şifreler depoya eklenmiyor.
- C++ `--db-check` komutu uygulama konteynerinden PostgreSQL bağlantısını kontrol ediyor.
- Ayrı test kaynaklarıyla çalışan Docker yaşam döngüsü kontrolü ve CI akışı eklendi.

## Doğrulama durumu

Ubuntu üzerinde C++ derlemesi, ShellCheck ve gerçek Docker yaşam döngüsü kontrolü başarılı geçti.

- Aynı imajla iki kez start: DB ve app konteyner kimlikleri değişmedi.
- Durdurulmuş app ve DB start ile yeniden açıldı.
- Ağ internal; PostgreSQL için host port eşlemesi yok.
- Uygulama konteynerinden libpqxx bağlantısı başarılı.
- Yanlış DB parolasıyla bağlantı reddedildi.
- İki kez stop sorunsuz; konteynerler/ağ kaldırıldı, volume korundu.
- Stop/start sonrası SQL test kaydı aynı volume içinde bulundu.

Başarılı CI: https://github.com/Yigitcecens/sis-project/actions/runs/47571175769

Docker Hub deposu Public olarak oluşturuldu. İmaj yayını ve anonim erişim doğrulaması henüz tamamlanmadı; sonuç bağlantısı yayın sonrasında eklenecek.

## Bağlantılar

- Depo: https://github.com/Yigitcecens/sis-project
- Projects: https://github.com/users/Yigitcecens/projects/1
- Wiki: https://github.com/Yigitcecens/sis-project/wiki
- CI: https://github.com/Yigitcecens/sis-project/actions
- Docker Hub uygulama imajı adresi: https://hub.docker.com/r/yigitcecens/sis-project-app

## Sonraki aşama

Öğrenci CRUD işlemleri, transaction senaryoları, giriş doğrulama, logging, birim/entegrasyon testleri, reset.sh ve final belgeleri 18 Aralık teslimine hazırlanacak.
