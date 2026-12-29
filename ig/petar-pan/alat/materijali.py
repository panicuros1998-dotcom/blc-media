import subprocess,random,os
from PIL import Image
F='/usr/share/fonts/truetype/google-fonts/'
D='#1F2529';A='#383E42';Y='#F6B733';L='#E9EDEE';M='#8C979C'
def win(x,y,w,h,fr,glass,sash=2,t=None,handle=True,line='#0003'):
    t=t or w*.05; s=f'<g transform="translate({x},{y})"><rect width="{w}" height="{h}" fill="{fr}"/>'
    s+=f'<rect x="1" y="1" width="{w-2}" height="{h-2}" fill="none" stroke="{line}" stroke-width="2"/>'
    sw=(w-t*(sash+1)*.9)/sash
    for i in range(sash):
        px=t*.9+i*(sw+t*.9);gx=px+t*.8;gy=t*1.7;gw=sw-t*1.6;gh=h-t*3.4
        s+=f'<rect x="{px}" y="{t*.9}" width="{sw}" height="{h-t*1.8}" fill="{fr}" stroke="{line}" stroke-width="2"/>'
        s+=f'<rect x="{gx}" y="{gy}" width="{gw}" height="{gh}" fill="{glass}" stroke="{line}" stroke-width="2"/>'
        s+=f'<path d="M{gx+gw*.12},{gy+gh} L{gx+gw*.62},{gy} L{gx+gw*.86},{gy} L{gx+gw*.36},{gy+gh}Z" fill="#fff" opacity=".16"/>'
    if handle: s+=f'<rect x="{t*.9+sw-t*.55}" y="{h*.47}" width="{t*.3}" height="{h*.12}" rx="{t*.1}" fill="{M}"/>'
    return s+'</g>'
def svg(w,h,b,st=''): return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="position:absolute;{st}"><defs><linearGradient id="n" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4A5A64"/><stop offset="1" stop-color="#2C383F"/></linearGradient><linearGradient id="d" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#A9C6D3"/><stop offset="1" stop-color="#DCE8EC"/></linearGradient><linearGradient id="y" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFD67A"/><stop offset="1" stop-color="{Y}"/></linearGradient></defs>{b}</svg>'
def facade(H,rows,seed=4):
    random.seed(seed);b=''
    for r in range(rows):
        b+=f'<rect x="0" y="{r*210+190}" width="1080" height="6" fill="#0004"/>'
        for c in range(5): b+=win(45+c*204,r*210+20,174,150,'#59636A' ,'url(#y)' if random.random()<.36 else 'url(#n)',handle=False)
    return svg(1080,H,b,'left:0;bottom:0')
def page(name,body,bg,fg,h=1350,n=None):
    dark=bg in(D,A)
    top='' if n is None else f'<div class=n>{n}</div>'
    mt=200 if h==1920 else 64
    html=f'''<meta charset=utf8><style>
@font-face{{font-family:P;src:url(file://{F}Poppins-Bold.ttf);font-weight:700}}@font-face{{font-family:P;src:url(file://{F}Poppins-Medium.ttf);font-weight:500}}@font-face{{font-family:P;src:url(file://{F}Poppins-Regular.ttf);font-weight:400}}
*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:{h}px;background:{bg};color:{fg};font-family:P;position:relative;overflow:hidden}}
.w{{position:absolute;left:72px;top:{mt}px;font-weight:700;font-size:30px;z-index:3}}.n{{position:absolute;right:72px;top:{mt}px;font-size:30px;font-weight:500;z-index:3}}
h1{{font-size:104px;line-height:1.06;font-weight:700;letter-spacing:-3px}}h2{{font-size:76px;line-height:1.1;font-weight:700;letter-spacing:-2px}}p{{font-size:42px;line-height:1.42}}
.b{{position:absolute;left:72px;right:72px;z-index:2}}.r{{border-top:3px solid {'#fff3' if dark else '#0002'};padding:26px 0;font-size:46px;font-weight:500}}.r small{{display:block;font-size:36px;font-weight:400;opacity:.8}}
.t{{display:inline-block;background:{Y};color:{D};font-weight:700;font-size:72px;padding:14px 34px;letter-spacing:-1px}}</style><div class=w>Petar Pan Semlin</div>{top}{body}'''
    open('pp/t.html','w').write(html)
    subprocess.run(['google-chrome','--headless','--no-sandbox','--disable-gpu','--hide-scrollbars','--allow-file-access-from-files',f'--window-size=1080,{h}','--screenshot=pp/t.png','file:///home/claude/pp/t.html'],check=True,capture_output=True)
    Image.open('pp/t.png').convert('RGB').crop((0,0,1080,h)).save(f'pp/out/{name}.jpg',quality=92)
def cta(name,t,p,n):
    page(name,f'<div class=b style="top:230px"><h1>{t}</h1><p style="margin:44px 0 60px">{p}</p><div class=t>064 999 7771</div></div>'+facade(430,2,9),D,'#fff',n=n)
rows=lambda x:''.join(f'<div class=r>{a}<small>{b}</small></div>' for a,b in x)
def chips(t,l,dark):
    bg,fg=('#fff',D) if dark else (D,'#fff')
    return f'<p style="font-weight:700;color:{Y if dark else D};margin:0 0 20px;font-size:44px">{t}</p><div style="display:flex;flex-wrap:wrap;gap:18px;margin-bottom:54px">'+''.join(f'<span style="background:{bg};color:{fg};font-weight:700;font-size:54px;padding:12px 32px">{c}</span>' for c in l)+'</div>'
def shutter(x,y,w,h,down,rondo=False):
    s=f'<g transform="translate({x},{y})">'+win(0,90,w,h-90,'#59636A','url(#y)',2,t=22).replace('<g transform="translate(0,90)">','<g transform="translate(0,90)">')
    sh=(h-110)*down;n=int(sh/26)
    for i in range(n): s+=f'<rect x="14" y="{90+i*26}" width="{w-28}" height="24" rx="5" fill="#C3CCD0"/>'
    s+=f'<rect x="0" y="84" width="16" height="{h-84}" fill="#8C979C"/><rect x="{w-16}" y="84" width="16" height="{h-84}" fill="#8C979C"/>'
    s+=(f'<path d="M-14 96V56Q-14 0 46 0H{w-46}Q{w+14} 0 {w+14} 56V96Z" fill="#E9EDEE"/>' if rondo else f'<rect x="-14" y="0" width="{w+28}" height="96" fill="#E9EDEE"/>')
    return s+'</g>'
def glass(x,n):
    s=''
    for i in range(n): s+=f'<rect x="{x+i*92}" y="30" width="30" height="330" fill="#A9C6D3" stroke="#fff" stroke-width="3"/>'
    for i in range(n-1): s+=f'<rect x="{x+30+i*92}" y="318" width="62" height="42" fill="#59636A"/>'
    return s
N=6
page('m1','<div class=b style="top:160px"><h1 style="font-size:100px">Znaš od čega ti je prozor?</h1><p style="margin-top:26px">Kod nas piše tačno: profil, staklo, okov i roletna.</p></div>'+svg(1080,720,shutter(90,40,410,600,.38)+shutter(580,40,410,600,.12,True),'left:0;bottom:40px'),D,'#fff',n=f'1/{N}')
page('m2','<div class=b style="top:180px"><h2 style="margin-bottom:56px">Profili koje radimo</h2>'+chips('PVC',['Salamander','Decco','Ramplast','Kunstherm'],False)+chips('ALU',['Alumil','Elvial','Aluminco'],False)+'</div>'+svg(1080,430,win(72,30,450,560,'#fff','url(#d)',2,t=26)+win(558,30,450,560,A,'url(#d)',2,t=13),'left:0;bottom:0'),L,D,n=f'2/{N}')
page('m3','<div class=b style="top:180px"><h2 style="margin-bottom:46px">Staklo: dvoslojno ili troslojno</h2>'+rows([('ClimaGuard','Dvoslojno i troslojno'),('Niskoemisiono','Dvoslojno i troslojno')])+'</div>'+svg(1080,500,glass(200,2)+glass(620,3)+f'<g fill="#fff" font-family="P" font-size="36" font-weight="500" text-anchor="middle"><text x="261" y="425">dva stakla</text><text x="727" y="425">tri stakla</text></g>','left:0;bottom:30px'),D,'#fff',n=f'3/{N}')
handle='<g transform="translate(540,60)"><rect x="-50" y="0" width="100" height="250" rx="50" fill="#1F2529"/><circle cx="0" cy="75" r="34" fill="#59636A"/><rect x="-22" y="60" width="330" height="46" rx="23" fill="#383E42"/></g>'
page('m4','<div class=b style="top:180px"><h2 style="margin-bottom:56px">Okov drži ceo prozor</h2>'+chips('Ugrađujemo',['Siegenia Titan','Vorne','Stublina'],False)+'<p>Okov su ručka, šarke i mehanizam. Prozor zbog njih lako ide i čvrsto zatvara.</p></div>'+svg(1080,400,handle,'left:0;bottom:20px'),Y,D,n=f'4/{N}')
page('m5','<div class=b style="top:180px"><h2 style="margin-bottom:30px">Roletne za svaki prozor</h2>'+rows([('PVC i ALU kutije sa izolacijom','ALU duple vodilice, ALU zastor punjen poliuretanom'),('Spoljne ALU roletne, Rondo kutija','Zaobljena kutija, ALU duple vodilice, ALU zastor punjen poliuretanom'),('Pogon po izboru','Gurtna, prekidač ili daljinski')])+'</div>'+svg(1080,410,shutter(90,30,410,600,.3)+shutter(580,30,410,600,.3,True),'left:0;bottom:0'),D,'#fff',n=f'5/{N}')
cta('m6','Traži ponudu.','Pošalji mere otvora ili projekat. Ponuda je besplatna.',f'6/{N}')
ims=[Image.open(f'pp/out/m{i}.jpg').resize((540,675)) for i in range(1,7)]
s=Image.new('RGB',(1620,1350))
for i,m in enumerate(ims): s.paste(m,(i%3*540,i//3*675))
s.save('pp/sheet.png')
