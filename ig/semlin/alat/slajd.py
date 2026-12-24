# Renders Instagram slides/stories. spec = list of dicts, see objave.py for examples.
import base64,cv2,os,subprocess,sys
from studio import scene
H0=os.path.dirname(os.path.abspath(__file__))
def b(p):return base64.b64encode(open(os.path.join(H0,p),'rb').read()).decode()
CSS='''*{box-sizing:border-box;margin:0}body{width:%dpx;height:%dpx;overflow:hidden;background:#0e0f10 url(data:image/jpeg;base64,%s) center/cover;color:#fff;font:500 38px/1.35 Inter;position:relative}
h1{font:400 104px/1 "Archivo Black";letter-spacing:-2px;text-wrap:balance}h1.m{font-size:84px}h1.x{font-size:168px;letter-spacing:-6px}
.t{position:absolute;left:64px;right:64px;top:%dpx}.t p{margin-top:22px;font-size:40px;color:#e6ebe8;text-wrap:balance}
.logo{height:86px;display:block;margin-bottom:30px}.f{position:absolute;left:64px;right:64px;bottom:%dpx;display:flex;justify-content:space-between;align-items:center;gap:24px}
.k{background:#0a7a37;color:#fff;font:400 40px/1 "Archivo Black";padding:26px 34px;border-radius:14px;white-space:nowrap}.s{font-size:34px;font-weight:600;line-height:1.3}.r{text-align:right}
.rows{position:absolute;left:64px;right:64px;top:%dpx}.rows div{display:flex;justify-content:space-between;align-items:baseline;gap:30px;padding:30px 0;border-bottom:2px solid #ffffff2b;font-size:40px;color:#c9d2cd}.rows b{color:#fff;font:400 46px/1.15 "Archivo Black";text-align:right}
.st{position:absolute;left:64px;right:64px;top:%dpx;display:grid;gap:44px}.st div{display:grid;grid-template-columns:104px 1fr;gap:32px;align-items:center;font-size:44px;line-height:1.25;font-weight:600}.st i{width:104px;height:104px;border-radius:50%%;background:#0a7a37;font:400 52px/104px "Archivo Black";text-align:center}
.n{position:absolute;right:64px;top:64px;width:150px;height:150px;border-radius:50%%;background:#fff;color:#0a7a37;font:400 92px/150px "Archivo Black";text-align:center}'''
def make(out,body,car=None,story=False,**k):
    W,H=1080,1920 if story else 1350
    if car: im=scene(car,W,H,**({'base':1330 if story else 1075}|k))
    else:
        import numpy as np;Y,X=np.mgrid[0:H,0:W].astype(np.float32);g=np.exp(-(((X-540)/800)**2+((Y-H*.42)/(H*.5))**2))[...,None];im=(g*np.array([44,48,40])+np.array([14,16,13])).astype(np.uint8)
    cv2.imwrite('/tmp/bg.jpg',im,[1,95])
    css=CSS%(W,H,base64.b64encode(open('/tmp/bg.jpg','rb').read()).decode(),260 if story else 64,330 if story else 60,560 if story else 390,560 if story else 400)
    open('/tmp/s.html','w').write(f'<meta charset=utf-8><style>{css}</style>'+body.replace('LOGO',f'<img class=logo src="data:image/png;base64,{b("logo_belo.png")}">'))
    subprocess.run(['google-chrome','--headless','--no-sandbox','--disable-gpu','--hide-scrollbars',f'--window-size={W},{H}','--screenshot=/tmp/s.png','/tmp/s.html'],check=True,capture_output=True)
    os.makedirs(os.path.dirname(out),exist_ok=True);cv2.imwrite(out,cv2.imread('/tmp/s.png')[:H,:W],[1,93])
TEL='<div class="k">064 999 7771</div>'
def foot(r='Viber i WhatsApp<br>Zemun, Ugrinovačka 80'):return f'<div class=f>{TEL}<div class="s r">{r}</div></div>'
SWIPE='<div class=f><div class=s>Semlin Rent a Car</div><div class="s r">Prevuci →</div></div>'
