from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle

import os
OUT=Path(__file__).with_name('presentation.pdf')
ASSETS=Path(__file__).with_name('presentation-assets')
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
# Simple English presentation preview with small source-code images.
rect(0,0,W,H,NAVY)
text('SYSTEM PROGRAMMING',55,450,18,'#7BD1CB')
text('Student Information',55,336,48,'#FFFFFF',True)
text('System',55,277,48,'#FFFFFF',True)
para('A simple program to manage student records',58,211,790,25,'#DCE9EE')
text('Şefik Yiğit Çeçen - 230304052',58,89,18,'#FFFFFF')
text('Final project',58,60,14,'#9EBDC8')
c.showPage()
page(2,'What can the program do?')
for x,y,title,body in [(48,263,'Add','Save a new student'),(504,263,'List','See saved students'),(48,100,'Update','Change student details'),(504,100,'Delete','Remove a student')]:
    rect(x,y,408,131,LIGHT)
    text(title,x+22,y+83,29,TEAL,True)
    para(body,x+22,y+56,364,24)
text('Each record has an ID, name, surname, department and email.',48,69,20,GRAY)
c.showPage()
page(3,'How does the system work?')
for x,title,body in [(48,'Commands','What the user types'),(350,'Application','Runs the commands'),(652,'Database','Stores student records')]:
    rect(x,271,260,112,LIGHT)
    text(title,x+20,337,26,bold=True)
    text(body,x+20,301,18,GRAY)
arrow(308,326,350,326);arrow(610,326,652,326)
para('Docker runs the application and database in separate containers.',48,221,864,25)
para('A private network connects them.<br/>Saved data stays after the system is stopped and started.',48,153,864,24)
c.showPage()
page(4,'How is the data protected?',source='Source: src/database.cpp, Database::add (lines 37-42); src/validation.cpp')
for i,(title,body) in enumerate([
    ('Check input','Wrong input shows an error.'),
    ('Check repeated IDs','The same ID cannot be saved twice.'),
    ('Undo a failed change','If one step fails, the whole change is undone.')]):
    y=380-i*112
    text(title,48,y,25,TEAL,True)
    para(body,48,y-19,400,22)
text('Saving a student',484,413,21,TEAL,True)
c.drawImage(str(ASSETS/'data-safety-code.png'),484,181,width=428,height=222)
para('The change is saved only if all steps succeed.',484,155,428,20)
c.showPage()
page(5,'Starting and stopping the system',source='Source: scripts/start.sh, migrate and database check commands; scripts/stop.sh')
for i,(script,body) in enumerate([
    ('start.sh','Start the system'),
    ('stop.sh','Stop and keep the data'),
    ('reset.sh','Remove the project data'),
    ('status.sh','Show the system status'),
    ('push.sh','Upload the app image')]):
    y=390-i*59
    text(script,48,y,23,bold=True)
    para(body,48,y-9,390,20)
text('Check the database',484,389,23,TEAL,True)
c.drawImage(str(ASSETS/'startup-code.png'),484,230,width=428,height=146)
para('The application checks the database before it is ready to use.',484,204,428,22)
text('Stopping the system does not delete saved students.',48,70,21,TEAL,True)
c.showPage()
page(6,'Does the program work?',source='Source: local demo rehearsal log, 16 December 2026; native CI run 49583227076')
text('40',48,337,62,TEAL,True);text('unit checks',48,294,25,bold=True)
text('18',48,213,62,TEAL,True);text('database test scenarios',48,170,25,bold=True)
text('Successful test output',484,405,23,TEAL,True)
c.drawImage(str(ASSETS/'test-output.png'),484,200,width=428,height=190)
para('The tests check student records, wrong input and failed changes.',48,137,864,21)
text('Local Docker run: 17 passed, 1 expected skip.',48,81,19,GRAY)
text('The skipped case is tested in the separate CI run.',48,55,16,GRAY)
c.showPage()
page(7,'Live demonstration')
steps=[('01','Start the system'),('02','Add and list a student'),('03','Update the student details'),('04','Show an input error and an undone change'),('05','Restart and check that the data stays'),('06','Delete the student')]
for i,(num,body) in enumerate(steps):
    y=394-i*48
    text(num,48,y,23,TEAL,True)
    para(body,109,y+20,800,25)
c.showPage()
page(8,'What did I build?')
para('A command-line program for student records',48,389,864,29,bold=True)
para('An application and a database in separate containers',48,307,864,26)
para('Scripts to start, stop and check the system',48,233,864,26)
para('Tests to check the main functions',48,159,864,26)
text('Thank you',48,75,28,TEAL,True)
c.showPage()
c.save()
print(OUT)
