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
c.setTitle('Student Information System - System Programming')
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
def page(n,title,sub=None,source='Source: Project code and technical documentation'):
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
text('SYSTEM PROGRAMMING',55,450,18,'#7BD1CB')
text('Student Information',55,336,48,'#FFFFFF',True)
text('System',55,277,48,'#FFFFFF',True)
para('C++17 and libpqxx with PostgreSQL<br/>Docker orchestration with Bash',58,219,780,24,'#DCE9EE')
text(os.environ.get('SIS_PRESENTER', 'Şefik Yiğit Çeçen - 230304052'),58,89,18,'#FFFFFF')
text('Final project - v1.0',58,60,14,'#9EBDC8')
c.showPage()
page(2,'Two containers, persistent data','The application connects to PostgreSQL over a private Docker network')
rect(48,280,225,94,LIGHT);text('Terminal',67,337,22,bold=True);text('./sis add / list / update / delete',67,305,13)
rect(327,280,245,94,LIGHT);text('Ubuntu application',345,337,22,bold=True);text('C++17, libpqxx, non-root',345,305,16)
rect(630,280,279,94,LIGHT);text('PostgreSQL',650,337,22,bold=True);text('Official postgres:latest image',650,305,16)
arrow(273,327,327,327);arrow(572,327,630,327)
text('docker exec',277,345,11,TEAL);text('TCP 5432',575,345,11,TEAL)
arrow(771,280,771,225);rect(630,148,279,76,'#E0F2EF');text('Named volume',650,191,22,bold=True);text('Data survives container removal',650,165,15)
para('Bash scripts create the network and containers.<br/>The database port is not published to the host.<br/>Docker Compose is not used.',48,222,510,21)
c.showPage()
page(3,'Student records and CLI commands')
text('Data model',48,405,23,bold=True)
for i,(a,b) in enumerate([('id','Positive integer, unique'),('name / surname','Up to 100 UTF-8 bytes'),('department','Required, cannot be blank'),('email','Unique, case-insensitive')]):
 y=357-i*56;text(a,48,y,20,bold=True);para(b,235,y+18,660,20,GRAY)
rect(48,75,864,67,LIGHT)
text('./sis add --id 1001 --name Ali --surname Yilmaz',65,115,17)
text('          --dept CSE --email ali@school.edu',65,88,17)
c.showPage()
page(4,'A failed operation rolls back','Each write operation uses a pqxx::work transaction')
text('Successful operation',48,381,23,bold=True)
para('Execute parameterized SQL.<br/>commit() makes the change persistent.',48,345,385,22)
text('Failed operation',520,381,23,bold=True)
para('An exception exits the transaction scope.<br/>The transaction object rolls back.',520,345,390,22)
rect(48,112,864,123,LIGHT)
text('Live rollback example',67,201,22,bold=True)
para('Two INSERTs use the same ID in one transaction.<br/>The second INSERT fails. The first record is also rolled back.',67,178,820,21)
c.showPage()
page(5,'Bash scripts manage the lifecycle')
rows=[('start.sh','Creates resources, waits for the DB, builds and starts.'),('stop.sh','Removes containers and the network. Keeps data.'),('reset.sh --yes','Removes containers, the network and the data volume.'),('status.sh','Shows resource status and database readiness.'),('push.sh v1.0','Pushes the application image to Docker Hub.')]
for i,(a,b) in enumerate(rows):
 y=397-i*59;text(a,48,y,20,bold=True);para(b,270,y+18,636,19)
text('Idempotency check: run start.sh twice',48,73,19,TEAL,True)
c.showPage()
page(6,'Tests cover the application and Docker','Unit, PostgreSQL and Docker checks run in CI')
text('Application tests',48,377,24,bold=True)
para('40 unit checks<br/>18 PostgreSQL integration scenarios',48,339,410,23)
para('Invalid input, uniqueness, CRUD,<br/>SQL parameters and rollback',48,249,410,20,GRAY)
text('CI and container tests',526,377,24,bold=True)
para('GitHub Actions runs the build and ShellCheck.<br/><br/>Docker tests check repeated starts, data persistence and reset.',526,339,380,21)
text('The Docker wrapper skips the connection-failure case; native CI runs it.',48,91,15,GRAY)
c.showPage()
page(7,'Live demo sequence')
steps=[('01','Run start.sh twice'),('02','Add, list and update a student'),('03','Show invalid input and a duplicate ID'),('04','Verify that rollback-demo leaves no record'),('05','Show that data survives stop/start'),('06','Delete the record and open the CI / Docker Hub results')]
for i,(num,s) in enumerate(steps):
 y=399-i*49;text(num,48,y,21,TEAL,True);para(s,108,y+18,800,22)
c.showPage()
page(8,'Final checks and responsibilities')
text('Technical checks',48,389,24,bold=True)
para('Build and test in Docker/Linux.<br/><br/>Check that CI passes.<br/><br/>Publish the image and verify the public README link.',48,350,395,22)
text('Student responsibilities',520,389,24,bold=True)
para('Maintain real GitHub activity.<br/><br/>Rehearse and be ready to explain the code.<br/><br/>Submit on Blackboard and attend the presentation.',520,350,385,22)
text('Scope: Authentication, TLS and backups are outside this course application.',48,88,15,GRAY)
c.showPage()
c.save()
print(OUT)
