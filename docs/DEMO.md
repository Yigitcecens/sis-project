# Canlı demo sırası - yaklaşık 7 dakika

Proje klasöründe, Docker çalışan ortamda başla. İlk imaj indirmesini/derlemesini sunumdan önce tamamla ve komutları prova et. Sentetik veri kullan. Aşağıdaki örnek ID/e-postalar mevcutsa farklı kullanılmayan değerler seç.

## 1. Mimari ve başlatma

Slayt 2'de uygulama/DB ayrımını, özel ağı ve volume'ü açıkla.

```bash
./scripts/start.sh
./scripts/start.sh
./scripts/status.sh
./sis --db-check
```

Hazırlık kontrolünün neden sabit sleep yerine pg_isready kullandığını anlat. Aynı imajda ikinci start kaynakları çoğaltmaz.

## 2. CRUD ve beklenen hatalar

```bash
./sis add --id 700001 --name Ali --surname Yilmaz --dept CSE --email demo700001@example.test
./sis list
./sis update --id 700001 --email demo700001.updated@example.test
./sis list
```

Şu iki komut bilinçli hata örneğidir. Hata sonrası sonraki adıma elle devam et; bütün örneği set -e altında topluca çalıştırma.

```bash
# Aynı ID: çıkış 4 beklenir.
./sis add --id 700001 --name Ali --surname Yilmaz --dept CSE --email other700001@example.test
# Hatalı e-posta: çıkış 2 beklenir.
./sis update --id 700001 --email invalid
```

## 3. Rollback

```bash
./sis rollback-demo --id 700002 --name Rollback --surname Demo --dept CSE --email rollback700002@example.test
./sis list
```

700002 bulunmamalı. İki INSERT'in aynı transaction içinde olduğunu ve ikinci hata sonrası ilkinin de kalmadığını açıkla.

## 4. Kalıcılık ve silme

```bash
./scripts/stop.sh
./scripts/start.sh
./sis list
./sis delete --id 700001
./sis list
```

700001 stop/start sonrasında kalır, delete sonrasında gider. Reset --yes bütün veriyi siler; canlı ortamda değerli kayıt varken deneme. Otomatik Docker testi ayrı geçici kaynaklarda reset'i doğrular.

## 5. Test ve kanıt

```bash
./scripts/verify-docker.sh
```

Bu kontrol ilk derleme nedeniyle uzun sürebilir; sunum öncesi çalıştır ve sunum süresine göre gerçek CI sonuçlarını da aç. VERIFICATION.md'deki başarılı CI, yayın, Docker Hub ve release bağlantılarını göster. Koddan bir validation, exec_params ve commit örneğini açıklamaya hazırlan.
