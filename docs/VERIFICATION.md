# Final doğrulama kaydı

Tarih: 15 Aralık 2026. Sonuçlar gerçek GitHub Actions Ubuntu ortamından alınmıştır; yerel Mac'te çalıştırıldığı iddia edilmez.

## Başarılı kontroller

Kaynak/test PR'ı: https://github.com/Yigitcecens/sis-project/pull/19  
CI: https://github.com/Yigitcecens/sis-project/actions/runs/49580225165

- C++17 uygulaması libpqxx 6.4 ile derlendi.
- CTest birim testi başarılı; birim çalıştırıcısı 40 kontrol içerir.
- Native PostgreSQL entegrasyonunda 18 senaryo geçti.
- Docker wrapper entegrasyonunda 18 senaryodan 17'si geçti; bağlantı-kesinti kontrolü native CI'da çalıştığı için burada atlandı.
- CRUD, benzersizlik, girdi doğrulama, SQL benzeri metnin parametre olarak saklanması, Unicode, transaction rollback ve eşzamanlı kısmi güncelleme doğrulandı.
- ShellCheck bütün Bash betikleri ve sis wrapper'ı için başarılı.
- 11 simülasyon kontrolü başarılı: hata temizliği, DB hazırlığı zaman aşımı, kaynak sahipliği, literal .env ve kilit davranışı dâhil. Simülasyon, gerçek Docker kontrolünün yerine kullanılmadı.
- Gerçek Docker testi: iki kez start/stop/reset, aynı konteynerlerin tekrar kullanılması, stop/start ile verinin korunması ve reset sonrasında eski verinin bulunmaması başarılı.
- Sekiz sayfalık sunum PDF'i yeniden üretildi ve bütün sayfalar görsel olarak kontrol edildi.

## Yayın

Final v1.0 yayını, anonim erişim kontrolü ve release etiketi bu kayıt güncellenirken ayrıca doğrulanacak. Önceki v0.2 imajı final uygulamanın kanıtı olarak kullanılmaz.

## Sunum ve gönderim

Otomatik CI, kişisel canlı demo provası değildir. Sunum ortamında DEMO.md sırasını önceden çalıştırmak ve kodu açıklayabilmek gerekir. Blackboard gönderimi ile sunum katılımını öğrenci tamamlar.
