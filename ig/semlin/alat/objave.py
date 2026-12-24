from slajd import *
o='out/1_audi_a6/';make(o+'slajd_1.jpg','<div class=t>LOGO<h1 class=x>Audi A6</h1><p>Bez depozita. Neograničena kilometraža.</p></div>'+SWIPE,'a6',base=1110)
make(o+'slajd_2.jpg','<div class=t><h1>Vozi koliko hoćeš</h1><p>Kilometre ne brojimo i ne naplaćujemo.</p></div>'+SWIPE,'a6',cw=1560,cx=700,base=1160,ring=0)
make(o+'slajd_3.jpg','<div class=t><h1>Tvoj je već od 2 dana</h1></div><div class=rows><div>Depozit<b>nema ga</b></div><div>Kilometraža<b>neograničena</b></div><div>Najkraći najam<b>2 dana</b></div><div>Preuzimanje<b>Zemun ili aerodrom</b></div><div>Radno vreme<b>svaki dan 9–22 h</b></div></div>'+foot())
o='out/2_karavani/';make(o+'slajd_1.jpg','<div class=t>LOGO<h1>Koji karavan biraš za put?</h1></div>'+SWIPE,'p508',base=1130,cw=940)
for i,(c,n,d) in enumerate([('superb','Škoda Superb','Udobnost za duge relacije'),('passatb7','VW Passat','Mesta za sve i za sav prtljag'),('insignia','Opel Insignia','Dug put prođe lakše'),('p508','Peugeot 508 RXH','Karavan koji se izdvaja')],1):
    make(o+f'slajd_{i+1}.jpg',f'<div class=n>{i}</div><div class=t style="right:250px"><h1 class=m>{n}</h1><p>{d}</p></div>'+SWIPE,c)
make(o+'slajd_6.jpg','<div class=t><h1>Broj 1, 2, 3 ili 4?</h1><p>Napiši u komentaru.<br>Za termin i cenu pozovi ili piši.</p></div><div class=rows style="top:560px"><div>Depozit<b>nema ga</b></div><div>Kilometraža<b>neograničena</b></div><div>Van Srbije<b>može, uz najavu</b></div></div>'+foot())
o='out/3_aerodrom/';make(o+'slajd_1.jpg','<div class=t>LOGO<h1>Sletiš.<br>Auto te čeka.</h1><p>Aerodrom Nikola Tesla, bez depozita.</p></div>'+SWIPE,'bmw5',base=1150,cw=960)
make(o+'slajd_2.jpg','<div class=t><h1>Dolaziš sam?</h1><p>Ford Fiesta. Lako kroz grad, lako za parking.</p></div>'+SWIPE,'fiesta',base=1120,cw=940)
make(o+'slajd_3.jpg','<div class=t><h1>Dolazi cela porodica?</h1><p>Opel Meriva. Ima mesta i za kofere.</p></div>'+SWIPE,'meriva',base=1140,cw=920)
make(o+'slajd_4.jpg','<div class=t><h1>Tri koraka do ključeva</h1></div><div class=st><div><i>1</i>Pošalji datum i broj leta na WhatsApp</div><div><i>2</i>Dogovorimo auto i cenu</div><div><i>3</i>Preuzmeš auto na aerodromu</div></div><div class=t style="top:880px"><p>Potrebni su vozačka dozvola i lična karta ili pasoš.</p></div>'+foot())
