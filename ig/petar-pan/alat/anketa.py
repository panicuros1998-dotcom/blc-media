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
S=1920
FR='#59636A'
def door():
    b=f'<rect x="125" y="10" width="170" height="262" fill="{FR}"/><rect x="137" y="22" width="146" height="250" fill="#6C777E" stroke="#0003" stroke-width="2"/>'
    b+='<rect x="157" y="44" width="42" height="200" fill="url(#y)"/><path d="M157 200L199 120V160L157 240Z" fill="#fff" opacity=".2"/>'
    b+=f'<rect x="252" y="110" width="9" height="82" rx="4" fill="#E9EDEE"/><rect x="105" y="272" width="210" height="8" fill="{M}"/>'
    return b
def rol():
    b=win(80,40,260,232,'#fff','url(#d)',2,t=17)+f'<rect x="70" y="8" width="280" height="38" rx="4" fill="{FR}"/>'
    for i in range(7): b+=f'<rect x="84" y="{46+i*16}" width="252" height="14" fill="#AEB8BC"/><rect x="84" y="{58+i*16}" width="252" height="2" fill="#0003"/>'
    return b+f'<rect x="80" y="158" width="260" height="8" fill="{FR}"/>'
def card(x,y,l,t,art,bg):
    return f'<div style="position:absolute;left:{x}px;top:{y}px;width:456px;height:404px;background:{bg};color:{D};border-radius:20px;overflow:hidden">'+svg(420,280,art,'left:18px;top:26px')+f'<div style="position:absolute;left:24px;bottom:20px;display:flex;align-items:center;gap:18px;font-size:36px;font-weight:700;letter-spacing:-.5px"><span style="width:62px;height:62px;border-radius:50%;background:{D};color:#fff;display:flex;align-items:center;justify-content:center;font-size:36px">{l}</span>{t}</div></div>'
def grid(y):
    return (card(72,y,'A','PVC prozori',win(70,8,280,264,'#fff','url(#d)',2,t=18),'#C9D3D7')
     +card(552,y,'B','ALU stolarija',win(20,30,380,230,A,'url(#d)',3,t=10,handle=False),'#C9D3D7')
     +card(72,y+424,'C','Ulazna vrata',door(),'#C9D3D7')
     +card(552,y+424,'D','Roletne',rol(),'#C9D3D7'))
def st(name,sub,foot):
    page(name,f'<div class=b style="top:312px"><h1 style="font-size:138px">Šta ti treba?</h1><p style="margin-top:14px;font-size:46px">{sub}</p></div>'+grid(632)+foot,D,'#fff',S)
st('anketa','Izaberi, a mi pravimo ponudu.<br>Ponuda je besplatna.',f'<div class=b style="top:1508px;background:{Y};color:{D};border-radius:20px;padding:20px 30px;text-align:center;font-weight:700;font-size:46px;letter-spacing:-1px">Odgovori na story: A, B, C ili D</div>')
_c=card
def card(x,y,l,t,art,bg): return _c(x,y,'✓',t,art,bg)
st('anketa_link','Popuni kratak upitnik za ponudu.<br>Traje manje od minuta.','')
