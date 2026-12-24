# Painted sets and props for Der Club V8. Every set is split into depth layers, so the camera can move through it.
from engine import *
import random
def mood(l=(-1,-.7),key='FFE3B0',amb='1A1B45',sh=.5):G.light=l;G.key=key;G.amb=amb;G.sh=sh
def rnd(s):return random.Random(s)
def dabs(n,x0,y0,x1,y1,cs,w=(14,34),h=(5,10),a=.5,seed=1,rot=0,bl=0):
 # loose brush strokes
 q=rnd(seed)
 for _ in range(n):
  with at(q.uniform(x0,x1),q.uniform(y0,y1),1,rot+q.uniform(-14,14)):oval(0,0,q.uniform(*w),q.uniform(*h),q.choice(cs),a*q.uniform(.5,1),bl)
def bush(x,y,w,h,c,seed=1,n=60,lit='B9D98A'):
 q=rnd(seed);p=join(*[ov(x+q.uniform(-.7,.7)*w,y+q.uniform(-.25,.5)*h,w*q.uniform(.3,.5),h*q.uniform(.4,.62)) for _ in range(8)]);vol(p,c,h*.22,h*.16)
 with clip(p):
  for _ in range(n):
   a,b=q.uniform(-1,1),q.uniform(-.8,1)
   with at(x+a*w,y+b*h,1,q.uniform(-50,50)):oval(0,0,h*.09,h*.045,mixc(c,lit,.5) if (a*G.light[0]+b*G.light[1])>q.uniform(-.2,.7) else dk(c,.72),.6)
def leaf5(x,y,s,rot,c):
 # chestnut leaf
 with at(x,y,s,rot):
  line([(0,0),(0,90)],dk(c,.8),7)
  for a,L in((-96,.62),(-52,.86),(0,1),(52,.86),(96,.62)):
   with at(0,0,L,a):
    p=sm([(0,0,0),(-26,-70),(-44,-150),(0,-236,0),(44,-150),(26,-70)]);vol(p,c,14,10,rim=.5);line([(0,-6),(0,-214)],mixc(c,'E6F0B0',.45),4,.8)
    for q in range(5):
     for d in(-1,1):line([(0,-40-q*32),(d*30,-66-q*32)],mixc(c,'E6F0B0',.35),2.4,.6)
def cloud(x,y,s,c,a=.8):fill(join(ov(x,y,120*s,26*s),ov(x-50*s,y-22*s,60*s,34*s),ov(x+34*s,y-30*s,66*s,42*s)),c,a,9*s)
def lamp(x,y,s=1,c='FFD58A',r=520,a=.42):
 with at(x,y,s):
  shadow(6,214,84,16,.5,8);vol(rr(-6,60,12,150,4),'8A6238',4,3);vol(ov(0,208,62,14),'8A6238',5,4);vol(pl([(-62,-60),(62,-60),(104,66),(-104,66)]),'FFDFA0',12,14,.18);oval(0,66,104,12,'FFF6D6',.9)
def lampglow(x,y,r=560,c='FFCF85',a=.42):glow(x,y,r,c,a*(1+.02*sin(G.T*9)));glow(x,y,r*.35,'FFF0C8',a*.7)
def wood(x,y,w,h,c,n=26,seed=2,vert=False):
 box(x,y,w,h,c);q=rnd(seed)
 for _ in range(n):
  a=q.uniform(0,1)
  if vert:X=x+a*w;line(sm([(X,y),(X+q.uniform(-9,9),y+h*.5),(X+q.uniform(-6,6),y+h)],False),dk(c,q.choice([.72,.82,1.2])),q.uniform(1.5,5),.35,1)
  else:Y=y+a*h;line(sm([(x,Y),(x+w*.5,Y+q.uniform(-9,9)),(x+w,Y+q.uniform(-6,6))],False),dk(c,q.choice([.72,.82,1.2])),q.uniform(1.5,5),.35,1)
def books(x,y,w,h,seed=1):
 q=rnd(seed);X=x
 while X<x+w-12:
  b=q.uniform(13,30);k=h*q.uniform(.68,.97);c=q.choice(['7E3B47','2D6A72','A87A3F','3B4377','5B7A5A','8C5A3A','C2A878','4E2E4D']);
  shade(X,y+h-k,b-2,k,mixc(c,'FFFFFF',.14),dk(c,.55),side=True);box(X+3,y+h-k*.84,b-8,4,gold,0,.6);box(X+3,y+h-k*.2,b-8,3,gold,0,.45);X+=b
def shelf(x,y,w,rows,rh=128,seed=1):
 box(x-14,y-20,w+28,rows*rh+34,'3A2230',4)
 for i in range(rows):
  box(x,y+i*rh,w,rh-14,'1E1428');books(x+6,y+i*rh+8,w-12,rh-24,seed*31+i);shade(x-8,y+i*rh+rh-16,w+16,17,'8A5A44','54323A')
def frame(x,y,w,h,c='B98A45',inner='4A4058'):
 vol(rr(x,y,w,h,4),c,8,6);box(x+14,y+14,w-28,h-28,'2A1E30');box(x+22,y+22,w-44,h-44,inner)
def portraitpic(x,y,w,h):
 frame(x,y,w,h,inner='564A54');oval(x+w/2,y+h*.42,w*.13,h*.15,'C9A48A',.8,2);fill(sm([(x+w*.24,y+h-24,0),(x+w*.3,y+h*.68),(x+w*.5,y+h*.6),(x+w*.7,y+h*.68),(x+w*.76,y+h-24,0)]),'20192E',.9,1)
def window(x,y,w,h,sky=('28336E','7C8FD0'),cols=2,rows=3,view=None):
 box(x-24,y-24,w+48,h+48,'2B1E33',6);shade(x,y,w,h,*sky)
 with clip(pl([(x,y),(x+w,y),(x+w,y+h),(x,y+h)])):
  if view:view(x,y,w,h)
 for i in range(1,cols):box(x+i*w/cols-6,y,12,h,'2B1E33')
 for i in range(1,rows):box(x,y+i*h/rows-5,w,10,'2B1E33')
 vol(rr(x-40,y+h+12,w+80,28,4),'6A4350',8,6)
def spires(x,y,w,h,moon=1):
 q=rnd(int(x+w))
 for k in range(9):
  X=x+k*w/8;hh=h*q.uniform(.18,.38);box(X-w*.07,y+h-hh,w*.14,hh,'1B2150')
  if k%3==1:fill(pl([(X-w*.05,y+h-hh),(X,y+h-hh-h*.22),(X+w*.05,y+h-hh)]),'1B2150')
  for j in range(3):box(X-w*.03,y+h-hh+18+j*30,8,13,'FFD27A',0,.85 if q.random()>.4 else .1)
 moon and oval(x+w*.72,y+h*.2,26,26,'F6EFD8',.9,1)
def curtain(x,y,w,h,c):
 shade(x,y,w,h,c,dk(c,.6))
 for k in range(7):shade(x+k*w/7,y,w/14,h,dk(c,.55),dk(c,.4),.7);shade(x+(k+.5)*w/7,y,w/22,h,dk(c,1.25),dk(c,.8),.6)

# ---------- outdoor ----------
def house(x,y,s=1,wall='F1D3A2',roof='A9483F',lit=1,night=0):
 with at(x,y,s):
  shade(-190,0,380,250,wall,dk(wall,.72));shade(60,0,130,250,dk(wall,.8),dk(wall,.55),.6)
  vol(pl([(-240,6),(-150,-130),(150,-130),(240,6)]),roof,26,18);[line([(-226+q*12,-10-q*22),(226-q*12,-10-q*22)],dk(roof,.8),3,.5) for q in range(6)]
  vol(rr(84,-178,40,80),dk(roof,.8),8,5)
  for X in(-140,-30,84):
   box(X-6,54,70,86,'FFF6DE' if not night else '3A2C44');shade(X,60,58,74,'FFE9A8' if lit else '30365F','FFC46A' if lit else '1C2147');box(X+26,60,5,74,'8C6A55');box(X,94,58,5,'8C6A55')
  shade(-30,164,58,86,'7B4A3C','4A2A2E')
def garden(tree=1,front=1,z=0,behind=None):
 mood((.9,-.8),'FFE9A8','173A52',.44)
 def far():
  shade(-200,-200,2320,900,'86C5D8','FFE6B4');glow(1440,250,620,'FFF3C4',.9);oval(1440,250,74,74,'FFF8DE',.95,6)
  cloud(520,170,1.5,'FFF6E4');cloud(980,280,1.1,'FFF1DA');cloud(1750,120,1.3,'FFF6E4')
  fill(sm([(-200,640,0),(100,520),(520,580),(980,500),(1480,560),(2120,500,0),(2120,900,0),(-200,900,0)]),'7DB2A4',1,3)
 def mid():
  house(1500,470,1.15)
  for k in range(9):bush(-60+k*265,722+18*sin(k*2),180,95,['2F7F6B','24695F','3B8F6D'][k%3],k+3)
 def lawn():
  shade(-200,775,2320,520,'4FA06A','14505A');dabs(260,-160,800,2080,1240,['7DC07A','2F8262','A8D27C','1F6A5C'],(18,60),(3,6),.4,5)
  beam([(900,780),(1500,780),(1100,1250),(200,1250)],'FFF0B0',.35,40)
 def trunk():
  l=limb([(300,540),(430,460),(760,300),(1100,250),(1500,120)],[70,56,40,28,14]);vol(l,'63403C',18,14)
  p=sm([(170,-200,0),(196,300),(170,760),(60,1000),(-60,1250,0),(560,1250,0),(470,960),(440,700),(452,300),(500,-200,0)]);vol(p,'6B4640',60,44,.62)
  with clip(p):
   q=rnd(4)
   for k in range(46):X=70+k*11;line(sm([(X,-200),(X+q.uniform(-22,22),200),(X+q.uniform(-18,18),600),(X+q.uniform(-60,40),1250)],False),q.choice(['3E2530','8B6250','4C2F36','A67A5C']),q.uniform(3,9),.5,1.2)
 still('g_far',.15,far);still('g_mid',.4,mid);still('g_lawn',.7,lawn)
 if behind:behind()
 if tree:still('g_trunk',.95,trunk)
 glow(1440,250,900,'FFE9B0',.35)
def canopy(seed=3,n=26,y=60,blur=0,d=1.35,cs=('2C7D5A','3F965F','1F6354','5BAA62'),span=(-150,2070)):
 def fn():
  q=rnd(seed)
  for k in range(n):leaf5(lerp(*span,(k+.5)/n)+q.uniform(-50,50),y+q.uniform(-130,90),q.uniform(.55,.95),q.uniform(120,240),q.choice(cs))
 with at(0,5*sin(G.T*.9)):still(f'canopy{seed}{n}{y}{blur}',d,fn,blur)
def dusk(h=1):
 mood((.6,-.9),'FFB676','1A1740',.55)
 def far():
  shade(-200,-200,2320,960,'3E3A72','FFA868',mid='B4627A');box(-200,740,2320,400,'24384C');glow(980,640,800,'FFC27A',.8);cloud(420,250,1.6,'8C5A84',.7);cloud(1500,190,1.8,'7A5080',.7)
 def mid():
  h and house(1500,470,1.15,'8A6A8E','4E3358')
  for k in range(9):bush(-60+k*265,722+18*sin(k*2),180,95,['2A4560','233A58','31506A'][k%3],k+3,lit='E09A78')
 def lawn():shade(-200,775,2320,520,'3A5A6C','131A3C');dabs(200,-160,800,2080,1240,['5A7C7C','20304F','B98A78'],(18,60),(3,6),.35,5)
 still('d_far',.15,far);still(f'd_mid{h}',.4,mid);still('d_lawn',.7,lawn)
def nightsky(moon=(1500,190)):
 shade(-200,-200,2320,1450,'0E1440','5A4796');q=rnd(8)
 for _ in range(90):oval(q.uniform(-160,2080),q.uniform(-160,560),1.8,1.8,'F2EFFF',q.uniform(.2,.9))
 glow(*moon,340,'C9CCFF',.5);z=sk.Op(ov(*moon,56),ov(moon[0]+26,moon[1]-14,50),sk.PathOp.kDifference_PathOp);fill(z,'F7F1DA');cloud(400,300,2,'5B4E98',.6);cloud(1250,380,1.7,'6A559C',.5)
def tower(x,y,w,h,c='34407F',lit=(1,3),top=1):
 shade(x,y,w,h,mixc(c,'8E9AE0',.25),dk(c,.6));shade(x+w*.62,y,w*.38,h,dk(c,.7),dk(c,.5),.8);q=rnd(int(x))
 for _ in range(int(h/14)):X=x+q.uniform(0,w-40);box(X,y+q.uniform(0,h),q.uniform(18,44),7,dk(c,q.choice([.8,1.25])),2,.35)
 for k in range(int(h//170)):
  Y=y+60+k*170;p=join(rr(x+w/2-20,Y+20,40,64),ov(x+w/2,Y+20,20,26));fill(p,'FFCF7A' if k in lit else '161C4A');line([(x+w/2,Y),(x+w/2,Y+84)],'20265A',4)
  if k in lit:glow(x+w/2,Y+40,120,'FFC870',.4)
  vol(rr(x-8,Y+116,w+16,14,2),dk(c,1.15),4,3)
 if top:
  for k in range(5):vol(rr(x-10+k*(w+20)/5,y-36,(w+20)/5-8,42,2),c,6,4)
def cambridge(gate=1):
 mood((-.8,-.8),'FFCF8A','0F1238',.55)
 def mid():
  box(-200,640,2320,400,'1A2054')
  for k in range(8):
   X=-120+k*290;box(X,470+20*(k%3),270,420,'232A66');fill(pl([(X-14,474+20*(k%3)),(X+135,380+20*(k%3)),(X+284,474+20*(k%3))]),'1A2054')
   for j in range(4):
    for i in range(2):box(X+36+j*56,540+i*96+20*(k%3),24,42,'FFC870' if (j*3+i+k)%4==0 else '161B48',8)
  tower(1250,250,150,640)
 def gatef():
  tower(690,190,150,720,lit=(0,2));tower(1080,190,150,720,lit=(1,));shade(830,300,260,600,'3C4888','232A62')
  for k in range(3):fill(join(rr(866+k*68,380,44,90),ov(888+k*68,380,22,30)),'FFD98C');
  glow(960,420,260,'FFC870',.45);p=join(rr(862,690,196,220),ov(960,690,98,110));vol(p,'161B4A',12,9);p=join(rr(884,704,152,206),ov(960,704,76,90));shade(0,0,1,1,ink,ink);fill(p,'FFD28A');glow(960,790,330,'FFC46A',.6)
 def ground():
  shade(-200,890,2320,420,'2C3A70','10163C');
  if gate:fill(pl([(890,896),(1030,896),(1500,1260),(420,1260)]),'4E4C86',.9,3);beam([(890,900),(1030,900),(1330,1250),(600,1250)],'FFCB7C',.4,30)
  for k in range(60):q=rnd(k);Y=q.uniform(905,1240);w=(Y-880)*1.5;oval(960+q.uniform(-1,1)*w,Y,20+(Y-900)*.1,6+(Y-900)*.03,'6A67A4',.35)
 still('c_sky',.1,nightsky);still('c_mid',.35,mid)
 if gate:still('c_gate',.6,gatef)
 still('c_ground',.75,ground)
def streetlamp(x,y,s=1):
 with at(x,y,s):vol(rr(-7,-330,14,340,4),'161A3A',4,3);vol(pl([(-34,-330),(34,-330),(24,-410),(-24,-410)]),'FFDB94',6,8,.2);fill(pl([(-38,-410),(38,-410),(0,-446)]),'161A3A')
 lampglow(x,y-370*s,330*s,'FFC870',.5)
def road():
 mood((.8,-.6),'C8D2FF','0A0C2A',.6)
 def mid():
  fill(sm([(-200,640,0),(200,540),(520,600),(900,520),(1300,590),(1700,510),(2120,580,0),(2120,900,0),(-200,900,0)]),'1B2250',1,3)
  for k in range(24):X=-160+k*98;h=120+60*sin(k*5);fill(pl([(X-44,712),(X,712-h),(X+44,712)]),'11163A',1,2)
 def ground():
  shade(-200,700,2320,200,'3A3E66','272A4C');box(-200,700,2320,8,'6B6F9A',0,.6);shade(-200,880,2320,420,'1C2850','0C1130');dabs(150,-160,890,2080,1240,['2E3E66','141B3E'],(6,12),(18,34),.5,3)
 still('r_sky',.1,lambda:nightsky((1500,180)));still('r_mid',.35,mid);still('r_gr',.8,ground)
def car(x,y,s,c='3E5A9E',hazard=0,lights=1,who=1,taxi=0):
 with at(x,y,s):
  shadow(0,96,350,30,.6);roof=sm([(-262,-34,0),(-206,-128),(-120,-150),(70,-150),(140,-124),(226,-34,0)]);vol(roof,c,18,14)
  for p in([(-228,-42),(-186,-118),(-118,-132),(-32,-132),(-32,-42)],[(-12,-42),(-12,-132),(62,-132),(120,-108),(188,-42)]):shade(0,0,1,1,ink,ink);fill(pl(p),'9FB4DA',.85);
  if who:   # father at the wheel, Hans on the back seat
   with clip(join(pl([(-228,-42),(-186,-118),(-118,-132),(-32,-132),(-32,-42)]),pl([(-12,-42),(-12,-132),(62,-132),(120,-108),(188,-42)]))):
    box(-240,-140,440,110,'2A3560',0,.72);who!=2 and fig('father',62,-72,.135,1.8,-.05,legs=False);line(ov(118,-46,9,24),'12142E',5);fig('hans',-122,-68,.125,1.7,.05,legs=False)
    fill(pl([(-200,-42),(-150,-140),(-120,-140),(-170,-42)]),'E8F0FF',.16,2);fill(pl([(90,-42),(130,-140),(150,-140),(112,-42)]),'E8F0FF',.13,2)
  body=sm([(-336,60,0),(-346,10),(-318,-32),(-150,-46),(150,-46),(300,-24),(344,12),(338,60,0)]);vol(body,c,24,18);line(sm([(-326,-8),(0,-20),(326,0)],False),mixc(c,'FFFFFF',.5),4,.6);line([(-22,-42),(-22,58)],dk(c,.6),4);line([(-60,2),(-32,2)],dk(c,.5),7)
  for d in(-206,206):oval(d,66,64,60,'0D0F26');vol(ov(d,70,50),'1B1D36',8,6);vol(ov(d,70,27),'8C93B4',6,5);[line([(d,70),(d+24*cos(a),70+24*sin(a))],'4A5078',5) for a in np.arange(G.T*0,6.28,1.256)]
  if lights:
   oval(330,4,13,12,'FFF4CC');glow(340,4,150,'FFE9A8',.8)
   for k in range(7):q=180+k*110;beam([(336,2),(336+q,-6-q*.13),(336+q+30,30),(336+q,20+q*.20),(336,14)],'FFE9A8',.085,10+k*3)
  oval(-338,2,9,13,'D43A48')
  if hazard:
   for h in((-338,2),(328,22)):glow(*h,200,'FF9A3C',.9);oval(*h,11,11,'FFC070')

# ---------- rooms ----------
def table(y=820,c='7E4B3E',cloth=0):
 def fn():
  if cloth:shade(-200,y,2320,1250-y,'F4EBDC','A79CB0');[line(sm([(k*170-150,y+10),(k*170-190,1250)],False),'B9AEBE',10,.25,6) for k in range(14)]
  else:
   shade(-200,y,2320,1250-y,c,dk(c,.42));q=rnd(3)
   for k in range(34):Y=y+8+(k/34)**1.6*(1240-y);line(sm([(-200,Y),(900,Y+q.uniform(-5,5)),(2120,Y+q.uniform(-4,4))],False),dk(c,q.choice([.7,1.25,.85])),1.5+k*.09,.35,1)
  shade(-200,y-4,2320,10,mixc(c,'FFE0B0',.5),c,.8)
 still(f'table{y}{c}{cloth}',1,fn);
def refl(x,y,r=300,c='FFD9A0',a=.22):
 with at(x,y,1,0,.28):glow(0,0,r,c,a)
def office(z=0):
 mood((-.9,-.6),'FFD79A','14163E',.5)
 def wall():
  shade(-200,-200,2320,1450,'4B4A72','1C1D44');shelf(-150,40,560,8,seed=2);shelf(1500,40,560,8,seed=5)
  window(690,-60,540,690,view=spires,cols=3);frame(480,170,130,170,inner='8A5B4C');fill(sm([(505,320,0),(520,250),(560,226),(590,300,0)]),'D9A46C',.8,2)
  curtain(610,-120,86,900,'6B3448');curtain(1224,-120,86,900,'6B3448')
 still('office',.45,wall,2.2)
def officelamp(x=250,y=640):
 with layer(1):lamp(x,y,1.25)
 with layer(1):lampglow(x,y+20,760)
def cozy(c='3E3F6E',plant=1,night=1,name=''):
 mood((-.9,-.55),'FFD493','191A42',.5)
 def wall():
  shade(-200,-200,2320,1450,mixc(c,'FFD9B0',.16),dk(c,.5));[line([(k*78-200,-200),(k*78-200,1250)],dk(c,1.15),3,.25) for k in range(30)]
  window(760,40,400,560,('28336E','8093D6') if night else ('9ED0E4','FFE9C4'),view=spires if night else None);curtain(660,-20,110,760,'8A4650');curtain(1150,-20,110,760,'8A4650')
  frame(330,170,170,220,inner='C98F5F');oval(415,270,34,42,'F0D9B0',.7,3);frame(1420,140,240,180,inner='53799A');fill(pl([(1444,296),(1510,220),(1560,270),(1600,232),(1638,296)]),'2F5274',.9,1);shelf(1400,440,420,3,110,7)
  if plant:
   vol(pl([(130,700),(260,700),(240,850),(150,850)]),'B4644A',14,10)
   for k in range(11):a=-150+k*12;q=limb([(195,700),(195+70*cos(a*pi/180),620+60*sin(a*pi/180)),(195+190*cos(a*pi/180),640+230*sin(a*pi/180))],[4,13,3]);vol(q,'3C7F62' if k%2 else '2B6654',6,5)
 still('cozy'+c+str(night)+name,.45,wall,1.8)
def club(name='',door=0):
 mood((-.7,-.8),'FFC87E','170F2C',.52)
 def wall():
  shade(-200,-200,2320,1450,'5A2F33','24131F');wood(-200,430,2320,820,'5E3430',70,3,True)
  for k in range(9):
   X=-180+k*262;vol(rr(X,470,226,520,3),'6E3E36',12,9,.5);vol(rr(X+26,500,174,460,3),'59302F',-10,8,.5)
  shade(-200,424,2320,24,'A86C48','5E3434');shade(-200,-200,2320,626,'3E2440','55303C')
  for k,X in enumerate((90,420,1330,1660)):portraitpic(X,120,190,240)
 still('club'+name,.45,wall,2)
 with layer(.5):
  for X in(330,960,1590):
   vol(rr(X-9,250,18,60,4),'B08040',5,4);vol(pl([(X-34,250),(X+34,250),(X+22,190),(X-22,190)]),'FFE2A6',8,9,.15);lampglow(X,225,420,'FFBE6C',.45)
def ring():
 mood((.2,-1),'DCEBFF','0A0F33',.56)
 def far():
  shade(-200,-200,2320,1450,'1C2A62','070B24');q=rnd(9)
  for r in range(4):
   for k in range(30):X=-180+k*78+30*(r%2);Y=520+r*74;c=q.choice(['16204F','1D2A60','121A44']);oval(X,Y,25,30,c);fill(sm([(X-44,Y+110,0),(X-38,Y+42),(X,Y+26),(X+38,Y+42),(X+44,Y+110,0)]),c)
 still('ringfar',.35,far,3)
 with layer(.4):
  for k in range(6):X=160+k*320;oval(X,40,86,24,'F4FAFF');glow(X,50,360,'A9CCFF',.55);beam([(X-70,50),(X+70,50),(X+240,900),(X-240,900)],'BFD9FF',.09,40)
  for k in range(26):
   if sin(G.T*3+k*7.7)>.985:glow(100+k*71,600+(k*53)%180,90,'FFFFFF',.9)
def ropes(back=1):
 with layer(.75 if back else 1.25):
  for k,c in enumerate(('D8475A','F3EEE2','3F6BB0')):vol(rr(-250,560+k*118,2420,16 if back else 26,8),c,5,4)
def mat():
 def fn():shade(-200,930,2320,340,'9FB2D8','4A5E98');dabs(50,-150,950,2080,1240,['C8D6F0','7C92C4'],(60,160),(4,9),.3,3)
 still('mat',.95,fn)
def hospital():
 mood((.7,-.8),'FFFFFF','2A4A66',.4)
 def wall():
  shade(-200,-200,2320,1100,'D8E8E8','9FC0C8');shade(-200,900,2320,400,'8FB0BA','5E8592');shade(-200,560,2320,16,'6FA6AE','6FA6AE')
  shade(1240,170,300,740,'F4FAF8','C4DADC');box(1282,220,216,190,'8FB9CC',4);oval(1500,560,10,10,'5F7E8C');vol(rr(330,330,250,180,6),'F7FBFA',8,6);box(350,350,210,10,'D9475A');lb(352,384,200,5,20,'9DB8C0');shade(1660,150,110,110,'D9475A','C23A4D');box(1706,166,18,78,'FFFFFF');box(1676,196,78,18,'FFFFFF')
  for k in range(5):shade(k*460-80,-60,300,26,'FFFFFF','EAF6F6')
 still('hosp',.45,wall,2)
def lb(x,y,w,n,dy=20,c='8E8798',a=1.):
 for i in range(n):box(x,y+i*dy,w*(.7+.3*abs(sin(i*2.3+1)) if i<n-1 else .45),max(3,dy*.17),c,3,a)
def cellar():
 mood((.1,-1),'FFC878','150E24',.6)
 def wall():
  shade(-200,-200,2320,1450,'5B3F4C','1A1024');q=rnd(5)
  for r in range(17):
   for k in range(20):X=-200+k*124+62*(r%2);Y=-150+r*66;c=q.choice(['6A4650','5A3A48','734E52','4E3344']);vol(rr(X+3,Y+3,116,58,6),c,7,5,.4,.2)
  for k in range(3):
   X=60+k*170;oval(X+70,850,92,92,'2A1822');vol(ov(X+70,850,84),'8A5A3E',16,12);[line([(X+10+q2*24,790-10*(q2%3)),(X+10+q2*24,910+10*(q2%3))],'5C3A2C',4) for q2 in range(6)];oval(X+70,850,12,12,'3A2226')
  for r in range(3):
   for k in range(9):oval(1420+k*62,560+r*66,26,26,'1A1220');oval(1420+k*62,560+r*66,17,17,'35523F');oval(1416+k*62,554+r*66,5,5,'9AC09A',.7)
  shade(-200,985,2320,300,'3A2834','120B1A')
 still('cellar',.5,wall,1.5)
 a=4*sin(G.T*1.3)
 with layer(.9):
  with at(960,-60,1,a):line([(0,0),(0,170)],'120B1A',5);vol(pl([(-20,170),(20,170),(60,206),(-60,206)]),'2E2A36',6,5);oval(0,214,20,22,'FFF0C4')
  lampglow(960-160*sin(a*pi/180),160,900,'FFC070',.55)
def library():
 mood((-.8,-.6),'FFDCA0','121A3C',.5)
 def wall():
  shade(-200,-200,2320,1450,'31406E','141B40')
  for k in range(3):window(270+k*560,-80,250,640,('26326E','8FA2DC'),cols=2,rows=5,view=lambda *w,k=k:spires(*w,0))
  for k in range(4):shelf(-120+k*565,60,300,7,seed=k+11)
 still('library',.4,wall,2.4)
def greenlamp(x,y,s=1):
 with at(x,y,s):vol(rr(-5,0,10,130,3),'B98A45',3,3);vol(rr(-50,124,100,14,7),'B98A45',4,3);vol(sm([(-96,20,0),(-70,-34),(70,-34),(96,20,0)]),'2F8A62',12,9);oval(0,20,92,8,'FFF2C8')
 lampglow(x,y+60*s,330*s,'FFE2A0',.5)
def party(name=''):
 mood((.8,-.5),'FFB877','1A0F3A',.56)
 def wall():
  shade(-200,-200,2320,1450,'3A2A66','120A28');[shade(k*250-200,-200,120,1450,'4A3376','1A0F36',.35) for k in range(10)]
  for k in range(16):q=rnd(k+3);X=-120+k*140;Y=600+q.uniform(-50,60);oval(X,Y,42,50,'170E30');fill(sm([(X-92,1250,0),(X-86,Y+110),(X,Y+44),(X+86,Y+110),(X+92,1250,0)]),'170E30')
 still('party'+name,.3,wall,9)
 with layer(.45):
  for k in range(34):
   x=(k*337+53)%2080-60+22*sin(.5*G.T+k);y=(k*213)%760;c=['FF7E7E',gold,'6FE0D6','B79BFF'][k%4];r=16+k%6*8;a=.20+.08*sin(G.T*1.3+k*2)
   oval(x,y,r,r,c,a,1.5);oval(x,y,r*.82,r*.82,c,a*.5)
  glow(300,200,700,'FF9A6A',.22);glow(1650,260,760,'9A7CFF',.26)
def lake():
 mood((.7,-.9),'FFF0C0','1B4468',.42)
 def far():
  shade(-200,-200,2320,860,'8CC8E0','FFF0CC');glow(1360,250,560,'FFF6D0',.8);cloud(420,170,1.7,'FFFFFF');cloud(1080,110,1.2,'FFFFFF')
  for c,b,a,sd in(('8FB0D0',330,120,1),('6488B8',420,110,2),('426A98',500,76,4)):fill(sm([(-200,b+90,0)]+[(-200+k*230,b+a*sin(k*2.1+sd)-a*.4*cos(k*3.7)) for k in range(1,10)]+[(2120,b+60,0),(2120,900,0),(-200,900,0)],k=.7),c,1,1.5)
  q=rnd(6)
  for k in range(26):X=1300+q.uniform(0,520);Y=596-q.uniform(0,60)-(X-1300)*.06;box(X,Y,26,28,q.choice(['F2D2A0','E9B98A','F6E3C0']));fill(pl([(X-4,Y),(X+13,Y-14),(X+30,Y)]),'B4594A')
 def water():shade(-200,620,2320,620,'5CC8D0','12607E');dabs(120,-160,630,2080,1200,['9DE6E4','3AA6BC','D8FFF6'],(20,90),(2,5),.4,5)
 still('lfar',.15,far);still('lwater',.4,water)
 with layer(.4):
  for k in range(46):
   a=.25+.6*max(0,sin(G.T*1.6+k*1.9));y=634+(k*47)%430;box((k*163+18*G.T)%2200-140,y,30+(y-600)*.14,3+(y-600)*.008,'FFFDEB',3,a*.7)
  glow(1360,700,380,'FFF6D0',.4)
def terrace():
 def fn():
  shade(-200,900,2320,400,'D9B48E','8E6A66');[vol(rr(-160+k*210,700,34,210,10),'E9DCC4',9,7) for k in range(11)];vol(rr(-200,676,2320,38,8),'F2E6CE',10,8)
 still('terr',.85,fn)
def olive(x=60,y=120,seed=7):
 def fn():
  q=rnd(seed)
  for b in range(5):
   X,Y=x-160,y+b*70-140;pts=[(X,Y),(X+230,Y+60+b*16),(X+430,Y+150+b*20)];line(sm(pts,False),'5E5244',10)
   for k in range(24):
    a=k/24;PX=lerp(pts[0][0],pts[2][0],a);PY=lerp(pts[0][1],pts[2][1],a**1.2)
    with at(PX,PY,1,q.uniform(-80,100)):vol(ov(34,0,38,9),q.choice(['7E9A6C','A4B98A','5F7F60']),4,3)
 with at(0,3*sin(G.T)):still(f'olive{x}{seed}',1.4,fn,4)
def desk(c='5A3834',lx=520,ly=260):
 # table from above, one warm lamp
 mood((-.8,-.8),'FFDCA0','140E26',.5)
 def fn():
  shade(-200,-200,2320,1450,c,dk(c,.6));q=rnd(12)
  for k in range(90):Y=-190+k*16;line(sm([(-200,Y),(500,Y+q.uniform(-12,12)),(1300,Y+q.uniform(-12,12)),(2120,Y)],False),dk(c,q.choice([.7,.85,1.2,1.32])),q.uniform(1.5,6),.4,1)
  for k in range(5):line([(-200,60+k*250),(2120,64+k*250)],dk(c,.45),5,.8)
 still('desk'+c,.7,fn);
 with layer(.7):glow(lx,ly,1250,'FFCB86',.42)
def postwall(light=0,mark=0):
 mood((-.7,-.8),'FFCB86','160E20',.55)
 def fn():
  wood(-200,-200,2320,1450,'4E2E2A',60,4);q=rnd(21)
  for r in range(6):
   for k in range(10):
    X=-150+k*226;Y=-120+r*204;box(X,Y,206,184,'1A0F18',5);shade(X+6,Y+6,194,60,'0C070E','1A0F18')
    if q.random()<.6 and not(k==5 and r==3):
     with at(X+103,Y+128,1,q.uniform(-7,7)):vol(rr(-78,-46,156,90,3),q.choice(['E9DEC6','D9CDB6','CFC6C6']),9,7);line([(-78,-46),(0,8),(78,-46)],'B4A68E',3)
    shade(X-10,Y+182,226,18,'8A5A42','4A2A28');box(X+80,Y+176,46,15,'C9A05A',3)
 still('post',.8,fn)

# ---------- props ----------
def moth(x,y,s=1,rot=0,c='FFC04A',flap=None,a=1.):
 f=.25+.75*abs(cos(G.T*9)) if flap is None else flap
 with at(x,y,s,rot):
  for d in(-1,1):
   with at(0,0,d*f,0,1):
    lo=sm([(4,6,0),(60,6),(98,44),(84,98),(44,104),(16,58)]);fill(lo,mixc(c,'C8562E',.45),a);fill(ov(66,66,15,17),'3A1E2C',a);fill(ov(66,66,7,8),'FFF0C0',a)
    up=sm([(3,0,0),(40,-70),(104,-124),(152,-118),(146,-50),(100,2),(40,14)]);vol(up,c,12,9,.4,.6) if a>=1 else fill(up,c,a)
    line(sm([(104,-124),(152,-118),(146,-50),(100,2)],False),'4A2430',9,a*.9);fill(ov(108,-76,15),'4A2430',a);fill(ov(110,-78,6),'FFF0C0',a)
    for q in((60,-72),(96,-104),(126,-40)):line([(6,-2),q],'B4662E',3,a*.6)
  fill(sm([(0,-34),(7,-8),(6,36),(0,62),(-6,36),(-7,-8)]),'2C1626',a);line(sm([(0,-32),(-12,-58),(-26,-70)],False),'2C1626',2.6,a);line(sm([(0,-32),(12,-58),(26,-70)],False),'2C1626',2.6,a)
def seal(x,y,s=1):
 with at(x,y,s):
  p=sm([(62*(1+.07*sin(k*2.7))*cos(k*pi/8),62*(1+.07*sin(k*2.7))*sin(k*pi/8)) for k in range(16)]);shadow(5,9,64,60,.45,7);vol(p,'E5A02E',11,8,.55,.8);vol(ov(0,0,46),'D68F22',-7,5,.5,.5);moth(0,2,.3,0,'FFD06A',1)
def envelope(x,y,s=1,rot=0,c='F3E6C8',sealed=1,name=''):
 with at(x,y,s,rot):
  shadow(14,22,290,190,.5,22);vol(rr(-280,-185,560,370,7),c,16,14,.3);fill(pl([(-280,185),(-20,-6),(20,-6),(280,185)]),dk(c,.95),.8)
  fl=pl([(-280,-185),(280,-185),(16,36),(-16,36)]);q=sk.Path(fl);q.offset(4,12);
  with clip(rr(-280,-185,560,370,7)):fill(q,'2A1830',.35,9)
  vol(fl,mixc(c,'FFFFFF',.15),9,7,.25);
  if sealed:seal(0,26,1.12*sealed)
def sheetp(x,y,w,h,rot=0,c='FBF4E2',s=1):
 G.C.save();G.C.translate(x,y);G.C.rotate(rot);G.C.scale(s,s);shadow(10,16,w*.52,h*.52,.42,18);vol(rr(-w/2,-h/2,w,h,4),c,14,14,.22,.3)
def end():G.C.restore()
def scrawl(x,y,w,n,dy,c='2B3366',seed=1):
 q=rnd(seed)
 for i in range(n):
  X=x;pts=[]
  while X<x+w*(1 if i<n-1 else .5):pts.append((X,y+i*dy+q.uniform(-dy*.2,dy*.2)));X+=q.uniform(6,13)
  line(sm(pts,False),c,2.6,.8)
def vial(x,y,s=1,rot=0,lvl=1.,cap=1):
 with at(x,y,s,rot):
  fill(rr(-34,-72,68,154,21),'D6E8F6',.42);fill(rr(-27,12-26*lvl,54,30+34*lvl,14),'A9B4F0',.75);vol(rr(-22,-94,44,28,5),'DCEBF8',6,5);(vol(rr(-29,-122,58,34,7),'2A2438',7,5) if cap else (vol(rr(-28,-106,56,18,7),'E6F1FB',5,4),line(rr(-28,-106,56,18,7),'F4FBFF',3,.8)));box(-22,-54,9,104,'FFFFFF',4,.75);line(rr(-34,-72,68,154,21),'F4FBFF',4,.75);box(-26,-22,52,40,'F4ECD8',3,.85)
def nut(x,y,s=1,rot=0):
 with at(x,y,s,rot):shadow(6,40,58,18,.4,8);p=sm([(-58,8),(-40,-34),(2,-50),(44,-32),(60,10),(38,44),(-6,50),(-44,40)]);vol(p,'8E3A26',18,12,.6,.5);
 with at(x,y,s,rot):fill(sm([(-40,28),(0,14),(42,26),(34,44),(-6,50),(-38,42)]),'E3B98C',.95,1.5);oval(-20,-22,17,8,'FFD9B4',.75,3);[line(sm([(-46+k*8,10-k*3),(0,-16-k*9),(46-k*6,4-k*3)],False),'5E2018',2,.4) for k in range(4)]
def glass(x,y,s=1,wine_='B8324A',lvl=1.,powder=0):
 with at(x,y,s):
  oval(0,312,92,15,'E8EEFF',.35);line(ov(0,312,92,15),'F4F8FF',4,.8);vol(rr(-6,150,12,162,5),'DDE6FA',3,3,.3)
  bowl=sm([(-88,-120,0),(-98,-10),(-70,100),(0,152),(70,100),(98,-10),(88,-120,0)]);fill(bowl,'DCE8FF',.16)
  with clip(bowl):
   Y=-20+120*(1-lvl);w=94;fill(pl([(-w-20,Y),(w+20,Y),(w+20,200),(-w-20,200)]),wine_,.88);oval(40,70,50,80,dk(wine_,.4),.5,18);oval(0,Y,w,12,mixc(wine_,'FFB0A0',.45))
   if powder:
    for k in range(14):q=(powder*1.5-k*.05);(0<q<1.2) and oval(-30+k*5+8*sin(k*9),Y+q*110,5*(1-q*.6),5*(1-q*.6),'F4F0FF',.8*(1-q/1.2),1)
  line(sm([(-88,-120),(-98,-10),(-70,100),(0,152),(70,100),(98,-10),(88,-120)],False),'F6FAFF',4.5,.85);line(ov(0,-120,88,13),'FFFFFF',3.5,.9);line(sm([(-74,-86),(-80,0),(-58,76)],False),'FFFFFF',8,.6,2)
def glove(x,y,s=1,rot=0,c='D2384C'):
 with at(x,y,s,rot):
  shadow(8,20,90,90,.3,14);vol(rr(-58,40,116,104,18),'F2EADA',12,9);box(-58,84,116,16,c,3);p=join(sm([(-78,30),(-92,-50),(-52,-118),(30,-122),(84,-70),(84,10),(52,56),(-46,60)]),ov(-70,-6,38,58));vol(p,c,30,22,.55,.6);line(sm([(-44,-52),(-36,10),(-50,48)],False),dk(c,.55),6,.8,1.5);oval(18,-88,36,12,'FFD9D0',.5,5);line(sm([(-10,30),(30,36),(68,20)],False),dk(c,.6),4,.6)
def suitcase(x,y,s=1):
 with at(x,y,s):
  shadow(10,4,290,26,.5,14);line(sm([(-66,-292),(-60,-350),(60,-350),(66,-292)],False),'5E3626',22);vol(rr(-260,-300,520,300,24),'9A5638',28,20,.5);line(rr(-246,-286,492,272,18),'E0B07A',3,.5)
  for d in(-1,1):vol(rr(d*165-20,-304,40,306,5),'C98A54',7,5);vol(rr(d*165-26,-186,52,44,6),'E8C06A',6,5)
  for d in(-1,1):
   for q in(0,1):vol(rr(d*236-24,-300+q*250,48,50,10),'6B3A2A',7,5)
def plate(x,y,s=1,chives=0):
 with at(x,y,s):shadow(8,16,240,54,.45,14);vol(ov(0,0,238,56),'F4EEE6',10,9,.35);line(ov(0,-3,176,36),'C9BFC2',4,.7,1.5);[line(sm([(-60+k*17,-12+k%3*8),(-20+k*17,-16+k%3*7)],False),'3E8A52',7) for k in range(chives)]
def phone(x,y,s=1,rot=0,on=1,call=1):
 with at(x,y,s,rot):
  shadow(16,24,150,280,.5,24);vol(rr(-140,-270,280,540,38),'151832',12,9,.5,.5)
  if on:shade(-124,-250,248,500,'BFE0F4','6FA6D4');glow(0,0,420,'BFE4FF',.35)
  else:shade(-124,-250,248,500,'20264E','141836')
  if on and call:oval(0,-110,52,52,'F4FAFF');oval(0,-124,18,20,'7B93BE');fill(sm([(-34,-76,0),(-26,-98),(0,-102),(26,-98),(34,-76,0)]),'7B93BE');txt('Polizei',0,-14,42,'1C2A56','sansb');vol(ov(0,150,46),'2FA56A',9,7);p=sm([(-20,8,0),(-24,-14),(-8,-20),(-4,-6),(6,6),(20,4),(22,20),(4,24)]);p.offset(0,146);fill(p,'FFFFFF')
def report(x,y,s=1,rot=0):
 sheetp(x,y,560,740,rot,'F7F8F4',s);vol(rr(-232,-318,60,60,8),teal,6,5);box(-209,-310,14,44,'FFFFFF');box(-224,-295,44,14,'FFFFFF');txt('Arztbericht',34,-272,58,'1E2C54');lb(-226,-206,452,4,34);box(-226,-50,210,150,'DDE6E8',4);lb(20,-44,206,5,32);lb(-226,140,452,5,32);end()
def polaroid(x,y,s,rot,fn):
 sheetp(x,y,520,600,rot,'FBF7EC',s);
 with clip(pl([(-226,-266),(226,-266),(226,176),(-226,176)])):fn()
 line(rr(-226,-266,452,442,1),'BBB0A0',3,.6);end()
def idcard(x,y,s=1,rot=0,name=1):
 sheetp(x,y,1120,680,rot,'E3ECEA',s);shade(-560,-340,1120,128,'2A8F92','1B6F7A');txt('PERSONALAUSWEIS' if name else 'UNIVERSITY OF CAMBRIDGE',0,-256,52,white,'sansb')
 with photo(),clip(pl([(-500,-170),(-190,-170),(-190,230),(-500,230)])):shade(-500,-170,310,400,'C2DCE4','8FB3C4');fig('hans',-345,-30,.56,0,-.1,0,eyes=1.)
def idend():end()
def paperpress(x,y,s=1,rot=0):
 sheetp(x,y,1300,1500,rot,'F3EAD6',s);txt('DIE SCHMETTERLINGE',0,-590,92,'1C1830');line([(-590,-548),(590,-548)],'1C1830',6);line([(-590,-536),(590,-536)],'1C1830',2);lb(-590,-506,1180,2,30,'5B5264')
def chair(x,y,s=1,c='5E3A34'):
 with at(x,y,s):
  for d in(-1,1):vol(rr(d*90-11,-260,22,420,6),c,6,5)
  for k in range(3):vol(rr(-90,-240+k*62,180,26,8),c,6,5)
  vol(rr(-112,0,224,30,8),dk(c,1.2),7,5)
def tieprop(x,y,s,rot):
 with at(x,y,s,rot):
  p=pl([(-34,-40),(34,-40),(26,40),(86,640),(0,730),(-86,640),(-26,40)]);shadow(20,360,90,380,.4,20);vol(p,'2A5296',18,12)
  with clip(p):[line([(-140,40+k*92),(140,-50+k*92)],gold,24) for k in range(10)]
