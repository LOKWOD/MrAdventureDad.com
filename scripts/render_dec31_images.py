from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
out=Path(__file__).parents[1]/'assets/images/photos'; out.mkdir(exist_ok=True)
def font(size):
    for p in ['/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf','/usr/share/fonts/truetype/liberation2/LiberationSans-Regular.ttf']:
        if Path(p).exists(): return ImageFont.truetype(p,size)
    return ImageFont.load_default()
def save(name, drawfn, bg):
    im=Image.new('RGB',(1600,900),bg); d=ImageDraw.Draw(im); drawfn(d); im.save(out/name, 'WEBP', quality=90, method=6)
def journal(d):
    d.rounded_rectangle((120,120,1480,780),36,fill='#f8f4e9'); d.rectangle((220,220,640,670),fill='#d8b07a'); d.rectangle((270,260,570,610),fill='#fffdf7'); d.ellipse((350,380,530,560),fill='#9ab88f'); d.line((440,360,440,590),fill='#58775f',width=10); d.rounded_rectangle((740,190,1200,690),20,fill='#fffdf7',outline='#324a42',width=10)
    for y in (300,370,440,510): d.line((800,y,1100,y),fill='#b6c6bb',width=12)
    d.ellipse((1035,545,1125,635),fill='#d29b61'); d.rounded_rectangle((1260,260,1340,620),30,fill='#4f6c68'); d.text((800,140),'LOOK • RECORD • LOOK AGAIN',font=font(42),fill='#31453e')
def hall(d):
    d.rounded_rectangle((120,150,1480,750),34,fill='#f7f0df'); d.rectangle((220,300,820,600),fill='#fffdf9',outline='#364b63',width=10)
    for y in (350,410,470,530): d.line((270,y,770,y),fill='#b3c4cf',width=14)
    d.ellipse((950,260,1220,540),fill='#b66943',outline='#6d3c2a',width=14); d.arc((1010,210,1320,500),190,350,fill='#6d3c2a',width=14); d.line((970,590,1200,590),fill='#3f5a71',width=16); d.ellipse((900,500,1000,600),fill='#8ea9b7'); d.text((210,205),'THREE HOURS • ONE RESET',font=font(42),fill='#334b62')
def ice(d):
    d.rounded_rectangle((120,140,1480,760),36,fill='#f8f4e9')
    for x in (280,680,1080):
        d.rounded_rectangle((x,300,x+240,580),20,fill='#d6edf3',outline='#355b68',width=10); d.polygon([(x+50,430),(x+120,370),(x+190,430),(x+155,510),(x+85,510)],fill='#fff',outline='#91c7d5'); d.rounded_rectangle((x+20,600,x+220,645),12,fill='#b98252')
    d.line((440,210,1160,210),fill='#d0a465',width=18); d.text((230,125),'THREE CUPS • ONE VARIABLE • 25 MINUTES',font=font(42),fill='#355b68')
def winter(d):
    d.polygon([(0,650),(260,420),(440,580),(660,340),(910,560),(1120,380),(1420,650),(1800,500),(1800,900),(0,900)],fill='#5f8291'); d.rectangle((0,680,1800,900),fill='#f7f9f5'); d.rectangle((1240,260,1600,560),fill='#f4d89e',outline='#f7f9f5',width=18); d.line((1420,260,1420,560),fill='#f7f9f5',width=14); d.line((1240,410,1600,410),fill='#f7f9f5',width=14); d.rectangle((340,560,700,740),fill='#b66e4c'); d.polygon([(300,560),(520,410),(740,560)],fill='#314d57'); d.rectangle((520,650,600,740),fill='#f1dfb2'); d.ellipse((1490,70,1610,190),fill='#e9f1f3'); d.text((100,120),'WINTER FIELD NOTES',font=font(60),fill='#f7f9f5')
save('family-nature-journal-categories.webp',journal,'#e7efe8'); save('national-baseball-hall-family-plan.webp',hall,'#dce8ef'); save('family-ice-melt-test.webp',ice,'#e9f1f3'); save('homepage-winter-cny.webp',winter,'#243a4a')
