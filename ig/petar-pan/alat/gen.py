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
# A
page('a1','<div class=b style="top:170px"><h1>Prozori za cele zgrade.</h1><p style="margin-top:28px">PVC i ALU stolarija iz sopstvene proizvodnje.</p></div>'+facade(780,4),D,'#fff',n='1/4')
rows=lambda x:''.join(f'<div class=r>{a}<small>{b}</small></div>' for a,b in x)
page('a2','<div class=b style="top:190px"><h2 style="margin-bottom:50px">Sve za otvore na jednom mestu</h2>'+rows([('PVC stolarija','Prozori i balkonska vrata'),('ALU stolarija','Za veće otvore i zastakljenja'),('Roletne i komarnici','U istoj isporuci sa prozorima'),('Ugradnja na objektu','Od proizvodnje do montaže'),('Garancija i ugovoren rok','Sve piše u ugovoru')])+'</div>',L,D,n='2/4')
page('a3','<div class=b style="top:190px"><h2 style="margin-bottom:60px">Gde smo radili</h2>'+rows([('Pančevo','Dve stambene zgrade'),('Zlatibor','Više zgrada'),('Beograd','Kompleks Voždov kvart')])+'</div>'+facade(430,2,2),A,'#fff',n='3/4')
cta('a4','Gradiš? Javi se.','Pošalji projekat ili mere otvora i tražimo najbolje rešenje za tvoj objekat.','4/4')
# B
two=win(72,40,440,600,'#FFFFFF','url(#d)')+win(568,40,440,600,A,'url(#d)',t=15)
page('b1','<div class=b style="top:170px"><h1 style="font-size:150px">PVC ili ALU?</h1><p style="margin-top:20px">Zavisi od otvora, ne od mode.</p></div>'+svg(1080,720,two,'left:0;bottom:60px'),'#C9D3D7',D,n='1/5')
page('b2','<div class=b style="top:190px"><h2 style="margin-bottom:46px">PVC biraš kad ti je važno</h2>'+rows([('Toplo za manje para','Dobra izolacija uz povoljniju cenu'),('Malo održavanja','Dovoljna je voda i blag deterdžent'),('Standardni otvori','Sobe, kuhinje, balkonska vrata')])+'</div>'+svg(1080,440,win(72,30,936,560,'#FFFFFF','url(#d)',3,t=34),'left:0;bottom:0'),L,D,n='2/5')
page('b3','<div class=b style="top:190px"><h2 style="margin-bottom:46px">ALU biraš kad ti je važno</h2>'+rows([('Velika stakla','Krut materijal nosi veće raspone'),('Tanji ramovi','Više svetla, moderniji izgled'),('Termoprekid','Bez njega aluminijum provodi hladnoću')])+'</div>'+svg(1080,440,win(72,30,936,560,'#59636A','url(#y)',2,t=16),'left:0;bottom:0'),D,'#fff',n='3/5')
page('b4','<div class=b style="top:190px"><h2>Na istom objektu mogu oba</h2><p style="margin-top:34px">PVC za stanove, ALU za ulaz, lokale i velika zastakljenja. Tako platiš jače tamo gde zaista treba.</p></div>'+svg(1080,660,''.join(win(72+i*318,20,300,240,'#fff','url(#d)') for i in range(3))+win(72,310,936,400,A,'url(#d)',4,t=16,handle=False),'left:0;bottom:0'),'#C9D3D7',D,n='4/5')
cta('b5','Nisi siguran šta ti treba?','Pošalji mere ili sliku otvora, pa ti kažemo šta ima smisla.','5/5')
# C
dim=win(190,60,700,470,A,'url(#y)',2,t=30)+f'<g stroke="{D}" stroke-width="4"><path d="M190 575H890M190 555V595M890 555V595M135 60V530M115 60H155M115 530H155"/></g>'
page('c1','<div class=b style="top:170px"><h1 style="font-size:94px">5 pitanja pre nego što ugovoriš stolariju za zgradu</h1></div>'+svg(1080,640,dim,'left:0;bottom:30px'),Y,D,n='1/7')
qs=[('Ko proizvodi, a ko samo preprodaje?','Kad je proizvodnja u istoj kući, izmene i reklamacije rešavaš sa jednim čovekom.'),('Da li je rok u ugovoru?','Stolarija zatvara objekat. Kad ona kasni, čekaju i malteri, i podovi, i fasada.'),('Ko radi ugradnju?','Dobar prozor loše ugrađen propušta vazduh i vodu. Traži jednu odgovornost za oba.'),('Šta tačno pokriva garancija?','Profil, staklo, okov i ugradnja nisu isto. Traži da svaka stavka piše posebno.'),('Šta je uračunato u cenu?','Roletne, komarnici, okapnice, transport, demontaža. Poredi samo ponude sa istim stavkama.')]
for i,(q,a) in enumerate(qs):
    dk=i%2==0
    page(f'c{i+2}',f'<div class=b style="top:190px"><h1 style="font-size:92px">{q}</h1><p style="margin-top:44px;font-size:46px">{a}</p></div>'+svg(1080,470,win(72,30,936,700,'#59636A' if dk else '#fff','url(#y)' if dk else 'url(#d)',i%3+1,t=30),'left:0;bottom:0'),D if dk else L,'#fff' if dk else D,n=f'{i+2}/7')
cta('c7','Postavi ih i nama.','Sopstvena proizvodnja, ugradnja, garancija i ugovoren rok.','7/7')
# stories
S=1920
page('s1','<div class=b style="top:330px"><h1>Prozori za cele zgrade.</h1><p style="margin:36px 0 50px;font-size:48px">PVC i ALU stolarija, roletne, komarnici i ugradnja.</p><div class=t>064 999 7771</div></div>'+facade(860,4),D,'#fff',S)
page('s2','<div class=b style="top:330px"><h1 style="font-size:150px">PVC ili ALU?</h1><p style="margin-top:30px;font-size:48px">Kad šta ima smisla, pogledaj u novoj objavi na profilu.</p></div>'+svg(1080,720,two,'left:0;bottom:290px'),'#C9D3D7',D,S)
page('s3','<div class=b style="top:330px"><h1>Gradiš zgradu?</h1><p style="margin-top:36px;font-size:48px">5 pitanja pre nego što ugovoriš stolariju. Sačuvaj objavu na profilu.</p></div>'+svg(1080,640,dim,'left:0;bottom:330px'),Y,D,S)
