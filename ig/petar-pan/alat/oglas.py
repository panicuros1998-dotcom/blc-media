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

G='<defs><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1F2529"/><stop offset="1" stop-color="#4A565D"/></linearGradient><linearGradient id="sh" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".22"/></linearGradient><linearGradient id="fd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1F2529"/><stop offset="1" stop-color="#1F2529" stop-opacity="0"/></linearGradient></defs>'
def zgrada(H,done,x=150,w=780,fl=5,cols=4,fh=150,crane=True):
    """zgrada u izgradnji (done=False) ili zavrsena sa stolarijom (done=True)"""
    random.seed(7);top=H-fl*fh-60;b=G
    if crane:
        b+=f'<g stroke="#F6B733" stroke-width="7" fill="none"><path d="M1000 {H}V{top-150}M1024 {H}V{top-150}"/><path d="M500 {top-110}H1080M500 {top-134}H1080M1012 {top-190}L560 {top-134}M1012 {top-190}L1080 {top-150}"/></g><g stroke="#F6B733" stroke-width="3">'
        b+=''.join(f'<path d="M1000 {yy}L1024 {yy+30}"/>' for yy in range(top-150,H,30))+''.join(f'<path d="M{xx} {top-110}L{xx+20} {top-134}"/>' for xx in range(500,1080,20))
        b+=f'<path d="M620 {top-110}V{top-52}" stroke="#E9EDEE"/></g><rect x="585" y="{top-52}" width="70" height="20" fill="#8C979C"/>'
    wall='#D9DEE0' if done else '#8F989C'; slab='#B5BDC1' if done else '#70797E'
    b+=f'<rect x="{x}" y="{top}" width="{w}" height="{H-top}" fill="{wall}"/>'
    if done: b+=f'<rect x="{x-14}" y="{top-22}" width="{w+28}" height="24" fill="{A}"/>'
    else:
        for i in range(9): b+=f'<path d="M{x+30+i*(w-60)/8} {top}v-34" stroke="#6B4A3A" stroke-width="5"/>'
    cw=w/cols
    for r in range(fl):
        y=top+r*fh
        b+=f'<rect x="{x-6}" y="{y+fh-14}" width="{w+12}" height="14" fill="{slab}"/>'
        for c in range(cols):
            wx=x+c*cw+26;ww=cw-52;wy=y+22;wh=fh-56
            if done: b+=win(wx,wy,ww,wh,A,'url(#y)' if random.random()<.62 else 'url(#n)',2,t=9,handle=False)+f'<rect x="{wx-6}" y="{wy+wh}" width="{ww+12}" height="7" fill="#fff"/>'
            else: b+=f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" fill="#23292D"/><path d="M{wx} {wy}h{ww}l-16 14h{-(ww-32)}z" fill="#14181A"/><path d="M{wx} {wy}v{wh}l16-10v{-(wh-24)}z" fill="#3A4247"/>'
    if not done:
        b+='<g stroke="#C9B48A" stroke-width="6" fill="none">'+''.join(f'<path d="M{sx} {top-20}V{H}"/>' for sx in (x-50,x-6))+''.join(f'<path d="M{x-60} {top+r*fh+60}H{x+4}"/><path stroke-width="3" d="M{x-50} {top+r*fh+60}L{x-6} {top+(r+1)*fh+60}"/>' for r in range(fl))+'</g>'
    b+=f'<rect x="{x}" y="{top}" width="{w}" height="{H-top}" fill="url(#sh)"/><rect x="0" y="{H-60}" width="1080" height="60" fill="#14181A"/>'
    return svg(1080,H,b,'left:0;bottom:0;overflow:visible')
rows=lambda x:''.join(f'<div class=r>{a}<small>{b}</small></div>' for a,b in x)
y=lambda t:f'<span style="color:{Y}">{t}</span>'
bar=lambda t:f'<div class=t style="font-size:46px;padding:16px 30px">{t}</div>'
page('o1',f'<div class=b style="top:160px"><h1 style="font-size:112px">Stolarija kasni.<br>{y("Zgrada stoji.")}</h1><p style="margin-top:24px">PVC i ALU stolarija za zgrade,<br>sa rokom upisanim u ugovor.</p></div>'+zgrada(740,False,fl=4,fh=140),D,'#fff')
page('o2',f'<div class=b style="top:160px"><h1 style="font-size:92px">Jedna firma za kompletnu stolariju</h1><div style="margin-top:44px">'+rows([('Proizvodimo','PVC i ALU stolarija iz sopstvene proizvodnje'),('Ugrađujemo','Naša ugradnja na vašem objektu'),('Kompletiramo','Roletne i komarnici uz prozore'),('Stojimo iza toga','Garancija i ugovoren rok')])+f'</div></div>'+svg(1080,240,win(72,20,936,560,A,'url(#d)',4,t=18,handle=False),'left:0;bottom:0'),L,D)
page('o3',f'<div class=b style="top:160px"><h1 style="font-size:100px">Zgrade na kojima smo radili</h1><div style="margin-top:44px">'+rows([('Pančevo','Dve stambene zgrade'),('Zlatibor','Više zgrada'),('Beograd','Kompleks Voždov kvart')])+'</div></div>'+facade(260,1,2),D,'#fff')
page('o4',f'<div class=b style="top:160px"><h1 style="font-size:100px">Pošaljite projekat, tražite ponudu</h1><p style="margin:34px 0 40px">Stolarija za stambene i poslovne objekte.</p><div class=t>064 999 7771</div></div>'+zgrada(640,True,fl=3,crane=False),D,'#fff')
