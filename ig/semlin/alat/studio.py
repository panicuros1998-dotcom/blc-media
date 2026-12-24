# Car photo -> clean studio scene. usage: from studio import scene
import cv2,numpy as np,os
from cut import cut,P,Q
from PIL import Image,ImageDraw,ImageFont
F='/usr/share/fonts/truetype/google-fonts/ofl/archivoblack/ArchivoBlack-Regular.ttf'
SAT={'x3':1.05,'meriva':.95,'p508':1.0}      # coloured cars keep colour, neutral ones lose colour casts and ad reflections
# dull, dusty-looking hoods: darken to a clean gloss (raw-photo coordinates)
HOOD={'a6':[(85,570),(230,482),(335,457),(590,475),(440,565),(240,603),(110,595)],'bmw5':[(80,715),(300,642),(540,660),(420,720),(200,785),(150,775)]}
def plate(im,q):
    p=Image.new('RGB',(520,120),(246,247,247));d=ImageDraw.Draw(p)
    d.rounded_rectangle((3,3,516,116),14,outline=(20,24,22),width=6)
    d.text((260,59),'SEMLIN',font=ImageFont.truetype(F,78),fill=(8,104,44),anchor='mm')
    p=cv2.cvtColor(np.array(p),cv2.COLOR_RGB2BGR);c=np.float32(q);m=c.mean(0);c=m+(c-m)*np.float32([1.05,1.16])
    M=cv2.getPerspectiveTransform(np.float32([(0,0),(520,0),(520,120),(0,120)]),c);h,w=im.shape[:2]
    p=cv2.GaussianBlur(p,(0,0),1.6);w1=cv2.warpPerspective(p,M,(w,h),flags=cv2.INTER_AREA);a=cv2.warpPerspective(np.full((120,520),255,np.uint8),M,(w,h),flags=cv2.INTER_AREA)[...,None]/255.
    return (im*(1-a)+w1*.93*a).astype(np.uint8)
def car(n):
    c=f'cache_{n}.png'
    if os.path.exists(c): return cv2.imread(c,-1)
    im,a=cut(n);im=plate(im,Q[n])
    hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV).astype(np.float32);H,S=hsv[...,0],hsv[...,1]
    if n in SAT: hsv[...,1]=S*SAT[n]
    else:
        X=np.arange(im.shape[1])[None]/im.shape[1];red=((H<9)|(H>171))&(S>120)&(X>.86)
        hsv[...,1]=np.where(red,S,S*.16)
        q=np.zeros(H.shape,np.uint8);cv2.fillPoly(q,[np.int32(Q[n])],255);hsv[...,1]=np.where(q>0,S,hsv[...,1])
    im=cv2.cvtColor(np.clip(hsv,0,255).astype(np.uint8),cv2.COLOR_HSV2BGR)
    L=cv2.cvtColor(im,cv2.COLOR_BGR2LAB);L[...,0]=cv2.addWeighted(L[...,0],.6,cv2.createCLAHE(1.6,(6,6)).apply(L[...,0]),.4,0);im=cv2.cvtColor(L,cv2.COLOR_LAB2BGR)
    if n in HOOD:
        q=np.zeros(im.shape[:2],np.uint8);cv2.fillPoly(q,[np.int32(HOOD[n])],255);q=cv2.GaussianBlur(q,(0,0),9)[...,None]/255.
        im=(im*(1-q)+255*(im/255.)**1.75*q).astype(np.uint8)
    # smooth away speckle/dust while keeping edges
    im=cv2.bilateralFilter(im,7,22,5)
    a=cv2.erode(a,np.ones((3,3),np.uint8));a=cv2.GaussianBlur(a,(0,0),1.1)
    r=np.dstack([im,a]);ys,xs=np.where(a>20);r=r[ys.min():ys.max()+1,xs.min():xs.max()+1];cv2.imwrite(c,r);return r
def scene(n,W=1080,H=1350,cw=980,base=1010,cx=540,tint=(150,146,140),ring=.86):
    """cw car width, base y of the front tyre contact"""
    c=car(n);s=cw/c.shape[1];c=cv2.resize(c,(cw,int(c.shape[0]*s)),interpolation=cv2.INTER_CUBIC if s>1 else cv2.INTER_AREA)
    if s>1: b=cv2.GaussianBlur(c[...,:3],(0,0),1.4);c[...,:3]=cv2.addWeighted(c[...,:3],1.45,b,-.45,0)
    ch=c.shape[0];x0=int(cx-cw/2);y0=base-ch
    Y,X=np.mgrid[0:H,0:W].astype(np.float32);hor=base-ch*.36
    t=np.array(tint,np.float32)
    wall=np.exp(-(((X-cx)/(W*.56))**2+((Y-(hor-ch*.42))/(ch*.95))**2))[...,None]*t*.70+np.array([17,15,14])
    wall*= (1+.055*np.sign(np.sin(X/ W*np.pi*18))*np.clip(np.abs(np.sin(X/W*np.pi*18))*3,0,1))[...,None]
    fl=np.exp(-(((X-cx)/(W*.62))**2+((Y-base+30)/(ch*.62))**2))[...,None]*t*.62+np.array([14,13,12])
    k=1/(1+np.exp(np.clip(-(Y-hor)/7,-60,60)))[...,None];o=wall*(1-k)+fl*k
    # ring light
    R=ch*max(ring,.01);d=np.sqrt((X-cx-cw*.05)**2+(Y-(hor-ch*.02))**2);up=np.clip((hor-Y)/18,0,1)
    rl=np.exp(-((d-R)/6.5)**2)*1.0+np.exp(-((d-R)/30)**2)*.30+np.exp(-((d-R)/100)**2)*.10
    o+= (rl*up*(ring>0))[...,None]*np.array([255,252,246])
    rf=np.exp(-(((X-cx-cw*.05))/(R*1.0))**4)*np.exp(-((Y-hor)/60))*np.clip((Y-hor)/12,0,1);o+=rf[...,None]*46*(ring>0)
    # reflection: mirror each column at the car's lower edge
    A=c[...,3];bot=np.array([np.max(np.where(A[:,i]>120)[0]) if (A[:,i]>120).any() else 0 for i in range(cw)],np.float32)
    env=cv2.dilate(bot[None],np.ones((1,cw//9|1)))[0];env=cv2.GaussianBlur(env[None],(0,0),cw/40)[0]
    mx,my=np.meshgrid(np.arange(W,dtype=np.float32)-x0,np.arange(H,dtype=np.float32)-y0)
    e=np.interp(mx[0],np.arange(cw),env)[None];src=2*e-my
    ref=cv2.remap(c,mx,src.astype(np.float32),cv2.INTER_LINEAR,borderValue=(0,0,0,0));ref=cv2.GaussianBlur(ref,(0,0),5).astype(np.float32)
    ra=ref[...,3:]/255*np.exp(-np.clip(my-e,0,None)/(ch*.26))[...,None]*.42*(my>e-4)[...,None];o=o*(1-ra)+ref[...,:3]*ra*1.0
    # contact shadow
    sh=np.zeros((H,W),np.float32);pts=[(x0+i,y0+env[i]-2) for i in range(int(cw*.03),int(cw*.97),8)];pts+= [(x0+i,y0+env[i]-ch*.2) for i in range(int(cw*.97),int(cw*.03),-8)]
    cv2.fillPoly(sh,[np.int32(pts)],1);s1=cv2.GaussianBlur(sh,(0,0),7);s2=cv2.GaussianBlur(sh,(0,0),34);o*=(1-np.clip(s1*.9+s2*.45,0,.95))[...,None]
    a=c[...,3:].astype(np.float32)/255;yy0=max(0,y0);ys=slice(yy0,base);xs=slice(max(0,x0),min(W,x0+cw));cs=(slice(yy0-y0,ch),slice(max(0,-x0),max(0,-x0)+xs.stop-xs.start))
    o[ys,xs]=o[ys,xs]*(1-a[cs])+c[cs][...,:3].astype(np.float32)*1.05*a[cs]
    o+=np.random.default_rng(3).normal(0,1.6,(H,W,1));return np.clip(o,0,255).astype(np.uint8)
if __name__=='__main__':
    T=[cv2.resize(scene(n),(540,675)) for n in P]
    while len(T)%6:T.append(T[0]*0)
    cv2.imwrite('studio.jpg',np.vstack([np.hstack(T[i:i+6]) for i in range(0,len(T),6)]))
