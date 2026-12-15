from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle

import os
OUT=Path(__file__).with_name('presentation.pdf')
font_pairs = [
    ('/System/Library/Fonts/Supplemental/Arial.ttf', '/System/Library/Fonts/Supplemental/Arial Bold.ttf'),
    ('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'),
    ('C:/Windows/Fonts/arial.ttf', 'C:/Windows/Fonts/arialbd.ttf'),
]
for regular, bold in font_pairs:
    if Path(regular).exists() and Path(bold).exists():
        pdfmetrics.registerFont(TTFont('Arial', regular))
        pdfmetrics.registerFont(TTFont('Arial-Bold', bold))
        break
else:
    raise SystemExit('Install Arial or DejaVu Sans fonts before rebuilding this PDF.')
W,H=960,540
NAVY='#142D42';TEAL='#087F82';GRAY='#4A5964';LIGHT='#F1F5F6'
c=canvas.Canvas(str(OUT),pagesize=(W,H))
c.setTitle('Öğrenci Bilgi Sistemi - Sistem Programlama')
c.setAuthor('Şefik Yiğit Çeçen')
def rect(x,y,w,h,color,stroke=None):
 c.setFillColor(HexColor(color));c.setStrokeColor(HexColor(stroke or color));c.rect(x,y,w,h,fill=1,stroke=bool(stroke))
def text(s,x,y,size=20,color=NAVY,bold=False):
 c.setFont('Arial-Bold' if bold else 'Arial',size);c.setFillColor(HexColor(color));c.drawString(x,y,s)
def para(s,x,y,w,size=20,color=NAVY,bold=False):
 st=ParagraphStyle('p',fontName='Arial-Bold' if bold else 'Arial',fontSize=size,leading=size*1.35,textColor=HexColor(color))
 p=Paragraph(s,st);aw,ah=p.wrap(w,500)
 assert y-ah>54,(s,y,ah)
 p.drawOn(c,x,y-ah)
 return ah
def page(n,title,sub=None,source='Kaynak: Proje kaynak kodu ve teknik dokümantasyon'):
 rect(0,0,W,H,'#FFFFFF');text(title,48,472,32,bold=True)
 if sub:para(sub,48,443,864,18,GRAY)
 text(source,48,27,10,GRAY);text(str(n),893,27,11,GRAY)
def bullet(s,x,y,w=400):
 rect(x,y-9,5,5,TEAL);return para(s,x+18,y,w-18,20)
def arrow(x1,y1,x2,y2):
 c.setStrokeColor(HexColor(TEAL));c.setLineWidth(2);c.line(x1,y1,x2,y2)
 if y1==y2:
  c.line(x2-7,y2+4,x2,y2);c.line(x2-7,y2-4,x2,y2)
 else:
  c.line(x2-4,y2+7,x2,y2);c.line(x2+4,y2+7,x2,y2)
# A plain cover suits this technical course talk.
rect(0,0,W,H,NAVY)
text('SİSTEM PROGRAMLAMA',55,450,18,'#7BD1CB')
text('Öğrenci Bilgi',55,336,48,'#FFFFFF',True)
text('Sistemi',55,277,48,'#FFFFFF',True)
para('C++17 ve libpqxx ile PostgreSQL<br/>Bash üzerinden Docker yönetimi',58,219,780,24,'#DCE9EE')
text(os.environ.get('SIS_PRESENTER', 'Şefik Yiğit Çeçen - 230304052'),58,89,18,'#FFFFFF')
text('Final proje - v1.0',58,60,14,'#9EBDC8')
c.showPage()
page(2,'İki konteyner, kalıcı veritabanı','Uygulama, PostgreSQL’e özel Docker ağı üzerinden bağlanır')
rect(48,280,225,94,LIGHT);text('Terminal',67,337,22,bold=True);text('./sis add / list / update / delete',67,305,13)
rect(327,280,245,94,LIGHT);text('Ubuntu uygulaması',345,337,22,bold=True);text('C++17, libpqxx, non-root',345,305,16)
rect(630,280,279,94,LIGHT);text('PostgreSQL',650,337,22,bold=True);text('Resmî postgres:latest imajı',650,305,16)
arrow(273,327,327,327);arrow(572,327,630,327)
text('docker exec',277,345,11,TEAL);text('TCP 5432',575,345,11,TEAL)
arrow(771,280,771,225);rect(630,148,279,76,'#E0F2EF');text('Named volume',650,191,22,bold=True);text('Konteynerden bağımsız veri',650,165,15)
para('Bash betikleri ağı ve konteynerleri kurar.<br/>Veritabanı portu ana makineye açılmaz.<br/>Docker Compose kullanılmaz.',48,222,510,21)
c.showPage()
page(3,'Öğrenci kaydı ve CLI komutları')
text('Veri modeli',48,405,23,bold=True)
for i,(a,b) in enumerate([('id','Pozitif tam sayı, benzersiz'),('name / surname','En fazla 100 UTF-8 bayt'),('department','Zorunlu, boş olamaz'),('email','Büyük/küçük harften bağımsız benzersiz')]):
 y=357-i*56;text(a,48,y,20,bold=True);para(b,235,y+18,660,20,GRAY)
rect(48,75,864,67,LIGHT)
text('./sis add --id 1001 --name Ali --surname Yilmaz',65,115,17)
text('          --dept CSE --email ali@school.edu',65,88,17)
c.showPage()
page(4,'Hata durumunda işlem geri alınır','Her yazma işlemi bir pqxx::work transaction kullanır')
text('Başarılı işlem',48,381,23,bold=True)
para('Parametreli SQL çalışır.<br/>commit() değişikliği kalıcılaştırır.',48,345,385,22)
text('Hatalı işlem',520,381,23,bold=True)
para('Exception işlem kapsamını sonlandırır.<br/>Transaction nesnesi rollback yapar.',520,345,390,22)
rect(48,112,864,123,LIGHT)
text('Canlı rollback örneği',67,201,22,bold=True)
para('Aynı transaction içinde aynı ID ile iki INSERT denenir.<br/>İkinci INSERT başarısız olur. İlk kayıt da veritabanında kalmaz.',67,178,820,21)
c.showPage()
page(5,'Bash betikleri yaşam döngüsünü yönetir')
rows=[('start.sh','Kaynakları oluşturur, DB’yi bekler, derler ve başlatır.'),('stop.sh','Konteynerleri ve ağı kaldırır. Verileri korur.'),('reset.sh --yes','Konteynerleri, ağı ve veri volume’ünü siler.'),('status.sh','Kaynak durumlarını ve DB hazırlığını gösterir.'),('push.sh v1.0','Uygulama imajını Docker Hub’a gönderir.')]
for i,(a,b) in enumerate(rows):
 y=397-i*59;text(a,48,y,20,bold=True);para(b,270,y+18,636,19)
text('Tekrar çalıştırma kontrolü: start.sh iki kez çalıştırılır',48,73,19,TEAL,True)
c.showPage()
page(6,'Testler uygulamayı ve Docker akışını sınar','Birim, PostgreSQL ve Docker kontrolleri CI üzerinde çalıştırılır')
text('Uygulama testleri',48,377,24,bold=True)
para('40 birim kontrolü<br/>18 PostgreSQL entegrasyon senaryosu',48,339,410,23)
para('Geçersiz giriş, benzersizlik, CRUD,<br/>SQL parametreleri ve rollback',48,249,410,20,GRAY)
text('CI ve konteyner testleri',526,377,24,bold=True)
para('GitHub Actions derleme ve ShellCheck çalıştırır.<br/><br/>Docker testi tekrar başlatmayı, veri kalıcılığını ve sıfırlamayı kontrol eder.',526,339,380,21)
text('Docker wrapper testinde bağlantı-kesinti senaryosu atlanır, native CI’da çalışır.',48,91,15,GRAY)
c.showPage()
page(7,'Canlı demo sırası')
steps=[('01','start.sh komutunu iki kez çalıştır'),('02','Öğrenci ekle, listele ve güncelle'),('03','Hatalı giriş ve tekrar eden ID göster'),('04','rollback-demo sonrası kaydın olmadığını doğrula'),('05','stop/start ile verinin kaldığını göster'),('06','Kaydı sil ve gerçek CI / Docker Hub kanıtlarını aç')]
for i,(num,s) in enumerate(steps):
 y=399-i*49;text(num,48,y,21,TEAL,True);para(s,108,y+18,800,22)
c.showPage()
page(8,'Teslim öncesi doğrulama')
text('Teknik doğrulama',48,389,24,bold=True)
para('Docker/Linux ortamında derle ve test et.<br/><br/>CI’ın başarılı olduğunu kontrol et.<br/><br/>İmajı herkese açık yayımla ve README bağlantısını doğrula.',48,350,395,22)
text('Öğrenci sorumlulukları',520,389,24,bold=True)
para('Gerçek GitHub etkinliğini kaydet.<br/><br/>Kodu açıklayabilecek şekilde prova yap.<br/><br/>Blackboard teslimini tamamla ve sunuma katıl.',520,350,385,22)
text('Sınırlar: Kimlik doğrulama, TLS ve yedekleme bu ders uygulamasının kapsamı dışındadır.',48,88,15,GRAY)
c.showPage()
c.save()
print(OUT)
