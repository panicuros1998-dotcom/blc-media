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
G='#A9C6D3'
def panes(x,y,h,n,w=30,gap=62,sp=42,inv=False):
    s=''
    for i in range(n): s+=f'<rect x="{x+i*(w+gap)}" y="{y}" width="{w}" height="{h}" fill="{G}" stroke="#fff" stroke-width="3"/>'
    for i in range(n-1): s+=f'<rect x="{x+w+i*(w+gap)}" y="{y+h-sp}" width="{gap}" height="{sp}" fill="{M}"/><rect x="{x+w+i*(w+gap)}" y="{y}" width="{gap}" height="{sp}" fill="{M}"/>'
    return s
T=lambda x,y,t,s=36,f='#fff',w=500,a='start': f'<text x="{x}" y="{y}" fill="{f}" font-family="P" font-size="{s}" font-weight="{w}" text-anchor="{a}">{t}</text>'
def room(y,n,th,label,val):
    s=f'<rect x="72" y="{y}" width="936" height="290" fill="#30383D"/><rect x="72" y="{y}" width="380" height="290" fill="{Y}" opacity=".28"/>'
    s+=panes(420,y,290,n,18,34,24)
    x2=800 if n==2 else 700
    s+=f'<path d="M110 {y+145-th/2}H{x2-th}V{y+145-th}L{x2} {y+145}L{x2-th} {y+145+th}V{y+145+th/2}H110Z" fill="{Y}"/>'
    return s+T(100,y+48,'Soba',32)+T(980,y+48,'Napolju',32,a='end')+T(100,y+262,label,38,w=700)+T(980,y+262,val,60,w=700,a='end')
hook=lambda y:panes(190,y,470,2,34,120,54)+panes(560,y,470-0,3,34,100,54)+T(284,y+545,'dva',52,w=700,a='middle')+T(711,y+545,'tri',52,w=700,a='middle')
page('u1','<div class=b style="top:165px"><h1 style="font-size:140px">Dva ili tri stakla?</h1><p style="margin-top:26px">Troslojno je toplije. Ali nije uvek bolji izbor.</p></div>'+svg(1080,640,hook(20),'left:0;bottom:40px'),D,'#fff',n=f'1/{N}')
page('u2','<div class=b style="top:180px"><h2>Tri stakla čuvaju više toplote</h2><p style="margin-top:30px">Što manji broj, to manje toplote izlazi.</p></div>'+svg(1080,760,room(20,2,90,'Dvoslojno','oko 1,2')+room(335,3,52,'Troslojno','0,5–0,8')+T(72,680,'U vrednost stakla, W/m²K. Okvirno, prema Designing Buildings.',28,'#C3CCD0',400),'left:0;bottom:0'),D,'#fff',n=f'2/{N}')
def scale(x,n,kg): 
    w=n*30+(n-1)*44
    return panes(x-w/2,20,300,n,30,44,34)+f'<rect x="{x-190}" y="320" width="380" height="26" fill="{D}"/><rect x="{x-175}" y="346" width="350" height="130" fill="{D}"/>'+T(x,433,kg,58,Y,700,'middle')
page('u3','<div class=b style="top:180px"><h2>Tri stakla su i teža</h2><p style="margin-top:30px">Zato troslojno traži jak okov. Kod nas su to Siegenia Titan, Vorne i Stublina.</p></div>'+svg(1080,640,scale(300,2,'20 kg/m²')+scale(780,3,'30 kg/m²')+T(300,530,'dva stakla',38,D,a='middle')+T(780,530,'tri stakla',38,D,a='middle')+T(72,600,'Računato za stakla od 4 mm.',28,D,400),'left:0;bottom:0'),L,D,n=f'3/{N}')
LOW=f'<rect x="0" y="20" width="430" height="420" fill="#fff" opacity=".35"/>'+panes(430,20,420,2,40,200,50)+f'<rect x="472" y="70" width="14" height="370" fill="{D}"/>'+f'<path d="M110 190H330Q400 190 400 245T330 300H180V270L110 316L180 362V332H330Q432 332 432 245T330 158H110Z" fill="{D}"/>'+T(40,75,'Soba',34,D)+T(1040,75,'Napolju',34,D,a='end')+f'<path d="M490 250H760" stroke="{D}" stroke-width="4"/>'+T(775,240,'premaz vraća',36,D,700)+T(775,284,'toplotu u sobu',36,D,700)
page('u4','<div class=b style="top:180px"><h2>Bitan je sloj koji ne vidiš</h2><p style="margin:30px 0 44px">Niskoemisioni premaz može da smanji gubitak energije za 30–50%.</p>'+chips('Stakla koja radimo',['ClimaGuard','Niskoemisiono'],False)+'<p style="margin-top:-20px">Oba kao dvoslojno i troslojno.</p></div>'+svg(1080,440,LOW,'left:0;bottom:0'),Y,D,n=f'4/{N}')
page('u5','<div class=b style="top:180px"><h2 style="margin-bottom:46px">Kada koje?</h2>'+rows([('Troslojno','Severna strana, hladniji krajevi, sobe koje greješ po ceo dan'),('Dvoslojno niskoemisiono','Sunčana južna strana, jer propušta više zimskog sunca'),('Mešano','Na istoj kući može i jedno i drugo')])+'</div>'+svg(1080,400,win(72,30,450,560,'#fff','url(#d)',2,t=26)+win(558,30,450,560,A,'url(#d)',2,t=13),'left:0;bottom:0'),'#C9D3D7',D,n=f'5/{N}')
cta('u6','Ne znaš koje ti treba?','Pošalji mere i na koju stranu gledaju prozori. Ponuda je besplatna.',f'6/{N}')
page('s','<div class=b style="top:330px"><h1 style="font-size:150px">Dva ili tri stakla?</h1><p style="margin-top:36px;font-size:48px">Kada se koje isplati, pogledaj u novoj objavi na profilu.</p></div>'+svg(1080,640,hook(20),'left:0;bottom:330px'),D,'#fff',1920)
ims=[Image.open(f'pp/out/u{i}.jpg').resize((648,810)) for i in range(1,7)]
s=Image.new('RGB',(1944,1620))
for i,m in enumerate(ims): s.paste(m,(i%3*648,i//3*810))
s.save('pp/sheet.png')
