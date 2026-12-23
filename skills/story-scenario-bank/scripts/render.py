"""Generate HCAI's student story starters from reviewed text."""
import html, io, json, os, re, sys
from pathlib import Path
import fitz
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph
from reportlab.lib.colors import HexColor

GROUPS=dict(zip('ABCDE',('Everyday Wonder','Friendship and Confidence','Bullying and Online Conflict',
                        'Getting Around and Staying Together','Community and Environmental Danger')))
BLACK='#171717'
GREY='#464646'
def check(condition,message):
    if not condition: raise ValueError(message)

def fonts():
    for name,ending in [('Book',''),('Bold','-Bold')]:
        fn='DejaVuSans'+ending+'.ttf'
        locations=[os.getenv('HCAI_FONTS','.'),'/usr/share/fonts/truetype/dejavu','/usr/local/share/fonts']
        path=next((Path(d)/fn for d in locations if (Path(d)/fn).exists()),None)
        check(path,'Set HCAI_FONTS to a directory containing '+fn)
        fm.registerFont(TTFont(name,str(path)))
    fm.registerFontFamily('Book',normal='Book',bold='Bold')
def valid(doc):
    check(doc['mode'] in ['oral','writer'] and doc['route'] in ['short','notebook'],'Check mode and route')
    ids=set()
    for e in doc['entries']:
        k=e['id']
        check(re.fullmatch(r'[ABCDE][0-9]{2,3}',k) and k not in ids,'Check ID '+str(k))
        ids.add(k)
        for field in ('title','place','activity'):
            check(isinstance(e[field],str) and e[field].strip(),k+' missing '+field)
        arr=e['scene']
        check(isinstance(arr,list) and len(arr)==2 and all(isinstance(s,str) and s.strip() for s in arr),k+' supply two short sentences')
        check('what happens next' not in ' '.join(arr).lower(),k+' ending question is automatic')
    check(ids,'No scenarios supplied')
def create(doc):
    buf=io.BytesIO()
    c=Canvas(buf,pagesize=(612,792))
    label='Story starters'
    c.setAuthor('Hampshire County AI')
    c.setTitle('HCAI Story World • '+label+' • '+doc['edition'])
    oral=doc['mode']=='oral'
    count=len(doc['entries'])+1
    def line(y,x=44,w=524,weight=.65,color='#949494'):
        c.setStrokeColor(HexColor(color));c.setLineWidth(weight);c.line(x,792-y,x+w,792-y)
    def words(t,y,size=12,bold=False,x=44,w=524,color=BLACK,leading=1.27):
        font='Bold' if bold else 'Book'
        for ch in t:check(ord(ch) in fm.getFont(font).face.charWidths,repr(ch)+' needs a different font')
        p=Paragraph(html.escape(t,quote=False),ParagraphStyle('a',fontName=font,fontSize=size,leading=size*leading,textColor=HexColor(color)))
        h=p.wrap(w,790)[1]
        check((y==760 and y+h<776) or y+h<744,f'{key} {label} overflows near {t[:40]}')
        p.drawOn(c,x,792-y-h)
        return y+h
    def right(t,y,size=9):
        check(fm.stringWidth(t,'Bold',size)<250,'Shorten '+t)
        c.setFillColor(HexColor(GREY));c.setFont('Bold',size);c.drawRightString(568,792-y,t)
    def frame(i,key,group):
        words('HAMPSHIRE COUNTY AI     /     STORY WORLD',22,9,True)
        right(label.upper()+'    /    '+doc['edition'].upper(),31)
        line(43,weight=1.1,color=BLACK)
        c.setFillColor(HexColor(BLACK));c.roundRect(44,792-79,48,23,4,fill=1,stroke=0)
        c.setFont('Bold',11);c.setFillColor(HexColor('#ffffff'));c.drawCentredString(68,792-71,key)
        words(group,59,12,True,102,466)
        line(752)
        words('HCAI   •   Story World Scenario Bank',760,9,False,color=GREY)
        right(f'{key}      /      {i} of {count}',769)
    for i,e in enumerate(doc['entries'],1):
        key=e['id'];frame(i,key,GROUPS[key[0]])
        y=words(e['title'],90,23,True)+5
        y=words(e['place']+'   /   '+e['activity'],y,12.2,False,color=GREY)+11
        line(y)
        y+=17
        for part in e['scene']:
            y=words(part,y,16 if oral else 14.3,leading=1.38)+12
        y=words('What happens next?',y+2,16,True)+6
        cue='Tell it, act it out or draw what happens.' if oral else 'If you have a first idea, write or draw it here. You can also tell it aloud.'
        if doc['route']=='notebook' and not oral:cue+=' Bring the scene and any ideas to Part 1 of your notebook.'
        y=words(cue,y,12,color=GREY)+12
        check(y<635,key+' needs more response space')
        for y0 in range(723,int(y+18),-33):line(y0)
        c.showPage()
    key='+';frame(count,key,'My story')
    y=words('What happens next?',94,23,True)+18
    words('Name ___________________________      Story number __________',y,13)
    words('Use this page if you want more room. Draw, write or tell your story.',y+34,12.8)
    c.setStrokeColor(HexColor('#999999'));c.setLineWidth(.7);c.rect(44,792-444,524,230)
    for yy in range(481,738,34):line(yy)
    c.showPage()
    c.save()
    data=buf.getvalue()
    with fitz.open(stream=data,filetype='pdf') as pdf:
        check(len(pdf)==count,'page count')
        for i,p in enumerate(pdf):
            t=' '.join(p.get_text().split())
            for block in p.get_text('blocks'):
                check(block[0]>=42 and block[1]>=15 and block[2]<570 and block[3]<778,'page bounds')
            if i<len(doc['entries']):
                e=doc['entries'][i]
                check(e['id'] in t and e['title'] in t,'title / ID mismatch')
                check('What happens next?' in t and 'Possible app directions' not in t,'writer fields')
                check(all(' '.join(u.split()) in t for u in e['scene']),'check extracted text')
    return data
if __name__=='__main__':
    doc=json.loads(Path(sys.argv[1]).read_text(encoding='utf8'))
    valid(doc);fonts()
    output=Path(sys.argv[2]);output.mkdir(parents=True,exist_ok=True)
    file=output/'HCAI-Story-Starters.pdf'
    file.write_bytes(create(doc))
    print(file)
