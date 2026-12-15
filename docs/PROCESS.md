# Çalışma süreci

Aynı depo üç aşamada geliştirildi. Tarihler 2026 takvimine göredir.

- 1. hafta: okul e-postalı hesaplar, başlangıç kodu, CMake, Dockerfile, betik iskeletleri, plan ve CI.
- 2. hafta: gerçek Docker/PostgreSQL yaşam döngüsü, özel ağ, kalıcı volume, bağlantı kontrolü, otomatik test ve v0.2 imajı.
- Final: CRUD, transaction/rollback, doğrulama, logging, uygulama testleri, reset/push ve teslim materyalleri.

Değişiklikler feature dallarında anlamlı commit'lerle hazırlandı; PR ve öz incelemelerle develop'a, kontrol edilen sürümler PR ile main'e alındı. Sonuç raporları da PR üzerinden güncellendi. main/develop'a doğrudan push yapılmadı. Commit tarihleri gerçek çalışma tarihleridir.

Görevler GitHub Issues ve Projects üzerinde takip edilir. Wiki'de haftalık ilerleme ve teknik açıklamalar bulunur. Başarısız CI denemeleri gizlenmez; hata düzeltilip yeni çalışma sonucu kaydedilir. İlk Docker ortamında eksik make paketi ve ortak Bash dosyasını izleyen ShellCheck ayarı bu şekilde düzeltildi.

Gerçek kayıtlar:

- Issues: https://github.com/Yigitcecens/sis-project/issues?q=is%3Aissue
- PR'lar/incelemeler: https://github.com/Yigitcecens/sis-project/pulls?q=is%3Apr
- Commit'ler: https://github.com/Yigitcecens/sis-project/commits/main
- Projects: https://github.com/users/Yigitcecens/projects/1
- Wiki: https://github.com/Yigitcecens/sis-project/wiki

Final doğrulama raporunda kullanılan sürüm, CI ve yayın bağlantıları yer alır. Blackboard gönderimi ve sunum katılımı bu depodan yapılmış sayılmaz; öğrenci tarafından tamamlanır.
