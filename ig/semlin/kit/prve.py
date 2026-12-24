from kit import *
o='out/1_flota/'
render(o+'1.jpg',f'<div class=t>{LOGO}<h1>Preko 40 auta.<br>Nula depozita.</h1></div>'+SWIPE('Nađi svoj'),'x3',top=262)
grid(o+'2.jpg','Za grad',['fiesta','clio','p208','mg3','corsa','fabia'])
grid(o+'3.jpg','Za dug put',['superb','insignia','passat-b7','p508','megane','focus'])
grid(o+'4.jpg','Za porodicu',['lodgy','meriva','cmax','f500l','golf-plus','caddy'])
grid(o+'5.jpg','Za utisak',['a6','bmw5-g30','e-kupe','bmw4','bmw3','x3'])
render(o+'6.jpg','<div class=t><h1 class=m>Kako iznajmljuješ</h1></div><div class=rows style="top:250px"><div>Depozit<b>nema ga</b></div><div>Kilometraža<b>neograničena</b></div><div>Najkraći najam<b>2 dana</b></div><div>Cena<b>od 19 € dnevno</b></div><div>Mesečno<b>od 300 €</b></div><div>Preuzimanje<b>Zemun ili aerodrom</b></div></div><div class=note style="bottom:215px">Slike su ilustracije modela. Tačnu cenu i termin potvrđujemo u dogovoru.</div>'+PHONE)
o='out/2_izbor/'
render(o+'1.jpg',f'<div class=t>{LOGO}<h1>Biraš jedan.<br>Koji?</h1></div>'+SWIPE('Četiri za vikend'),'e-kupe',top=262)
for i,(c,n,p) in enumerate([('bmw4','BMW serije 4','Dvoje vrata, puno stava'),('e-kupe','Mercedes E kupe','Klasa koja se vidi'),('a6','Audi A6','Miran, a svi ga primete'),('bmw5-g30','BMW serije 5','Za posao i za posle posla')],1):
    render(o+f'{i+1}.jpg',f'<div class=n>{i}</div><div class=t style="right:220px"><h1 class="{"m" if len(n)<9 else "s"}">{n}</h1><p>{p}</p></div>'+SWIPE(),c,top=205)
render(o+'6.jpg','<div class=t><h1 class=m>1, 2, 3 ili 4?</h1><p>Napiši broj u komentaru.</p></div><div class=rows><div>Depozit<b>nema ga</b></div><div>Kilometraža<b>neograničena</b></div><div>Najam<b>od 2 dana</b></div></div><div class=note style="bottom:215px">Slike su ilustracije modela.</div>'+PHONE)
o='out/3_aerodrom/'
render(o+'1.jpg',f'<div class=t>{LOGO}<h1>Sletiš.<br>Auto te čeka.</h1></div>'+SWIPE('Aerodrom Nikola Tesla'),'bmw5-f10',top=262)
for i,(c,h,p) in enumerate([('p208','Dolaziš sam?','Peugeot 208. Lako kroz grad.'),('lodgy','Dolazite svi?','Dacia Lodgy. Porodica i koferi.'),('superb','Ideš dalje?','Škoda Superb. Za dug put.')],2):
    render(o+f'{i}.jpg',f'<div class=t><h1 class=m>{h}</h1><p>{p}</p></div>'+SWIPE(),c,top=205)
render(o+'5.jpg','<div class=t><h1 class=m>Tri koraka<br>do ključeva</h1></div><div class=st style="top:330px"><div><i>1</i>Pošalji datum i broj leta na WhatsApp</div><div><i>2</i>Dogovorimo auto i cenu</div><div><i>3</i>Preuzmeš ga na aerodromu</div></div><div class=note style="bottom:215px;font-size:30px">Ponesi vozačku i ličnu kartu ili pasoš. Slike su ilustracije modela.</div>'+PHONE)

render('out/story/novo.jpg',f'<div class=t>{LOGO}<h1>Preko 40 auta.<br>Nula depozita.</h1><p>Pogledaj novu objavu na profilu.</p></div><div class=note style="bottom:285px">Slika je ilustracija modela.</div>'+PHONE,'x3',story=True,top=540)
