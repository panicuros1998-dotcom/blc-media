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
T=lambda x,y,t,s=36,f='#fff',w=500,a='start': f'<text x="{x}" y="{y}" fill="{f}" font-family="P" font-size="{s}" font-weight="{w}" text-anchor="{a}">{t}</text>'
def box(x,y,w,h,c,t=16):
    return f'<rect x="{x+t/2}" y="{y+t/2}" width="{w-t}" height="{h-t}" fill="none" stroke="{c}" stroke-width="{t}"/>'
def prof(x,y,k,brk,ci,co,bridge):
    """presek ALU rama: spoljni i unutrasnji deo, izmedju most (ALU) ili termoprekid; staklo gore"""
    s=f'<g transform="translate({x},{y}) scale({k})">'
    for gx in (112,206): s+=f'<rect x="{gx}" y="0" width="22" height="190" fill="{G}" stroke="#fff" stroke-width="3"/>'
    s+=f'<rect x="134" y="150" width="72" height="34" fill="{M}"/>'
    s+=box(0,190,130,230,ci)+box(210,190,130,230,co)
    s+=f'<rect x="0" y="120" width="60" height="86" fill="{ci}"/><rect x="60" y="120" width="36" height="16" fill="{ci}"/><rect x="280" y="120" width="60" height="86" fill="{co}"/><rect x="244" y="120" width="36" height="16" fill="{co}"/>'
    s+=f'<rect x="16" y="300" width="98" height="12" fill="{ci}"/><rect x="226" y="300" width="98" height="12" fill="{co}"/>'
    s+=''.join(f'<rect x="{126 if brk else 130}" y="{yy}" width="{88 if brk else 80}" height="26" fill="{bridge}"/>' for yy in (220,364))
    return s+'</g>'
AL='#C3CCD0'
def arrow(x1,x2,y,t,c=Y): return f'<path d="M{x1} {y-t/2}H{x2-t}V{y-t}L{x2} {y}L{x2-t} {y+t}V{y+t/2}H{x1}Z" fill="{c}"/>'
def duo(y,k=1.12): return prof(100,y,k,False,G,G,G)+prof(600,y,k,True,AL,AL,Y)+T(100+170*k,y+425*k+58,'bez prekida',42,w=700,a='middle')+T(600+170*k,y+425*k+58,'sa termoprekidom',42,w=700,a='middle')
page('u1','<div class=b style="top:165px"><h1 style="font-size:122px">Zašto je ALU ram nekad leden?</h1><p style="margin-top:26px">Fali mu deo koji se spolja ne vidi.</p></div>'+svg(1080,620,duo(20),'left:0;bottom:40px'),D,'#fff',n=f'1/{N}')
bars=f'<rect x="72" y="60" width="936" height="110" fill="{D}"/>'+T(100,130,'Aluminijum',46,'#fff',700)+f'<rect x="72" y="250" width="6" height="110" fill="{D}"/>'+T(104,320,'PVC',46,D,700)+T(72,430,'Toplotna provodljivost: aluminijum 160, PVC 0,17 W/(m·K).',28,D)+T(72,472,'Izvor: Lawrence Berkeley National Laboratory, 2010.',28,D)
page('u2','<div class=b style="top:180px"><h2>Aluminijum provodi toplotu više od</h2><h1 style="font-size:190px;letter-spacing:-8px;margin-top:6px">900 puta</h1><h2 style="margin-top:34px">bolje nego PVC</h2><p style="margin-top:30px">Kad je ram iz jednog dela, od sobe do ulice, toplota lako izlazi kroz njega.</p></div>'+svg(1080,520,bars,'left:0;bottom:0'),Y,D,n=f'2/{N}')
big=f'<rect x="0" y="0" width="392" height="790" fill="{Y}" opacity=".2"/>'+prof(268,20,1.6,True,AL,AL,Y)+T(72,70,'Soba',36)+T(1008,70,'Napolju',36,a='end')+T(72,520,'ALU deo',36,w=700)+T(1008,520,'ALU deo',36,w=700,a='end')+f'<path d="M540 636V712" stroke="{Y}" stroke-width="5"/>'+T(540,756,'termoprekid',46,Y,700,'middle')
page('u3','<div class=b style="top:180px"><h2>Termoprekid deli ram na dva dela</h2><p style="margin-top:28px">Između njih je traka od plastike koja slabo provodi toplotu.</p></div>'+svg(1080,790,big,'left:0;bottom:0'),D,'#fff',n=f'3/{N}')
def room(y,brk,x2,th,label):
    s=f'<rect x="72" y="{y}" width="936" height="330" fill="#30383D"/><rect x="72" y="{y}" width="400" height="330" fill="{Y}" opacity=".28"/>'
    s+=prof(425,y+22,.68,brk,AL if brk else G,AL if brk else G,Y if brk else G)
    s+=arrow(110,x2,y+232,th,'#F07F3C')
    return s+T(100,y+50,'Soba',32)+T(980,y+50,'Napolju',32,a='end')+T(980,y+102,label,32,w=700,a='end')
page('u4','<div class=b style="top:180px"><h2>Isti prozor, drugačiji ram</h2><p style="margin-top:28px">Sa prekidom manje toplote izlazi zimi. Ram je topliji, pa se ređe rosi.</p></div>'+svg(1080,740,room(10,False,900,56,'Bez prekida')+room(360,True,860,16,'Sa termoprekidom'),'left:0;bottom:0'),A,'#fff',n=f'4/{N}')
page('u5','<div class=b style="top:180px"><h2 style="margin-bottom:40px">Šta da tražiš u ponudi</h2>'+rows([('Za grejan prostor','Da jasno piše: profil sa termoprekidom'),('Za poređenje','Uw celog prozora, ne samo stakla'),('Za magacin ili garažu bez grejanja','Može i profil bez prekida')])+'<div style="height:34px"></div>'+chips('ALU profili koje radimo',['Alumil','Elvial','Aluminco'],False)+'</div>'+svg(1080,270,win(72,30,936,560,A,'url(#d)',3,t=16,handle=False),'left:0;bottom:0'),L,D,n=f'5/{N}')
cta('u6','Treba ti ALU stolarija?','Pošalji mere otvora ili projekat. Ponuda je besplatna.',f'6/{N}')
page('s','<div class=b style="top:330px"><h1 style="font-size:122px">Zašto je ALU ram nekad leden?</h1><p style="margin-top:36px;font-size:48px">Odgovor je u novoj objavi na profilu.</p></div>'+svg(1080,640,duo(20),'left:0;bottom:330px'),D,'#fff',1920)
ims=[Image.open(f'pp/out/u{i}.jpg').resize((648,810)) for i in range(1,7)]
s=Image.new('RGB',(1944,1620))
for i,m in enumerate(ims): s.paste(m,(i%3*648,i//3*810))
s.save('pp/sheet.png')
