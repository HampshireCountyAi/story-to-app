"""Render a Story-to-App Discovery Packet from a facilitator-reviewed lesson."""
import html
import io
import json
import os
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.colors import Color
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph
from reportlab.lib.pagesizes import letter

X, W, BOTTOM = 42, 528, 735
H = letter[1]


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def fonts():
    dirs = [os.getenv('HCAI_FONTS', '.'), '/usr/share/fonts/truetype/dejavu',
            '/usr/local/share/fonts']
    for alias, suffix in [('Plain', ''), ('Heavy', '-Bold')]:
        file = next((Path(d) / ('DejaVuSans' + suffix + '.ttf') for d in dirs
                     if (Path(d) / ('DejaVuSans' + suffix + '.ttf')).is_file()), None)
        require(file, 'Set HCAI_FONTS to a directory with both DejaVu Sans fonts.')
        pdfmetrics.registerFont(TTFont(alias, str(file)))
    pdfmetrics.registerFontFamily('Plain', normal='Plain', bold='Heavy')


def validate(doc):
    units = doc['units']
    ids = [u['id'] for u in units]
    require(ids and len(set(ids)) == len(ids), 'Provide unique topic IDs')
    refs = [s['id'] for s in doc['sources']]
    require(len(set(refs)) == len(refs), 'Duplicate source ID')
    for s in doc['sources']:
        url = urlsplit(s.get('url', ''))
        require((url.scheme in ('http', 'https') and url.netloc) or
                (not s.get('url') and s.get('locator')), 'Check source ' + s['id'])
    used, terms = set(), {}
    for u in units:
        k, words = u['id'], u['words']
        require(re.fullmatch('[A-Za-z]+[0-9]+', k), 'Topic ID needs letters and digits')
        require(len(u['history']) == len(u['retell']) == 3, k+' needs three history beats and retell stems')
        require(2 <= len(u['modern']) <= 3, k+' needs two or three modern paragraphs')
        readings = [b for _, b in u['history']] + u['modern']
        for t in readings:
            cited = set(re.findall(r'\[([A-Za-z0-9]+)\]', t))
            require(cited and cited <= set(refs), k+' check sources in '+t[:45])
            used |= cited
        reading = ' '.join(readings).casefold().replace('**','')
        require(3 <= len(words) <= 9, k+' needs a bank of 3–9 terms')
        for word, meaning in words.items():
            key = word.removeprefix('★ ').casefold()
            require(meaning.strip() and word.casefold() in reading, k+' introduce and define '+word)
            require(terms.setdefault(key, (word, meaning)) == (word, meaning), 'Inconsistent term '+word)
        require(set(u.get('shared', [])) <= words.keys(), k+' unknown word on team page')
        require(set(u['order']) <= words.keys(), k+' use bank terms for matchups')
        for col in ['order', 'moments']:
            require(3 <= len(set(u[col])) == len(u[col]) <= 8, k+' use 3–8 distinct '+col)
        require(u['back'].strip() and u['fit'].strip(), k+' needs benefit and limitation prompts')
    require(used == set(refs), 'Uncited references '+str(set(refs)-used))


class Packet:
    def __init__(self, doc):
        self.d = doc
        self.buf = io.BytesIO()
        self.c = canvas.Canvas(self.buf, pagesize=letter)
        self.c.setTitle(doc['title']+' | Discovery Packet')
        self.c.setAuthor('Hampshire County AI')
        self.n = 0
        self.index = {}
        self.early = doc.get('early', False)
        self.body = 13.4 if self.early else 12.7
        self.step = 27 if self.early else 24
        self.last = 3 + 5*len(doc['units'])
        self.y = 0

    def rule(self, y, a=X, b=X+W, gray=.45, width=.7):
        c = self.c
        c.setStrokeGray(gray)
        c.setLineWidth(width)
        c.line(a,H-y,b,H-y)

    def single(self, txt, x, y, size=10, bold=False, right=False, gray=.12, limit=W):
        font = 'Heavy' if bold else 'Plain'
        require(pdfmetrics.stringWidth(txt,font,size) <= limit, 'Shorten label '+txt)
        self.c.setFillGray(gray)
        self.c.setFont(font,size)
        (self.c.drawRightString if right else self.c.drawString)(x,H-y,txt)

    def text(self, t, size=None, bold=False, x=X, width=W, top=None, gap=7,
             gray=.08, measure=False, link=None, leading=1.24):
        size = size or self.body
        font = 'Heavy' if bold else 'Plain'
        t = t.strip()
        rich = re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',html.escape(t, quote=False))
        style = ParagraphStyle('text', fontName=font, fontSize=size, leading=size*leading,
                               textColor=Color(gray,gray,gray),splitLongWords=1)
        p = Paragraph(rich,style)
        h = p.wrap(width,800)[1]
        if measure:
            return h
        for ch in set(t):
            require(ch.isspace() or ord(ch) in pdfmetrics.getFont(font).face.charWidths,
                    'Unsupported glyph '+repr(ch))
        y = self.y if top is None else top
        require(y+h<=BOTTOM+1,'Shorten page %d near %s' % (self.n,t[:58]))
        p.drawOn(self.c,x,H-y-h)
        if link:
            self.c.linkURL(link,(x,H-y-h,x+width,H-y),relative=0,thickness=0)
        if top is None:
            self.y += h+gap
        return h

    def start(self, key, label, title, tag='', bank=None, adult=False):
        if self.n:
            self.c.showPage()
        self.n += 1
        self.index[key] = self.n
        c = self.c
        c.bookmarkPage('page%d'%self.n)
        c.addOutlineEntry(title, 'page%d'%self.n)
        self.single('HCAI   /   STORY-TO-APP', X, 35, 9.5, True)
        self.single(self.d['title'].upper() if self.n>1 else 'DISCOVERY PACKET',
                    X+W,35,9.5,True,True,limit=348)
        self.rule(45,gray=.12,width=1.2)
        self.single(label.upper(),X,67,10.5,True,gray=.25,limit=W-(pdfmetrics.stringWidth(tag,'Heavy',10)+16 if tag else 0))
        if tag:
            self.single(tag,X+W,67,10,True,True,gray=.25,limit=245)
        self.y=77
        size = 26 if key=='open' else 20
        self.text(title,size,True,gap=12,leading=1.12)
        if bank:
            self.bank(bank)
        self.rule(750,gray=.2)
        self.single('HAMPSHIRE COUNTY AI     /     '+('FACILITATOR' if adult else 'DISCOVERY'),X,768,9,True)
        footer = 'Facilitator   /   '+str(self.n) if adult else f"{self.d['name']}    /    {self.n} of {self.last}"
        self.single(footer,X+W,768,10,True,True,limit=268)

    def bank(self,words):
        items=list(words.items())
        size=11.45
        width=(W-36)/2
        rows=[f'**{k}** – {v}' for k,v in items]
        heights=[self.text(r,size,width=width,measure=True,leading=1.16)+3 for r in rows]
        cut=min(range(1,len(items)),key=lambda n:abs(sum(heights[:n])-sum(heights[n:]))) if len(items)>1 else 1
        h=max(sum(heights[:cut]),sum(heights[cut:]))+31
        self.c.setFillGray(.953)
        self.c.roundRect(X,H-self.y-h,W,h,7,fill=1,stroke=0)
        self.single('WORD BANK', X+9,self.y+15,9,True)
        if any(k.startswith('★') for k in words):
            self.single('★  SI term',X+W-10,self.y+15,9,True,True)
        for j,col in enumerate([rows[:cut],rows[cut:]]):
            y=self.y+23
            for r in col:
                y += self.text(r,size,x=X+9+j*(width+18),width=width,top=y,leading=1.16)+3
        self.y += h+13

    def prompts(self, qs, counts=None, end=727):
        counts = counts or [2]*len(qs)
        heights=[self.text(q,bold=True,measure=True) for q in qs]
        extra=end-self.y-sum(heights)-self.step*sum(counts)
        require(extra>=6*(len(qs)-1),'Shorten prompts or reading on page %s by %d points' %
                (self.n,6*(len(qs)-1)-extra))
        before=min(14, max(0,(extra-9*len(qs))*.22))
        self.y+=before
        gap=min(42,(extra-before)/max(1,len(qs)-1))
        for q,ct in zip(qs,counts):
            self.text(q,bold=True,gap=0)
            for _ in range(ct):
                self.y+=self.step
                self.rule(self.y)
            self.y+=gap

    def endnote(self,s):
        self.text(s,11,gray=.21,top=715)

    def opening(self):
        d=self.d
        self.start('open','My story. My growing ideas.',d['title'],d['version'])
        self.text('Name _______________________________       Date ______________',12,gap=17)
        paragraphs = [p.strip() for p in d['story'].splitlines() if p.strip()]
        require(paragraphs, 'The child’s story is missing')
        for paragraph in paragraphs:
            self.text(paragraph,gap=8)
        self.y+=3
        self.text(d['question'],bold=True,gap=15)
        self.rule(self.y)
        self.y+=12
        self.text('Two ways to grow an idea',17,True)
        self.text('**Add a little.** Keep a useful part of your idea. Borrow one thing from a real person’s story and try a small change.')
        self.text('**Make a new connection.** Put two ideas together in a surprising way. What could the two ideas do together?',gap=17)
        self.text('Your route',16,True)
        route=[(2+i*5,6+i*5,u['short']) for i,u in enumerate(d['units'])]
        for a,b,topic in route+[(self.last-1,self.last,'Share your ideas and choose what to build')]:
            self.rule(self.y,gray=.68)
            self.y+=6
            self.single(f'{a}–{b}',X,self.y+12,12,True)
            self.text(topic,12.5,x=X+65,width=W-65,gap=7)
        self.y+=9
        self.text('Read with a helper, draw, point or say your ideas aloud. A helper can write your exact words. Pause after any page.',12.3)
        if any(k.startswith('★') for u in d['units'] for k in u['words']):
            self.text('**★** marks a word about synthetic intelligence (SI), also called AI.',11.8)

    def unit(self,u):
        k=u['id']
        def page(n,section,title):
            self.start(k+['','now','add','match','ideas'][n-1],
                       k+'   /   '+section,title,f'{n} of 5',u['words'])
        page(1,'Then',u['then_title'])
        self.text('**In '+self.d['owner']+' story,** '+u['anchor'])
        self.text('Another story   /   '+u['activity'],13.5,True)
        for name,(date,story) in zip(['First','Then','Later'],u['history']):
            self.text(f'**{name} • {date}.** {story}',gap=6)
        self.prompts(u['retell'])
        page(2,'Now',u['now_title'])
        for para in u['modern']:
            self.text(para,gap=9)
        self.text(u['today'],bold=True,gap=0)
        for _ in range(2):
            self.y+=self.step
            self.rule(self.y)
        self.y+=14
        self.text('Back to '+self.d['owner']+' story',16,True)
        self.prompts([u['back'],u['fit']])
        page(3,'Add a Little   /   '+k+'.0',u['add_title'])
        self.text(u['keep'])
        self.text('Keep one useful part. Borrow one idea from the reading. Try changing just one thing.')
        self.prompts([u['already'],'One idea I could borrow is…','One small change I could make is…',
                      'With my change, someone could…'],end=686)
        self.endnote('Save idea '+k+'.0. You can still choose your original idea.')
        page(4,'Make Matchups',u['short'])
        self.text('Draw three lines. Try one easy connection and two surprising ones. You may use a word again, change a line or add your own idea.')
        self.y+=10
        mid=self.y
        for side,(head,entries) in enumerate([('Ideas from the reading',u['order']),
                                                ('Actions in '+self.d['owner']+' story',u['moments'])]):
            left=X+side*335
            height=self.text(head,12.2,True,x=left,width=193,top=mid)
            require(height<=32,'Shorten matchup column heading')
            self.rule(mid+32,left,left+193)
            start=mid+40
            step=(690-start)/(len(entries)+1)
            for i,phrase in enumerate(entries+['My own ____________']):
                cy=start+(i+.5)*step
                h=self.text(phrase,13.1,width=175,measure=True)
                require(h<=step-4,'Shorten matchup entry '+phrase)
                self.text(phrase,13.1,x=left+side*18,width=175,top=cy-h/2)
                self.c.setLineWidth(1)
                self.c.setStrokeGray(.16)
                self.c.circle(left+(186 if side==0 else 6),H-cy,3,stroke=1)
        self.endnote('Any two ideas can go together. Turn the page to tell what you imagined.')
        page(5,'Brainstorm','My Three New Ideas')
        self.text('Follow the lines you drew. Write or tell one short idea for each line.')
        step=(697-self.y)/3
        require(step>=121, 'Shorten bank for three short ideas on '+k)
        stem=u.get('idea_stem','In my app, I could…')
        for n in (1,2,3):
            top=self.y
            self.text(f'Idea {k}.{n}',13.5,True,gap=7)
            self.text('I connected ____________________ with ____________________.',13,gap=9)
            self.text(stem,13.3,True,gap=0)
            require(self.y+self.step*2<=top+step-6,'Shorten idea stem for '+k)
            self.rule(self.y+self.step)
            self.rule(self.y+self.step*2)
            self.y=top+step
        self.endnote('Circle any ideas to share. You can pick '+k+'.0, too. Save all four. Pause here.')
        self.index[k+'end']=self.n

    def team(self):
        bank={}
        for u in self.d['units']:
            words=u['words']
            requested=u.get('shared') or list(words)[:2]
            for word in words:
                if word in requested or word.startswith('★'):
                    bank[word]=words[word]
        self.start('share','Team   /   Talk together','Share and Add',bank=bank)
        self.text('Show a partner one of your ideas. Ask, “What would you keep or add?” Listen to your partner’s idea, too. A helper can be your partner.')
        self.prompts(['The idea I shared was…','My partner suggested…',
                      'One idea I offered my partner was…','After talking, I want to keep or change…'],end=683)
        self.endnote('You decide which suggestions belong in your invention.')
        self.start('choose','Team   /   My choice','Choose What to Build',bank=bank)
        self.text('Look back at all your ideas. Choose your original idea, one small change or a matchup. You can put ideas together, too.')
        self.prompts(['I choose the idea called or numbered…','My idea could help ______________ by…',
                      'Another idea I thought about was…','I like my choice because…',
                      'Optional • A second idea would add…'],counts=[1,2,2,2,1],end=688)
        self.endnote('Keep the rest of your ideas for later. Your Discovery Packet ends here.')
        require(self.n == self.last, 'Student page count mismatch')

    def adults(self):
        def ensure(h):
            if self.y+h>BOTTOM:
                self.start('notes'+str(self.n),'Facilitator   /   Continued','Reading notes',adult=True)
        self.start('adult','Facilitator   /   Keep separate','Using the packet',adult=True)
        self.text(f'Print pages 1–{self.last} for the child. Keep pages {self.last+1} onward for yourself.',13,True)
        self.text('Read aloud as needed. Let the child point or draw, or write down their exact words. Pause after each topic. No websites or app are needed for the readings.',12.2)
        self.text(self.d['guide'],12.2)
        for u in self.d['units']:
            k=u['id']
            head=f"Pages {self.index[k]}–{self.index[k+'end']}   /   "+u['short']
            ensure(self.text(head,13,True,measure=True)+self.text(u['focus'],12,measure=True)+32)
            self.y+=4
            self.rule(self.y)
            self.y+=8
            self.text(head,13,True,gap=4)
            self.text(u['focus'],12,gap=8)
        for title,t in [('Keep the choice with the child',
                    f"Share on page {self.last-1}. Choose on page {self.last}. Keep the original idea, the partner’s suggestion and the child’s choice distinct. There is no answer key for inventions. Save the chosen idea and the child’s wording for later planning."),
                    ('Before moving on',self.d['safety'])]:
            ensure(self.text(t,12,measure=True)+34)
            self.text(title,13,True,gap=4)
            self.text(t,12)
        def start_source():
            self.start('sources'+str(self.n),'Facilitator   /   Research','Reading sources',adult=True)
            self.text('Checked '+self.d['checked']+'. Select a source title to open the original.',11.5)
        start_source()
        group=None
        for ref in self.d['sources']:
            title='['+ref['id']+']  '+ref['title']
            url=ref.get('url')
            t=ref['note'] if url else ref['locator']+'  '+ref['note']
            h=self.text(title,11.7,True,measure=True)+self.text(t,11.3,measure=True)+17
            if self.y+h+(34 if group!=ref['group'] else 0)>BOTTOM:
                start_source()
                group=None
            if group!=ref['group']:
                group=ref['group']
                self.rule(self.y)
                self.y+=6
                self.text(group,13.5,True,gap=8)
            self.text(title,11.7,True,link=url,gap=2)
            self.text(t,11.3,gap=11,gray=.21)

    def render(self,path):
        self.opening()
        for u in self.d['units']:
            self.unit(u)
        self.team()
        self.adults()
        self.index['total']=self.n
        self.c.save()
        Path(path).write_bytes(self.buf.getvalue())
        return self.index


def render(doc,path):
    fonts()
    validate(doc)
    idx=Packet(doc).render(path)
    print(json.dumps(idx,ensure_ascii=False))
    return idx


if __name__=='__main__':
    render(json.loads(Path(sys.argv[1]).read_text(encoding='utf8')), sys.argv[2])
