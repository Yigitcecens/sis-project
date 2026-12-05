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

Docker Hub deposu Public. Uygulama imajı `yigitcecens/sis-project-app:v0.2` ve `latest` etiketleriyle yayımlandı. Yayın akışı boş Docker kimlik bilgisi diziniyle manifest sorguladı; anonim erişim başarılı.

- Ana dal CI sonucu: https://github.com/Yigitcecens/sis-project/actions/runs/47571648469
- Yayın ve anonim erişim kontrolü: https://github.com/Yigitcecens/sis-project/actions/runs/47572106195
- İmaj digest: `sha256:c3b9aa9a3a0010cee9be0f71509c3bc68df08fbf9be554ef96e4379fe0715047`
- Yayınlanan kod sürümü: `4191064868dcd5b209dc0e3baa79f80c090ee918`

## GitHub çalışması

Bu aşamada dokuz geliştirme/düzeltme commiti yapıldı. Dört Docker/Bash PR'ı (#10, #14, #15, #16) öz incelemelerden sonra develop dalına alındı; #17 ile ana dala taşındı. ShellCheck yardımcı dosya ayarı için gerçek CI hatası giderildi. Başarısız ilk çalışmalardan sonraki son kontroller başarılı.

- PR #10: https://github.com/Yigitcecens/sis-project/pull/10
- PR #14: https://github.com/Yigitcecens/sis-project/pull/14
- PR #15: https://github.com/Yigitcecens/sis-project/pull/15
- PR #16: https://github.com/Yigitcecens/sis-project/pull/16
- Ana dala aktarım: https://github.com/Yigitcecens/sis-project/pull/17

## Bağlantılar

- Depo: https://github.com/Yigitcecens/sis-project
- Projects: https://github.com/users/Yigitcecens/projects/1
- Wiki: https://github.com/Yigitcecens/sis-project/wiki
- CI: https://github.com/Yigitcecens/sis-project/actions
- Docker Hub uygulama imajı adresi: https://hub.docker.com/r/yigitcecens/sis-project-app

## Sonraki aşama

Öğrenci CRUD işlemleri, transaction senaryoları, giriş doğrulama, logging, birim/entegrasyon testleri, reset.sh ve final belgeleri 18 Aralık teslimine hazırlanacak.
