from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.colors import HexColor
import fitz, re
for name,ext in [('D',''),('DB','-Bold')]:
 fm.registerFont(TTFont(name,'/usr/share/fonts/truetype/dejavu/DejaVu'+'Sans'+ext+'.ttf'))
fm.registerFontFamily('D',normal='D',bold='DB')
ink='#151515'; grey='#414141'
def setup(fn,title,count):
 global c,total,n,out
 out=fn;c=Canvas(out,pagesize=(612,792));c.setAuthor('Hampshire County AI');c.setTitle(title);total=count;n=0
def bar(y,x=44,w=524,col='#9b9b9b',s=.7):
 c.setStrokeColor(HexColor(col));c.setLineWidth(s);c.line(x,792-y,x+w,792-y)
def tx(t,y,x=44,f=12,font='D',clr=ink,w=524,space=1.25,link=None):
 a=Paragraph(t,ParagraphStyle('t',fontName=font,fontSize=f,textColor=HexColor(clr),leading=f*space))
 _,h=a.wrap(w,800);assert y+h<750,(t,y+h)
 a.drawOn(c,x,792-y-h)
 if link:c.linkURL(link,(x,792-y-h,x+w,792-y),relative=0)
 return y+h
def new(tag,heading,foot):
 global n
 if n:c.showPage()
 n+=1
 tx('HAMPSHIRE COUNTY AI     /     STORY-TO-APP',19,f=9,font='DB')
 c.setFillColor(HexColor(grey));c.setFont('DB',9);c.drawRightString(568,765,tag.upper())
 bar(38);bar(751);c.setFont('D',9);c.drawString(44,25,foot);c.drawRightString(568,25,f'{n}  /  {total}')
 return tx(heading,53,font='DB',f=22)+10
def save():
 assert n==total;c.save()
 d=fitz.open(out)
 for i,p in enumerate(d):
  assert all(b[0]>41 and b[2]<570 and b[1]>15 and b[3]<778 for b in p.get_text('blocks'))
 print(out,len(d))
import json,sys,html
from pathlib import Path

STEPS = (
 ('The Ordinary World', 'We meet the heroes and see what everyday life is like.'),
 ('The Call to Adventure', 'Something unusual gives the heroes a chance to try something new.'),
 ('Crossing the Threshold', 'The heroes take the first step into the adventure.'),
 ('Tests and Challenges', 'The heroes discover problems along the way.'),
 ('The Greatest Challenge', 'The heroes face the hardest part of the adventure.'),
 ('The Hero’s Choice', 'The heroes make an important decision.'),
 ('The Reward', 'The heroes discover what comes from their efforts.'),
 ('The Return Home', 'The heroes return to everyday life and see what has changed.'),
)
# Flag common dangling references. A human-readable question still needs a
# separate meaning check. For example, "find out that ..." is a valid clause.
VAGUE = re.compile(r"\b(?:this|that|these|those|it)\s*\?|^what (?:happens|happened) next\s*\?|\b(?:this|that) (?:happen(?:ed|s)?|mean|feel)\b", re.I)

def block(text, size, gap=0, font='D', color=ink):
 p=Paragraph(text, ParagraphStyle('part',fontName=font,fontSize=size,
             leading=size*1.2,textColor=HexColor(color)))
 _,height=p.wrap(524,800)
 return p,height,gap

def draw_blocks(blocks, y):
 for para,height,gap in blocks:
  para.drawOn(c,44,792-y-height)
  y+=height+gap
 return y

def measure(blocks):
 return sum(h+gap for _,h,gap in blocks)

def worksheet(data,target):
 starter=data.get('story_starter')
 if not isinstance(starter,str) or not starter.strip():
  raise ValueError('Confirm the original story starter before making the worksheet.')
 stages=data['stages']
 if len(stages)!=len(STEPS):
  raise ValueError('Supply all eight steps. Leave missing story text empty.')
 title=data['title'].strip()
 if fm.stringWidth(title,'D',9)>450:
  raise ValueError('Use a shorter story title.')
 size=13.5 if data.get('early',False) else 12.5
 parts=[]
 for i,((heading,guide),stage) in enumerate(zip(STEPS,stages),1):
  a=html.escape(stage['story'].strip(),quote=False)
  question=stage['question'].strip()
  if not question or VAGUE.search(question):
   raise ValueError(f'Step {i}: name the specific person, action or situation in the question.')
  q=html.escape(question,quote=False)
  lines=[block(f'{i}.  {heading}',14.5,2,'DB'),block(guide,12,3,'D',grey)]
  if a:
   lines.append(block('<b>Our story</b>   '+a,size,2))
  label='Add a detail' if a else 'Not written yet'
  lines.append(block(f'<b>{label}</b>   {q}',size))
  parts.append(lines)

 # Reserve two handwriting lines per step. Let longer questions use the
 # space saved by shorter steps, then move whole steps if more room is needed.
 intro=[block('<b>Story starter</b>   '+html.escape(starter.strip(),quote=False),13,5),
        block('You can write, draw or tell your story.',12,8,'D',grey)]
 pages=[]
 for i,lines in enumerate(parts):
  if not pages or len(pages[-1][1])==4 or remaining<measure(lines)+58:
   top=90.5+(measure(intro) if not pages else 0)
   pages.append((top,[]))
   remaining=740-top
  remaining-=measure(lines)+58
  if remaining<0:
   raise ValueError('Shorten the step text or lay out a long starter separately.')
  pages[-1][1].append(lines)
 # Leave room on the last page for the read-back.
 if remaining<25:
  if len(pages[-1][1])==1:
   raise ValueError('Shorten the last step to leave room for reading back.')
  pages.append((90.5,[pages[-1][1].pop()]))
 setup(target,title+' • Hero’s Journey',len(pages))
 tag=title if fm.stringWidth(title.upper(),'DB',9)<275 else 'Hero’s Journey'
 for page,(top,group) in enumerate(pages):
  y=new(tag,'My Hero’s Journey',title)
  if page==0:
   y=draw_blocks(intro,y)
  last=page==len(pages)-1
  room=((715 if last else 740)-y-sum(map(measure,group)))/len(group)
  assert room>=57.99
  for lines in group:
   y=draw_blocks(lines,y)
   bar(y+room-39)
   bar(y+room-13)
   y+=room
  if last:
   tx('Read your story aloud. What would you like to keep or change?',718,font='DB',f=11.5)
 save()

if __name__=='__main__':
 worksheet(json.loads(Path(sys.argv[1]).read_text(encoding='utf8')),sys.argv[2])
