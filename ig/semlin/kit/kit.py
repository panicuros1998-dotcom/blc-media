"""Semlin Instagram kit: crno + plavi sjaj. Slike vozila su u auta/<kljuc>.jpg (1254x1254)."""
import base64,subprocess,cv2,numpy as np,os
D=os.path.dirname(os.path.abspath(__file__))
IME={'caddy':'VW Caddy','bmw5-e60':'BMW serije 5','passat-b6':'VW Passat karavan','p107':'Peugeot 107','urban':'Toyota Urban Cruiser','astra':'Opel Astra','bmw3':'BMW serije 3','passat-lim':'VW Passat','p208':'Peugeot 208','superb':'Škoda Superb','passat-b7':'VW Passat karavan','golf-plus':'VW Golf Plus','golf6':'VW Golf 6','meriva':'Opel Meriva','splash':'Suzuki Splash','x3':'BMW X3','lodgy':'Dacia Lodgy','ibiza-st':'Seat Ibiza karavan','a6':'Audi A6','mondeo':'Ford Mondeo karavan','bmw1':'BMW serije 1','fabia':'Škoda Fabia','fiesta':'Ford Fiesta','p508':'Peugeot 508 RXH','f500l':'Fiat 500L','megane':'Renault Megane karavan','caddy-teretni':'VW Caddy teretni','clio':'Renault Clio','cmax':'Ford C-Max','modus':'Renault Modus','mg3':'MG 3','focus':'Ford Focus karavan','ibiza':'Seat Ibiza','bmw4':'BMW serije 4','p206cc':'Peugeot 206 CC','sandero':'Dacia Sandero','rapid':'Škoda Rapid','corsa':'Opel Corsa','golf-kar':'VW Golf karavan','bmw5-g30':'BMW serije 5','insignia':'Opel Insignia karavan','doblo':'Fiat Doblo teretni','e-kupe':'Mercedes E kupe','tipo':'Fiat Tipo','bmw5-f10':'BMW serije 5'}
def b(p):return base64.b64encode(open(p,'rb').read()).decode()
def uri(im,q=94):return 'data:image/jpeg;base64,'+base64.b64encode(cv2.imencode('.jpg',im,[1,q])[1].tobytes()).decode()
LOGO=f'<img class=logo src="data:image/png;base64,{b(D+"/logo_belo.png")}">'
CSS='''*{box-sizing:border-box;margin:0}body{width:1080px;height:HHpx;overflow:hidden;background:#000 url(BG);color:#fff;font:500 40px/1.35 Inter;position:relative}
.t{position:absolute;left:64px;right:64px;top:TTpx}.logo{height:78px;display:block;margin-bottom:26px}h1{font:400 118px/.98 "Archivo Black";letter-spacing:-4px}h1.m{font-size:92px;letter-spacing:-3px}h1.s{font-size:76px;letter-spacing:-2px}.t p{margin-top:18px;color:#dbe4fa;font-size:42px}
.f{position:absolute;left:64px;right:64px;bottom:BBpx;display:flex;justify-content:space-between;align-items:center;font-size:36px;font-weight:600}.k{background:#0a3cff;font:400 46px/1 "Archivo Black";padding:28px 36px;border-radius:14px;white-space:nowrap}.r{text-align:right;font-size:34px;line-height:1.3}
.go{width:92px;height:92px;border-radius:50%;background:#0a3cff;display:grid;place-items:center}
.g{position:absolute;left:48px;right:48px;top:250px;display:grid;grid-template-columns:1fr 1fr;gap:16px 20px}.g div{text-align:center;font-weight:700;font-size:34px;line-height:1.2}.g img{width:100%;height:252px;object-fit:cover;object-position:50% 56%;display:block;border-radius:14px;margin-bottom:10px}
.rows{position:absolute;left:64px;right:64px;top:390px}.rows div{display:flex;justify-content:space-between;align-items:baseline;gap:30px;padding:29px 0;border-bottom:2px solid #ffffff30;color:#c3cde6}.rows b{color:#fff;font:400 46px/1.15 "Archivo Black";text-align:right}
.st{position:absolute;left:64px;right:64px;top:400px;display:grid;gap:46px}.st div{display:grid;grid-template-columns:108px 1fr;gap:32px;align-items:center;font-size:46px;line-height:1.25;font-weight:600}.st i{width:108px;height:108px;border-radius:50%;background:#0a3cff;font:400 54px/108px "Archivo Black";text-align:center}
.n{position:absolute;right:64px;top:60px;width:136px;height:136px;border-radius:50%;background:#0a3cff;font:400 82px/136px "Archivo Black";text-align:center}
.note{position:absolute;left:64px;right:64px;font-size:27px;color:#aab4cc;font-weight:500}'''
ARR='<div class=go><svg width=44 height=36 viewBox="0 0 44 36" fill=none stroke=#fff stroke-width=6><path d="M0 18h40M25 3l15 15-15 15"/></svg></div>'
PHONE='<div class=f><div class=k>064 999 7771</div><div class=r>Viber i WhatsApp<br>Zemun, Ugrinovačka 80</div></div>'
def SWIPE(t='Prevuci'):return f'<div class=f><span>{t}</span>{ARR}</div>'
def bg(car,H,top,z=1.0,cx=.5,dim=1.0):
    o=np.zeros((H,1080,3),np.float32)
    if car:
        im=cv2.imread(f'{D}/auta/{car}.jpg');n=int(1080*z);im=cv2.resize(im,(n,n),interpolation=cv2.INTER_AREA if n<1254 else cv2.INTER_CUBIC).astype(np.float32)
        y=np.arange(n,dtype=np.float32)[:,None,None];im*=np.clip(y/150,0,1)*np.clip((n-y)/(210),0,1)
        x=int((n-1080)*cx);im=im[:,x:x+1080];a=max(0,-top);h=min(n-a,H-max(0,top));o[max(0,top):max(0,top)+h]=im[a:a+h]
    else:
        Y,X=np.mgrid[0:H,0:1080].astype(np.float32);o+=(np.exp(-(((X-540)/760)**2+((Y+60)/520)**2))[...,None]*np.array([190,38,4]))
        o+=np.random.default_rng(1).normal(0,1.5,(H,1080,1))
    return np.clip(o*dim,0,255).astype(np.uint8)
def render(out,body,car=None,story=False,top=None,**k):
    H=1920 if story else 1350;top=(500 if story else 235) if top is None else top
    css=CSS.replace('HH',str(H)).replace('TT','250' if story else '58').replace('BB','340' if story else '54').replace('BG',uri(bg(car,H,top,**k)))
    open('/tmp/k.html','w').write(f'<meta charset=utf-8><style>{css}</style>{body}')
    subprocess.run(['google-chrome','--headless','--no-sandbox','--disable-gpu','--hide-scrollbars',f'--window-size=1080,{H}','--screenshot=/tmp/k.png','/tmp/k.html'],check=True,capture_output=True)
    os.makedirs(os.path.dirname(out),exist_ok=True);cv2.imwrite(out,cv2.imread('/tmp/k.png')[:H,:1080],[1,94])
def grid(out,title,cars,foot='Prevuci'):
    """6 vozila u kategoriji"""
    c=''.join(f'<div><img src="{uri(cv2.resize(cv2.imread(f"{D}/auta/{x}.jpg"),(720,720),interpolation=cv2.INTER_AREA))}">{IME[x]}</div>' for x in cars)
    render(out,f'<div class=t><h1 class=m>{title}</h1></div><div class=g>{c}</div>'+SWIPE(foot))
