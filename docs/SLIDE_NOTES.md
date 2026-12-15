# Sunum konuşma notları

1. **Kapak:** Öğrenci bilgi sisteminin C++/PostgreSQL uygulaması olduğunu söyle. Konteynerleri Compose yerine Bash ile yönettiğini belirt.
2. **Mimari:** Terminaldeki ./sis wrapper'ı docker exec çağırır. C++ uygulaması DB konteynerine özel ağdaki adıyla bağlanır. Volume, konteynerlerden ayrı veri saklar.
3. **Model/CRUD:** ID ve e-posta benzersizliğini, metin alanlarının UTF-8 bayt sınırını anlat. Add bütün alanları ister; update yalnızca verilen alanları değiştirir.
4. **Transaction:** İki INSERT aynı pqxx::work içindedir. İkinci INSERT çakışınca commit olmaz ve transaction destructor'ı ilk yazmayı da geri alır. İlk kayıt zaten varsa komut hata verir.
5. **Betikler:** Start/stop/reset farkını açıkla. Stop veriyi korur, reset --yes siler. Sahiplik etiketleri ve kilit, ilgisiz kaynaklara müdahaleyi engeller.
6. **Testler:** 40 birim kontrolü, 18 gerçek DB senaryosu ve Docker yaşam döngüsü. Bir bağlantı-kesinti senaryosu Docker wrapper'da atlanıp native CI'da çalışır. VERIFICATION.md'deki gerçek başarılı çalışma bağlantısını aç.
7. **Demo:** DEMO.md sırasıyla başlat, CRUD yap, beklenen hataları ve rollback'i göster. Stop/start sonrası kaydın korunduğunu doğrula; sonunda demo kaydını sil.
8. **Teslim:** GitHub/Docker Hub bağlantılarını ve v1.0 etiketini göster. Sunumda kodun neden böyle çalıştığını açıklamak, otomatik test sonucu göstermekten ayrı bir sorumluluktur.

Kaynaklar: src/main.cpp, src/cli.cpp, src/database.cpp, src/validation.cpp, scripts/, tests/, docs/VERIFICATION.md.
