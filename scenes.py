# Shared helpers and the older shots of Der Club V8 (a1.py to a5.py hold the new ones). Shot numbers and times are the same as in V5, so voice, music and sounds still fit.
from sets import *
S={}
def shot(*n):
 def d(f):
  for k in n:S[k]=f
  return f
 return d
def F(*a,d=1,**k):
 with layer(d):return fig(*a,**k)
def A(f,*a,**k):
 with layer(1):f.arm(*a,**k)
def L1(d=1):return layer(d)
def cap(s,a=1.,y=150,x=960,size=62):
 w=len(s)*size*.53+110
 with alpha(a):fill(rr(x-w/2,y-size*1.12,w,size*1.62,size*.5),'0E1130',.82,1);txt(s,x,y,size,white,'sansb')
def box_arm(f,side,x,y,c='D2384C'):
 # an arm with a boxing glove; x,y = wrist
 A(f,side,x,y,'none',item=lambda:glove(46,0,1.12,90,c))
def dark(a,c='0B0C24'):box(-100,-100,2200,1300,c,0,a)
def fig_at_table(y=820,c='7E4B3E',cloth=0):table(y,c,cloth)

# ---------- 0 intro ----------
@shot(0)
def s0():
 T=G.T
 if T<3:
  G.t=T/3;cam(1.5,1.12,(0,0),(20,0));desk('4A2C2C',960,200);k=sec(.55,1.02)
  with L1():
   envelope(960,560,1.5,-3,sealed=0)
   with at(960,560,1.5,-3):
    if T>.95:
     sp=ease((T-.95)/.25);vol(ov(0,26,62*sp+1,54*sp+1),'D9912A',10,8,.5,.8)
    if T>2.05:seal(0,26,1.12);glow(0,26,220,gold,.7*(1-sec(2.05,2.7)))
   if .45<T<1:oval(960,lerp(-60,590,k*k),13,22,'E5A02E');oval(956,lerp(-60,590,k*k)-6,4,7,'FFE6A8')
   sy=lerp(-760,508,sec(1.15,2.03))-lerp(0,1250,sec(2.2,2.95))
   with at(962,sy):vol(rr(-46,-470,92,330,40),'7A4326',22,16);vol(ov(0,-470,80,66),'8C5030',22,16);vol(rr(-78,-150,156,110,14),'C8963F',20,14);vol(rr(-92,-52,184,54,10),'E2B25C',14,10)
  sprk(40);dark(1-sec(0,.5));return
 if T<6.15:
  G.t=(T-3)/3.15;cam(1,1.22,(-30,10),(0,-10));cambridge();a=1
  F('hans',870,560,.36,only='back',scarf=True,legs=True)
  with L1(1.05):streetlamp(330,1020,1.6);streetlamp(1640,1000,1.4)
  f=ease((T-4.4)/1.72)
  if T>4.4:
   x=lerp(1150,960,f)+260*sin(f*5);y=lerp(620,540,f)-170*sin(pi*f);moth(x,y,lerp(.12,9,f**3),26*sin(T*3.2))
  dark(1-sec(3,3.4) if G.s<3.4 else 0);box(-100,-100,2200,1300,gold,0,ease((T-5.8)/.35));return
 q=T-6.15;G.t=q/4.85;cam(1,1.08);mood((-.7,-.8),'FFD38A','0E1238');nightsky((1560,230))
 with layer(.4):
  for k in range(8):X=-140+k*270;box(X,760+30*(k%3),256,500,'161C50');fill(pl([(X-10,764+30*(k%3)),(X+128,690+30*(k%3)),(X+266,764+30*(k%3))]),'11163F');[box(X+30+j*52,800+30*(k%3),20,34,'FFC870',6,.8*((j+k)%3==0)) for j in range(4)]
  tower(140,560,130,700,'2A3470')
 h=ease(q/.18);sc=lerp(1.4,1,h);jx=7*sin(q*90)*(1-ease((q-.1)/.3))
 glow(960,470,900,'5A62C8',.35)
 with at(960+jx,560,sc):txt('Der Club',0,0,250,white,'serif',h,sh=.5)
 txt('von Takis Würger',960,720,76,gold,'serifi',ease((q-1.6)/.7),sh=.4)
 txt('Mit Ende  ·  Sexualisierte Gewalt, Tötung und Suizid',960,990,38,'EFE4D2','sans',ease((q-1.5)/.6),sh=.7)
 txt('PLOTFALTER',110,118,40,aqua,'sansb',ease((q-.4)/.8),left=True)
 g=ease((q-.3)/2.9);moth(lerp(1900,1600,g)+70*sin(q*2.3)*(1-g),lerp(860,430,g)+50*sin(q*3.1)*(1-g),lerp(.8,.62,g),22*(1-g)+14,flap=None if g<.98 else .55+.4*sin(q*2)**2)
 sprk(50,'C9CCFF',.4);box(-100,-100,2200,1300,'FFF6E0',0,.9*(1-ease(q/.28)));dark(ease((q-4.3)/.5))

# ---------- 1-6 birthday ----------
@shot(1)
def s1():
 cam(1.12,1.04,(-150,-60),(-40,30));garden();p=e(.02,.95);st=sin(p*5*pi);y=170+330*p
 with L1(.95):
  f=fig('boy',335+20*p,y,.5,tilt=4*st,only='back',legs=False,walk=0)
  for d in(-1,1):
   q=limb([(335+d*34,y+390),(335+d*(74+12*st*d),y+500+26*st*d),(335+d*30,y+590+30*st*d)],[34,27,20]);vol(q,'2F5C8C',14,10);vol(ov(335+d*24,y+604+30*st*d,38,20),'E9E4DA',8,6)
  f.arm('L',210,y-60+46*st,'flat',-70);f.arm('R',470,y-60-46*st,'flat',-110)
 canopy();sprk(30)
@shot(2)
def s2():
 cam(1,1.08,(0,30));garden();f=F('boy',1000,400-10*sin(G.t*pi),.86,0,1.3,3*sin(G.T*2),hide='LR',brow=.4)
 A(f,'L',890,835,'fist',40);A(f,'R',1105,835,'fist',140);canopy(5,24,20);sprk(30)
@shot(3)
def s3():
 cam(1.05,1.16);garden(1);F('boy',1010,520,1.05,turn(.5,-1,1),.8,3,talk=0);canopy(8,18,120,0,1.2);canopy(9,16,1120,3,1.4);sprk(24)
@shot(4)
def s4():
 cam(1.1,1.0,(60,-20));p=e(.1,.95);garden()
 with alpha(p):dusk()
 with alpha(p):still('g_trunk',.95,lambda:None)
 with L1(.95):
  l=limb([(-400,670),(700,600),(1300,560),(1800,440)],[66,50,38,18]);vol(l,mixc('63403C','3A2440',p),20,15)
  f=fig('boy',800,330,.6,1,.7*(1-p)+.1,2,legs=False,hide='LR')
  for d in(-1,1):q=limb([(800+d*36,650),(806+d*46,740),(800+d*48,850+8*sin(G.T*2+d))],[42,34,23]);vol(q,'2F5C8C',14,10);vol(ov(814+d*48,868+8*sin(G.T*2+d),40,20),'E9E4DA',8,6)
  f.arm('L',690,618,'rest',90);f.arm('R',905,612,'rest',90)
 canopy(3,24,10);canopy(12,12,1130,4,1.4);box(0,0,1920,1080,'2A1A50',0,.18*p)
@shot(5)
def s5():
 cam(1,1.07,(0,20));dusk();m=F('mother',1300,280,.80,-2,.15,5,hide='L');f=F('boy',760,560,.72,2,.1,-8,talk=1,hide='R');A(f,'R',930,880,'rest');A(m,'L',980,712,'flat',168);sprk(20,'FFC890')
@shot(6)
def s6():
 cam(1,1.14,(-30,30));dusk()
 with L1(.8):
  line(sm([(300,250),(700,372),(1100,330),(1560,430)],False),'2A2348',5)
  for k in range(17):
   u=(k+.5)/17;x=300+1260*u;y=250+190*u+90*sin(u*pi)*(1-u*.4)+6*sin(G.T*2+k);fill(pl([(x-22,y),(x+22,y+4),(x+2+4*sin(G.T*3+k),y+48)]),[red,gold,aqua,'B79BFF'][k%4])
  for x in(560,760,960,1160,1360):chair(x,770,.9)
  shadow(960,980,560,40,.4);shade(480,760,960,30,'FFF3DC','E6CDB8');shade(480,790,960,130,'EBD6C4','9A7C90');[line(sm([(500+k*78,792),(496+k*78,918)],False),'B79AA2',8,.4,4) for k in range(12)]
  vol(rr(850,664,220,96,14),'F6E3E4',16,12);vol(rr(850,664,220,30,12),'E77E8C',8,6)
  for k in range(8):vol(rr(872+k*25,630,8,36,3),[gold,aqua][k%2],3,2);line(sm([(876+k*25,626),(880+k*25+5*sin(G.T+k),606-6),(874+k*25,590)],False),'D8D0E8',3,.35,2)
  for x in(590,700,1180,1300):vol(rr(x,712,38,50,5),[red,aqua,gold,'B79BFF'][x%4],7,5)
 with L1(1.3):fig('boy',430,650,.95,tilt=-3,only='back',legs=False)
 dark(.25*e(.7,1));dark(e(.93,1))
# ---------- 7-10 Cambridge ----------
@shot(7)
def s7():
 cam(1,1.12,(20,-10),(0,-10));cambridge();dark(1-sec(0,.4))
 F('hans',860+40*G.t,590-20*G.t,.34,only='back',scarf=True,legs=True,walk=G.T*4.6)
 with L1(1.08):streetlamp(300,1040,1.7);streetlamp(1660,1010,1.45)
@shot(8)
def s8():
 cam(1.02,1.08);club();p=e(0,.5);f=F('billy',560-40*(1-p),330,.72,1,1.2,4,talk=.8,hide='R');g=F('josh',1370+40*(1-p),320,.74,-1,1.1,-4,hide='L');A(f,'R',860,600,'none');A(g,'L',1070,596,'none')
 F('hans',960,380+30*(1-p),.76,0,.9,2*sin(G.T*3),scarf=True)
@shot(9)
def s9():
 cam(1,1.1);cambridge(0);F('hans',930,470,1.12,1,-.1,-3*e(.2,.8),scarf=True,brow=-.4,look=0);moth(lerp(1950,1350,e(0,.9)),330+70*sin(G.T*2.4),.62,-20+12*sin(G.T*3));sprk(24,'C9CCFF',.4)
@shot(10)
def s10():
 cam(1.05,1.16,(30,-10));mood((.9,-.2),'FFCB7C','0B0E30',.6);still('c_sky',.1,nightsky)
 def wall():
  shade(-200,-60,2320,1400,'2C3670','121741');q=rnd(4)
  for k in range(260):box(q.uniform(-200,2060),q.uniform(-60,1240),q.uniform(40,90),13,q.choice(['36427F','232B62']),2,.5)
  vol(rr(640,120,1010,740,10),'4C588E',14,10);shade(670,150,950,680,'FFE2A0','E8944E')
 still('spywall',.8,wall)
 with L1(.8),clip(rr(670,150,950,680)):
  for k,(x,h) in enumerate(((800,20),(985,0),(1160,24),(1335,-6),(1500,16))):
   b=5*sin(G.T*1.6+k*2);c='4A2436';oval(x,440+h+b,58,72,c,1,1.5);fill(sm([(x-126,1000,0),(x-122,660+h+b),(x-70,560+h+b),(x,528+h+b),(x+70,560+h+b),(x+122,660+h+b),(x+126,1000,0)]),c,1,1.5)
   u=e(.2,.5);line(sm([(x+90,640+h),(x+120,600+h-60*u),(x+70,470+h-90*u)],False),c,34);oval(x+70,410+h-90*u,22,30,'7A2C3E',.9)
  [box(670+k*316,150,12,680,'2A2450') for k in(1,2)];box(670,470,950,10,'2A2450')
 with L1(.8):glow(1140,500,900,'FFB868',.3)
 F('hans',360,420,1.0,2,-.2,0,scarf=True)
# ---------- 11-14 the road ----------
@shot(11)
def s11():
 cam(1.04,1.0);road();x=lerp(-420,1120,e(0,1))
 with L1(.8):[box((k*230-G.T*160)%2500-240,800,130,10,'E6DDB8',4,.7) for k in range(11)]
 with L1():car(x,740,.95)
@shot(12)
def s12():
 cam(1,1.05);mood((.9,-.5),'C6D0FF','0A0C2A',.6)
 def inn():shade(-200,-200,2320,1450,'3A3E6A','15172F')
 still('seat',1,inn)
 with L1(),clip(rr(170,60,1580,560,90)):
  shade(100,0,1750,700,'121848','3E4888');[fill(pl([((k*230-G.T*420)%2400-260,640),((k*230-G.T*420)%2400-190,360+60*sin(k)),((k*230-G.T*420)%2400-120,640)]),'0D1236',1,4) for k in range(11)]
  for k in range(3):x=(k*900-G.T*700)%2700-300;glow(x,250,260,'FFD9A0',.8)
 with L1():
  vol(rr(-150,600,2220,620,70),'4A4F82',40,30);[line(sm([(k*300-100,640),(k*300-116,1100)],False),'2E3160',10,.7,4) for k in range(8)]
 f=F('hans',1240,360,.84,-1,.35,2*sin(G.T*5)*.5,hide='LR',legs=False);A(f,'R',1330,940,'rest',160);A(f,'L',1010,850,'flat',150)
 with L1():fill(limb([(1500,470),(1100,1060)],[24,24]),'12142E',.95);glove(720,840,1.35,-14);glove(890,880,1.25,12);glow((G.T*700)%2700-300,300,500,'FFD9A0',.25)
@shot(13)
def s13():
 cam(1,1.08,(30,-20));road();hz=((G.T-51.6)*1.7)%1<.55
 with L1():car(1420,740,.95,hazard=hz)
 p=e(0,.5);x=lerp(1120,620,p);w=.5+.5*sin(G.T*9)
 with L1():
  if p<.98:fig('father',x,560,.24,-2,-.2,walk=G.T*7,legs=True,L=(x-66,690,'fist'))
  else:fig('father',x,560,.24,-2,-.3,legs=True,L=(x-90,560-50*w,'open',-110),R=(x+64,520+30*w,'open',-60))
  with at(lerp(x-70,470,e(.45,.55)),lerp(720,850,e(.42,.55)),.9):vol(pl([(-46,0),(46,0),(0,-80)]),'E8404F',5,4);fill(pl([(-24,-13),(24,-13),(0,-54)]),'1A1E44')
 g=e(.6,1);glow(-60,720,200+700*g,'FFF4D0',.3+.6*g)
@shot(14)
def s14():
 cam(1.05,1.12);road();hz=((G.T-51.6)*1.7)%1<.55;f=e(0,.15)*(1-e(.36,.75))
 with L1():
  car(1420,740,.95,hazard=hz)
  if G.t<.2:
   fig('father',620,560,.24,-2,-.4,legs=True,L=(530,520,'open',-110));glow(-20,720,1000,'FFF4D0',.9)
   with at(470,850,.9):vol(pl([(-46,0),(46,0),(0,-80)]),'E8404F',5,4);fill(pl([(-24,-13),(24,-13),(0,-54)]),'1A1E44')
  else:
   with at(560,880,.9,82):vol(pl([(-46,0),(46,0),(0,-80)]),'E8404F',5,4);fill(pl([(-24,-13),(24,-13),(0,-54)]),'1A1E44')
 box(-100,-100,2200,1300,'FFF8E8',0,f);dark(.45*e(.75,1));dark(e(.93,1))
# ---------- 15-20 the mother, the house ----------
def bee(x,y,s=1):
 with at(x,y,s,12*sin(G.T*8)):
  for d in(-1,1):oval(d*7-2,-17,10,17*(.6+.4*abs(sin(G.T*50))),'F2F6FF',.7,1)
  vol(ov(0,0,24,15),'F0B23A',5,4);[line([(k*10-5,-13),(k*10-5,13)],'2A1A20',5) for k in(-1,0,1)];oval(22,-1,9,9,'2A1A20')
@shot(15)
def s15():
 cam(1,1.12,(0,20));mood((.6,-.8),'FFF0C4','3A3A5E',.42);dark(1-sec(0,.4))
 def wall():
  shade(-200,-200,2320,1450,'E9DDC4','A8968E');
  def v(x,y,w,h):
   shade(x,y,w,h,'8FCBDC','FFE9BC');[bush(x+k*150,y+h-150+20*sin(k*3),110,80,['2F7F6B','3B8F6D'][k%2],k) for k in range(7)];shade(x,y+h-110,w,110,'5FAE74','2F7A60')
   for k in range(26):line(sm([(x+w*.36+k*8,y+h),(x+w*.36+k*8+6*sin(k),y+h-90-20*sin(k*2))],False),'2F8A52',4);(k%3==0) and oval(x+w*.36+k*8+6*sin(k),y+h-96-20*sin(k*2),11,10,'B79BE8')
  window(560,110,800,560,view=v,cols=2,rows=1);curtain(470,40,130,720,'D98A78');curtain(1320,40,130,720,'D98A78')
  shade(-200,790,2320,500,'B98A66','6E4A44');shade(-200,780,2320,14,'E0B890','B98A66');frame(1560,220,190,230,inner='C2D2C6')
 still('kitchen',.6,wall)
 with L1(.9):chair(960,800,1.75,'8A5A44')
 table(830,'B07A56')
 with L1():plate(960,940,1.1)
 beam([(600,140),(1340,140),(1700,1100),(300,1100)],'FFF0C0',.16,50);sprk(40,'FFF4D8',.6)
 with L1(.7):bee(lerp(300,900,G.t)+0,420+40*sin(G.T*3),.9)
@shot(16)
def s16():
 cam(1,1.12,(-20,20));garden(0)
 with L1(1.05):
  q=rnd(5)
  for k in range(64):
   x=560+k*13+q.uniform(-8,8);h=q.uniform(330,640);w=14*sin(G.T*1.5+k*.35);line(sm([(x,1150),(x+w*.4,1150-h*.55),(x+w,1150-h)],False),q.choice(['2F8A52','3FA05E','23734A','62B56C']),q.uniform(6,11))
   if k%5==0:
    with at(x+w,1150-h):vol(ov(0,0,28,25),'B08AE0',9,7);[line([(0,0),(26*cos(a),24*sin(a))],'D8BEF6',2.4,.7) for a in np.arange(0,6.3,.7)]
 with L1(1.1):
  a=e(.45,.9);vol(rr(1440,880,230,120,40),'B98048',20,14);[line(sm([(1440,910+k*26),(1555,920+k*26),(1670,910+k*26)],False),'7E5230',5,.6) for k in range(3)];line(sm([(1450,890),(1555,760),(1660,890)],False),'9A6838',14)
 bee(lerp(420,1180,e(0,.7)),520+90*sin(G.T*2.6)-60*G.t,1.7);canopy(6,8,1160,6,1.5);sprk(30);dark(.5*e(.75,1),'1A1B45')
def dining(p=0):
 cozy('3A3C66',0,1,'d')
@shot(17)
def s17():
 cam(1,1.06);dining();[None for _ in ()]
 with L1(.9):chair(430,900,1.9);chair(1500,900,1.9)
 f=F('hans',960,360,.76,0,-.6,4*e(.2,.8),hide='LR',brow=-.5);table(830)
 with L1():plate(960,950,1.15,9);A(f,'L',700,960,'rest',60);A(f,'R',1220,960,'rest',120);glove(lerp(200,430,e(.45,.75)),950,1.15,-20)
 with L1():lampglow(960,40,700,'FFCB86',.35)
@shot(18)
def s18():
 cam(1.0,1.14);dining();f=F('hans',960,470,1.08,0,-.9,7*e(0,.6),brow=-.8,eyes=1-.9*e(.55,.7),hide='LR')
 dark(.18)
@shot(19)
def s19():
 cam(1.02,1.08);cozy('3E3F6E',1);p=G.t;f=F('hans',720,360,.78,1,.25-.7*e(.7,1),0,scarf=True)
 with L1():suitcase(1250,1010,1.05)
 with L1(.5):glow(lerp(1500,500,e(.1,.6)),330,420,'FFF0C0',.7*sin(pi*sat(e(.1,.6))))
@shot(20)
def s20():
 cam(1,1.08);dusk(0)
 with L1(.7):
  k=int(G.t*4.4);house(960,430,2.0,'B9A6B8','5E3A5E',lit=0)
  for q,(X,) in enumerate(((-140,),(-30,),(84,))):
   if q>=k:shade(960+X*2,550,116,148,'FFE2A0','FFB45A');glow(960+X*2+58,620,190,'FFC46A',.5)
  shadow(1500,965,160,18,.4);vol(rr(1490,700,20,270,3),'E9DCC4',5,4)
  with at(1500,740,1,-4*back(e(.05,.3))):vol(rr(-170,-70,340,140,8),'FBF3E0',12,9);txt('VERKAUFT',0,22,56,'C93C4C','sansb')
# ---------- 21-26 boarding school ----------
def set21():
 mood((-.7,-.8),'FFE9C4','28345E',.48)
 def far():
  shade(-200,-200,2320,1000,'A9BFD6','F6E3C8');[cloud(200+k*430,150+60*(k%2),1.6,'FFFFFF',.8) for k in range(5)]
  for c,b,sd in(('9AB0C2',470,1),('6F93A0',560,3)):fill(sm([(-200,b+90,0)]+[(-200+k*230,b+70*sin(k*1.7+sd)) for k in range(1,10)]+[(2120,b+40,0),(2120,900,0),(-200,900,0)]),c,1,2)
 def mid():
  shade(560,380,980,470,'D9C2A0','9C8272');vol(pl([(520,384),(620,250),(1480,250),(1580,384)]),'7A4A4A',24,18)
  for r in range(2):
   for k in range(9):p=join(rr(610+k*104,450+r*190,48,96),ov(634+k*104,450+r*190,24,26));vol(p,'4A5676',-7,5,.5,.4)
  shade(960,130,180,720,'E2CCAA','A08672');vol(pl([(936,134),(1050,-60),(1164,134)]),'6A4046',20,14);vol(ov(1050,220,46),'F6EEDC',7,5);line([(1050,220),(1050,190)],ink,6);line([(1050,220),(1072,228)],ink,5);box(1046,-120,8,64,'4A3038');box(1030,-100,40,8,'4A3038')
  p=join(rr(1000,700,100,150),ov(1050,700,50,52));fill(p,'4A2E34');[bush(420+k*170,840,100,52,'3E7A62',k) for k in range(8) if k not in(3,4)]
 def gr():shade(-200,845,2320,420,'7FA67A','3A6A5C');fill(sm([(1010,846,0),(1090,846,0),(1040,960),(1300,1260,0),(520,1260,0),(880,980)]),'E3CDA6',.95,2);dabs(120,-160,870,2080,1240,['9CC08A','4F8468'],(14,50),(3,5),.4,4)
 still('sfar',.12,far);still('smid',.4,mid);still('sgr',.75,gr)
@shot(22)
def s22():
 cam(1.02,1.07,(20,-20));club('school');F('hans',1330,410,.74,-1,-.5,5,eyes=1);f=F('gerald',640+40*e(0,.5),310,.78,2,.8,4,talk=.8,R=(960,640,'open',-20))
@shot(23)
def s23():
 cam(1.18,1.02,(0,0),(-60,20));cellar();f=F('gerald',640,300,.74,2,.6,0);F('hans',1270,370,.70,-2,-.2,0);sprk(40)
def cushion(x,y,s=1,rot=0):
 with at(x,y,s,rot):
  p=sm([(-120,-150,0),(0,-136),(120,-150,0),(108,0),(120,150,0),(0,138),(-120,150,0),(-108,0)]);shadow(10,16,120,150,.35,16);vol(p,'E0A85A',30,22,.5,.5);folds([[(-90,-110),(-40,-40),(-10,0)],[(90,110),(40,40),(10,0)]],'E0A85A',.4,8);vol(ov(0,0,13),'A86A34',4,3)
@shot(24,25)
def s24():
 cam(1.02,1.08);cellar();n=G.shot==25;ph=(G.s-.15)/.62;k=int(ph) if n else -1;p=sin(pi*sat((ph%1)*1.7))**2 if n and ph>0 else 0;side=k%2
 up=1 if n else e(0,.55);y=lerp(860,560,up)
 g=F('gerald',1290+16*p,310,.78,-1,.9,2*p,hide='LR',talk=.6)
 for q,(sd,x) in enumerate((('L',1080),('R',1500))):
  hit=p if side==q else 0;A(g,sd,x+40*hit,y+70,'hold',-90)
  with L1():cushion(x+40*hit,y-30,.92,(-6 if q==0 else 6)+8*hit)
 h=F('hans',560+90*p,400,.76,2,-.1+.5*(n),0,hide='LR',lean=5*p)
 for q,sd in enumerate('RL'):
  a=p if side==q else 0;x=lerp(740-40*q+90*p,1010,a);yy=lerp(640,590,a) if n else 800+q*30;A(h,sd,x,yy,'fist',flip='+')
 sprk(30)
@shot(26)
def s26():
 cam(1,1.12);cellar();F('hans',960,470,1.1,1,.55*e(.1,.6),-3*e(.1,.6),talk=e(.25,.4));sprk(40)
# ---------- 27-36 Alex' offer ----------
def alexhans(lh=1,am=0,hm=0,talk=0,al=None,hr=None,y=820):
 office();a=F('alex',600,330,.74,2,am,2,hide='LR',talk=talk);h=F('hans',1330,350,.72,-2,hm,0,hide='LR',scarf=lh==2);table(y)
 with L1():lamp(250,700,1.0);refl(260,930,340)
 A(a,'L',500,950,'flat',12)
 A(a,'R',*(al or (760,950,'flat',10)));A(h,'L',1180,950,'flat',172);A(h,'R',1470,950,'rest',165);
 with L1():lampglow(250,720,640)
 return a,h
@shot(27)
def s27():
 cam(1.14,1.02,(60,-10));office();F('alex',900,380,.66,only='back',legs=False)
 table(830)
 with L1():lamp(330,690,1.1);lampglow(330,710,760);sheetp(1180,960,300,150,-8);lb(-110,-40,220,4,24);end()
 F('hans',1640,300,.9,only='back',d=1.25,legs=False)
@shot(28)
def s28():cam(1.02,1.07);alexhans(talk=1,am=.2)
@shot(29)
def s29():
 cam(1.02,1.08);p=e(.1,.6);x=lerp(700,1010,p);alexhans(talk=.8,am=.3,al=(x-190,950,'flat',4))
 with L1():sheetp(x,960,330,165,-4);txt('Stipendium',0,-18,44,ink);lb(-120,8,240,3,22);end()
@shot(30)
def s30():
 cam(1.0,1.1);desk('4E3240',400,200)
 with L1():
  sheetp(690,540,760,520,-5,'F6ECD6')
  with clip(pl([(-350,-230),(350,-230),(350,230),(-350,230)])):
   shade(-350,-230,700,460,'8FB2CC','E9D3B0');shade(-270,-60,540,250,'EFE2C8','B29C88');fill(pl([(-300,-60),(0,-180),(300,-60)]),'E6D6BA');fill(pl([(-220,-74),(0,-158),(220,-74)]),'C8B498');[vol(rr(-230+k*130,-50,44,232,4),'FBF1DC',8,6) for k in range(4)];box(-46,50,60,140,'4A2C34');box(-310,186,620,50,'9C8A80')
   txt('PITT CLUB',0,-94,38,'5A3A3A','serif')
  end()
  for k,w in enumerate(('club1','club2','josh')):
   a=e(.15+k*.16,.32+k*.16)
   if a>0:
    sheetp(1220+k*170,lerp(1300,420+k*150,a),250,300,6-k*9)
    with clip(pl([(-108,-132),(108,-132),(108,84),(-108,84)])):shade(-108,-132,216,216,'5C6C94','2E3860');fig(w,0,-30,.40,0,.2)
    lb(-70,110,140,1,18);end()
 dark(0)
@shot(31)
def s31():
 cam(1,1.1);mood((-.4,-.8),'BFC8FF','0C1034',.55);still('c_sky',.1,nightsky);still('spire',.3,lambda:spires(-100,420,2100,860,0))
 with L1():
  for X in(620,1300):vol(rr(X-14,-200,28,1450,4),'3A2638',8,6)
  vol(rr(-200,300,2320,24,4),'3A2638',7,5);vol(rr(-200,860,2320,54,6),'5A3846',14,10);curtain(-160,-100,330,1100,'6B3448');curtain(1750,-100,330,1100,'6B3448')
 p=e(0,.7);moth(lerp(1500,960,p)+40*sin(G.T*2)*(1-p),lerp(200,600,p)+30*sin(G.T*3)*(1-p),1.15,-16*(1-p),flap=None if p<.97 else .6+.35*abs(sin(G.T*2.2)));glow(960,600,520,gold,.28*p)
@shot(32)
def s32():
 cam(1,1.12);office();f=F('alex',960,460,1.08,0,-.45,-3*e(.3,.8),eyes=1-.95*(e(.35,.45)-e(.6,.7)),brow=-.3)
 with L1():lampglow(260,720,900)
def hills(n='h'):
 mood((.7,-.8),'FFF0C4','244A62',.42)
 def far():
  shade(-200,-200,2320,1000,'8CC4DE','FFEFC8');glow(1480,230,560,'FFF6D0',.8);cloud(380,170,1.8,'FFFFFF');cloud(1040,240,1.3,'FFFFFF')
  for c,b,sd in(('A4C6C4',560,1),('7DB296',640,2.6)):fill(sm([(-200,b+60,0)]+[(-200+k*230,b+60*sin(k*1.3+sd)) for k in range(1,10)]+[(2120,b,0),(2120,1000,0),(-200,1000,0)]),c,1,2)
 def gr():
  shade(-200,740,2320,520,'6DB272','2B6A58');[bush(-80+k*250,742+14*sin(k*3),110,56,['3C8A66','2F7A60'][k%2],k) for k in range(9)];dabs(220,-160,770,2080,1240,['9CCB7E','3E8A62','C4DD8E'],(14,56),(3,6),.4,5)
  fill(sm([(1020,744,0),(1090,744,0),(1130,820),(1010,920),(1100,1040),(1500,1260,0),(500,1260,0),(720,1040),(840,900),(1000,820)]),'E8D6B0',.96,2)
 still('hfar',.12,far);still('hgr',.6,gr)
@shot(33)
def s33():
 cam(1,1.06,(-40,30));hills()
 f=F('hans',800+70*G.t,360,.72,2,-.3,4*sin(G.T*4)*.4,scarf=True,hide='R');A(f,'R',980+70*G.t,740,'hold',-30)
 with L1(),at(1010+70*G.t,730,1,-52):vol(rr(-120,-26,240,52,24),'FBF1DA',10,8);box(-16,-27,32,54,red)
 sprk(24)
@shot(34)
def s34():
 cam(1,1.08);hills();p=e(0,.85);sc=lerp(.25,1.25,p);x=lerp(1060,1010,p);y=lerp(752,840,p)
 with L1(.8),at(x,y,sc):
  shadow(0,150,330,30,.45);[vol(rr(d*220-46,40,92,120,20),'15162E',14,10) for d in(-1,1)];r_=sm([(-230,-60,0),(-186,-200),(0,-222),(186,-200),(230,-60,0)]);vol(r_,'C93C4C',20,14);fill(sm([(-190,-64,0),(-158,-176),(0,-192),(158,-176),(190,-64,0)]),'9CC4DC');
  with clip(sm([(-190,-64,0),(-158,-176),(0,-192),(158,-176),(190,-64,0)])):fig('alex',74,-104,.27,-1,.9)
  vol(sm([(-290,96,0),(-300,0),(-250,-62),(0,-76),(250,-62),(300,0),(290,96,0)]),'D6424F',24,18);box(-120,34,240,50,'F6EEDC',6);txt('CB·74',0,70,34,ink,'sansb');[vol(ov(d*226,0,40,34),'FFF6DA',8,6) for d in(-1,1)];vol(rr(-306,92,612,34,14),'B8BFD0',8,6)
 F('hans',330,330,.95,only='back',scarf=True,d=1.25,legs=False);sprk(20)
@shot(35)
def s35():
 n=sin(pi*sat(G.t*2.2-.2))+.6*sin(pi*sat(G.t*2.2-1.1));cam(1.02,1.08);hills();F('hans',960,450+16*n,1.08,1,.85*e(.2,.6),0,scarf=True)
@shot(36)
def s36():
 cam(1.0,1.05);hills();mood((.7,-.7),'FFF0C4','2A2A52',.5)
 def body():
  o=sk.Path().addRect(sk.Rect.MakeXYWH(-200,-200,2320,1450));o.addPath(sm([(330,640,0),(480,170),(620,90),(1500,90),(1600,170),(1640,640,0)]));o.setFillType(sk.PathFillType.kEvenOdd);fill(o,'D6424F');shade(-200,650,2320,600,'DA4754','7E2338');line(sm([(330,640,0),(480,170),(620,90),(1500,90),(1600,170),(1640,640,0)]),'2A1828',26);line([(-200,760),(2120,760)],'F28A8A',8,.6);vol(rr(1500,800,150,34,14),'E9E4EC',8,6)
 with L1():
  with clip(sm([(330,640,0),(480,170),(620,90),(1500,90),(1600,170),(1640,640,0)])):
   fill(rr(300,60,1400,640),'3A3A5E',.55);vol(rr(560,300,240,420,60),'4A2E40',20,14)
   f=fig('alex',860,330,.74,1,1.0*e(.1,.5),0,hide='LR',legs=False);line(ov(1240,640,150,170),'1A1428',24);f.arm('R',1130,560,'fist',-20);f.arm('L',1100,640,'fist',0)
 still('redcar',1,body);sprk(20)
# ---------- 37-47 billy, club night, hospital ----------
@shot(37)
def s37():
 cam(1,1.08);desk('3E3A54',500,200)
 with L1():
  idcard(960,560,1.05,-5+2*G.t,0);lb(-140,-120,420,1,30);n='Hans Stichler';txt(n,190,20,92,ink,'serif',e(.25,.5));line([(-130,52),(500,52)],'8FA2AE',3);lb(-130,110,560,3,40);idend()
@shot(38)
def s38():
 cam(1.02,1.07);ring();ropes();mat();b=abs(sin(G.T*5))*10;h=F('hansBox',700,340-b,.76,1,.8,0,hide='LR');box_arm(h,'L',640,700-b);f=F('billy',1290-60*(1-e(.1,.5)),320,.78,-1,1.3,-3,hide='L',talk=.7);box_arm(h,'R',900,690-b);A(f,'L',880,602,'flat',172)
@shot(39)
def s39():
 cam(1,1.08);club();[F(w,x,250,.46,a,.4,d=.75) for w,x,a in(('club1',250,1),('club3',1660,-1),('club4',1450,-1),('club2',480,1))]
 F('billy',760+40*G.t,350,.74,0,.6,2);F('hans',1180+30*G.t,340,.76,-1,.2-.4*e(.5,.9),0)
@shot(40)
def s40():
 # four hits, on the four sounds; only the push and the look away are shown
 cam(1.04,1.1);club();P=[sat(1-abs(G.s-t)/(.14 if G.s<t else .26))**.8 for t in(.42,1.02,1.92,2.72)];h=max(P);w=sum(sec(t,t+.3) for t in(.42,1.02,1.92,2.72))/4;sh=8*sin(G.T*70)*(h>.6)
 with at(sh,sh*.5):
  F('billy',820-70*h-90*w,360+120*w*w,.86,1,-.4*h-.8*w,-13*h-14*w,lean=-7*h-6*w,eyes=1-.95*h)
  f=F('club2',1500-80*h,300,.95,-2,-.9,0,hide='L',lean=-7*h,brow=-1);A(f,'L',lerp(1200,960,h),lerp(600,480,h)+60*w,'fist',flip='-')
 glow(850,450,420,'FFF2D8',.7*(h>.75));dark(e(.72,1)*.75)
@shot(41)
def s41():
 cam(1.02,1.08);club();p=e(0,.4);F('billy',430,560,.74,1,-.9,10,lean=6,eyes=.6);f=F('club2',1560+60*p,330,.86,-2,-.8,0);h=F('hans',lerp(700,930,p),330,.86,2,-.5,0,hide='LR',brow=-.8);A(h,'R',lerp(1100,1290,p),560,'open',-60);A(h,'L',650,760,'open',160)
@shot(42)
def s42():
 cam(1,1.12);hospital();b=8*abs(sin(G.T*4));f=F('hans',1040,330-b,.76,-1,-.4,0,hide='L');g=F('billy',760,410-b,.72,1,-.7,12,lean=8,eyes=.55,hide='R');A(f,'L',790,640,'flat',160);A(g,'R',1130,590,'hold',0)
def counter(c='9DBCC4'):
 mood((-.7,-.8),'FFFFFF','2A4A66',.4)
 def fn():shade(-200,-200,2320,1450,'C6DADC','83A6B2');dabs(300,-180,-180,2080,1230,['DCEAEA','A4C0C6'],(3,9),(2,5),.4,4);shade(-200,900,2320,22,'F2FAFA','9FBCC4')
 still('counter',.7,fn)
@shot(43)
def s43():
 cam(1,1.1);counter()
 with L1():
  vol(rr(330,140,640,800,18),'8A6248',20,14);sheetp(650,560,560,700,0,'FAFBF8');txt('Aufnahme',0,-262,56,'2A5870');[ (txt(a,-230,-168+k*96,34,'4A6070','sans',left=True),line([(-230,-140+k*96),(230,-140+k*96)],'A9BCC4',3)) for k,a in enumerate(('Name: Billy','Ausweis:','Adresse:','Datum:'))];end();vol(rr(560,120,180,70,14),'C9CED6',10,8)
  with at(610,440):fill(rr(0,-34,200,54,8),'F4C64A',.5*(.6+.4*sin(G.T*6)))
  txt('?',710,466,64,'D23C4C','sansb',e(.3,.5))
  reach('billy',2200,1150,1360,lerp(860,740,e(0,.3)),'open',1.5)
@shot(44)
def s44():
 cam(1.02,1.07);counter();p=back(e(.02,.6),.6);x=lerp(2300,960,p)
 with L1():
  idcard(x,520,.92,-4);txt('Hans',130,0,88,ink,'serif');lb(-130,60,560,3,44);idend()
  reach('hans',x+1350,1000,x+560,690,'flat',1.45)
@shot(45)
def s45():
 cam(1,1.12);hospital();q=e(.35,.5);F('hans',960,520,1.5,turn(.5,1,-1),-.35,0,scarf=True,eyes=1-.9*(sec(1.5,1.62)-sec(1.7,1.82)),brow=-.5)
@shot(46)
def s46():
 cam(1,1.08);counter()
 with L1():
  hr=('billy',2200,1150,1535,770,'hold',1.45);reach(*hr)
  idcard(880,500,1.0,-7+2*G.t);txt('Hans',130,0,88,ink,'serif');k=e(.25,.6);fill(rr(-150,-66,470*k,100,8),gold,.38);txt('Hans',130,0,88,ink,'serif');lb(-130,60,560,3,44);idend()
  reach(*hr,part='thumb')
@shot(47)
def s47():
 cam(1,1.1);hospital();F('billy',960,460,1.08,1,.5*e(.35,.75),-4*e(.3,.7),brow=.3)
# ---------- 48-59 charlotte, angus, club entry ----------
@shot(48)
def s48():
 cam(1.02,1.07);cozy('4A4470');c=F('charlotte',690,390,.74,2,.6,4,hide='LR',talk=.8);h=F('hans',1200,340,.76,-2,.4,-2)
 p=e(.1,.5)
 with L1():tieprop(lerp(960,1186,p),lerp(720,560,p),.44,lerp(-70,0,p))
 A(c,'R',lerp(960,1160,p),lerp(730,600,p),'pinch',-20);A(c,'L',lerp(880,1090,p),lerp(760,680,p),'pinch',-20)
@shot(49)
def s49():cam(1,1.08);cozy('4A4470');F('charlotte',880,440,1.0,1,.55,3*sin(G.T*1.4),talk=1,R=(1180,820,'open',-50))
@shot(50)
def s50():
 cam(.93,1.0);mood((-.7,-.8),'FFD493','191A42');still('photowall',.6,lambda:(shade(-200,-200,2320,1450,'6A4A5E','2E1E38'),[line([(k*78-200,-200),(k*78-200,1250)],'7E5A6A',3,.3) for k in range(30)]))
 with L1():
  shadow(980,560,420,500,.5,30);vol(rr(560,70,800,930,8),'C08E44',24,18);box(600,110,720,850,'F0E4CC')
  with clip(rr(640,150,640,770)):
   shade(640,150,640,770,'A8987C','5E5048');[line([(620,430+k*110),(1300,430+k*110)],'D8C8A8',10) for k in range(3)]
   f=fig('angusYoung',960,410,.86,0,.9,0,L=(800,760,'fist',-80),R=(1120,760,'fist',-100),legs=False);glove(790,700,1.05,-10,'9C3A40');glove(1130,700,1.05,10,'9C3A40')
   box(600,110,720,850,'C89A5A',0,.22)
  beam([(620,100),(800,100),(1100,980),(860,980)],'FFFFFF',.10,20)
  vol(rr(800,1010,320,54,4),'D9A85A',7,5);txt('Cambridge 1974',960,1048,34,'3A2420') if 0 else txt('Cambridge',960,1050,36,'3A2420')
@shot(51)
def s51():
 cam(1.02,1.08);cozy('5A3F52',1,1,'lon');l=e(.3,.55);h=F('hans',560,370,.74,2,.6,0,hide='LR');a=F('angus',1360,340-8*abs(sin(G.T*9))*l,.80,-2,.3+1.3*l,-5*l,hide='LR',talk=l);table(830,'8A5A48',1)
 with L1():
  for x in(560,1360):plate(x,960,1.0,5)
  glass(960,860,.55);[ (vol(rr(x,740,18,120,4),'F6EEDC',4,3),oval(x+9,720,9,20,'FFD98A'),glow(x+9,722,170,'FFC870',.6)) for x in(870,1040)]
 A(h,'L',400,960,'rest',40);A(h,'R',720,960,'rest',140);A(a,'L',1190,960,'rest',40);A(a,'R',1530,960,'rest',140)
@shot(52)
def s52():
 cam(1,1.04);mood((-.7,-.7),'FFD9A0','1A1B45',.45)
 for q,(w,c1,c2,n) in enumerate((('angus','8A5A54','3E2638','Angus'),('father','5E7A9A','26345E','Hans’ Vater'))):
  x=480+q*960
  with clip(rr(q*960+(8 if q else 0),0,952,1080)):
   shade(q*960,0,960,1080,c1,c2);glow(x-200,200,700,'FFD9A0',.35);k=e(.05+q*.25,.3+q*.25);fig(w,x,430,1.05,0,.4+1.2*k,0,talk=.0)
   for d in(-1,1):
    for r_ in range(2):line(sm([(x+d*(104+r_*2),438+r_*11),(x+d*(118+r_),437+r_*14),(x+d*(130-r_*2),433+r_*19)],False),'9A5444',3.5,.5*k,.8)
   txt(n,x,1000,58,white,'serif',k,sh=.6)
@shot(53)
def s53():
 cam(1,1.2);club('door');o=e(.2,.8)
 with L1(.6):
  box(720,150,480,860,'2A1520',6);shade(745,175,430,835,'FFE2A0','FFB45A');[ (oval(850+k*110,470,34,42,'8A4A3A',.8,3),fill(sm([(780+k*110,1010,0),(786+k*110,620),(850+k*110,530),(914+k*110,620),(920+k*110,1010,0)]),'7A3E38',.8,3)) for k in range(3)];
  for d in(-1,1):
   w=215*(1-.86*o);X=745 if d<0 else 1175-w;vol(rr(X,175,w,835,2),'6E3A2C',14,10);[line(rr(X+w*.14,220+k*390,w*.72,340,2),'9A5E40',6,.8) for k in(0,1)];oval(X+(w-18 if d<0 else 18),600,9,12,'E8B85A')
  glow(960,560,900*o+50,'FFCB7C',.6*o)
 F('angus',620,430,.62,only='back',legs=False,d=1.1);F('hansBow',1290,450,.60,only='back',legs=False,d=1.1)
@shot(54)
def s54():
 cam(1.0,1.08);club();[F(w,x,290+10*(k%2),.58,a,.7,talk=.5,d=.85) for k,(w,x,a) in enumerate((('club1',300,1),('club2',620,1),('club3',1300,-1),('club4',1620,-1)))];F('hansBow',960,370,.80,0,.75,0)
@shot(55)
def s55():
 cam(1,1.1,(0,0),(0,10));club();f=F('hansClub',960,60,1.55,0,.5,0,legs=False);p=e(.05,.6);y=lerp(640,560,p)
 with L1():
  reach('angus',2200,1050,1190,y+130*(1-p),'pinch',1.35);reach('angus',-280,1050,735,y+60+120*(1-p),'pinch',1.35)
@shot(56)
def s56():
 cam(1.02,1.07);club();a=F('angus',720,310,.84,2,-.2,5,hide='R',talk=.8);A(a,'R',1110,650,'none');h=F('hansClub',1180,360,.78,-1,.3-.5*G.t,0)
@shot(57)
def s57():cam(1,1.12);club();F('angus',940,430,1.1,1,-.55,3,brow=-.8,talk=1)
@shot(58)
def s58():
 cam(1.1,1.0);club('door');o=1-e(0,.22)
 with L1(.6):
  box(720,150,480,860,'2A1520',6)
  with clip(rr(745,175,430,835)):
   shade(745,175,430,835,'3A4A8A','141A44');fig('charlotte',960,420,.52,0,-.3,legs=True);glow(960,400,420,'9AB0FF',.3)
   for d in(-1,1):w=215*(1-.9*o);X=745 if d<0 else 1175-w;vol(rr(X,175,w,835,2),'6E3A2C',14,10);[line(rr(X+w*.14,220+k*390,w*.72,340,2),'9A5E40',6,.8) for k in(0,1)];oval(X+(w-18 if d<0 else 18),600,9,12,'E8B85A')
@shot(59)
def s59():cam(1,1.1);postwall();dark(.25);F('charlotte',960,440,1.08,0,-.55,-3*e(.3,.8),brow=-.3,look=0)
# ---------- 60-68 charlotte and hans ----------
def dancefloor(n=1):
 cozy('5A3F60',1,1,'dance')
 def fl():shade(-200,800,2320,460,'8A5640','3E2234');[line([(960+(k-10)*70,800),(960+(k-10)*260,1260)],'5A3430',4,.6) for k in range(21)]
 still('floor',.8,fl)
 with L1():lamp(200,690,1.1);lampglow(200,710,760);refl(960,1000,700)
@shot(60)
def s60():
 cam(1.0,1.1);dancefloor();p=e(.05,.8);h=F('hans',740+50*p,360,.76,2,.5+.4*p,5*p,hide='R');c=F('charlotte',1180-60*p,400,.72,-2,.5+.5*p,-6*p,hide='L');x=960;A(h,'R',lerp(880,912,p),lerp(850,775,p),'hold',10,flip=1);A(c,'L',lerp(1070,1016,p),lerp(845,768,p),'hold',170,flip=1)
 sprk(30)
@shot(61)
def s61():
 cam(1.0,1.06);dancefloor();T=G.s*2*pi/2.3;sw=sin(T);x=960+150*sin(T*.5)
 with L1():
  shadow(x,1040,330,30,.45)
  with at(x,1040,1,3.5*sw),at(-x,-1040):
   h=fig('hans',x-135,300,.40,2,.6,3,hide='R',legs=True,walk=.35*sw+.02);c=fig('charlotte',x+135,334,.385,-2,.7,-4,hide='L',legs=True,walk=-.35*sw+.02)
   h.arm('R',x-22,478-16*sw,'hold',-52);c.arm('L',x+30,482-16*sw,'hold',-128)
 sprk(30)
@shot(62)
def s62():
 cam(1.04,1.12);dancefloor();h=F('hans',700,350,.86,2,-.1,4,talk=e(.3,.4),hide='R');c=F('charlotte',1220,390,.82,-2,.6-.8*e(.6,.95),-3,hide='L');A(h,'R',905,790,'hold',10,flip=1);A(c,'L',1035,780,'hold',170,flip=1)
@shot(63)
def s63():
 cam(1,1.1);dancefloor();q=e(.15,.45);F('hans',480,360,.66,2,-.4,0,d=.8);F('charlotte',1130,430,1.02,turn(.3,-1,1),-.6,5*q,brow=-.5,eyes=1-.9*(e(.35,.45)-e(.75,.85)),L=(980,880,'flat',-20))
@shot(64)
def s64():
 cam(1,1.08);desk('4A3A48',400,150);p=e(0,.5)
 with L1():
  report(lerp(1900,900,p),570,1.12,-4);reach('charlotte',lerp(1900,900,p)+1350,1100,lerp(1900,900,p)+500,760,'flat',1.5)
@shot(65)
def s65():
 cam(1,1.08);desk('4A3A48',500,150);p=e(.02,.55);x=lerp(2100,960,p)
 with L1():report(520,560,.85,-10);envelope(x,560,1.25,-5+4*p);reach('charlotte',x+1400,1050,x+560+700*e(.7,1),720,'flat',1.5)
@shot(66)
def s66():cam(1.0,1.18);desk('4A3A48',500,100);G.C.save();L=layer(1);L.__enter__();envelope(960,500,3.0,-4+2*G.t);L.__exit__(None,None,None);G.C.restore();glow(lerp(300,1700,G.t),200,500,'FFE9B0',.3);sprk(30)
@shot(67)
def s67():
 cam(1,1.1);postwall();f=F('charlotte',960,350,.84,0,.45*(1-e(.4,.9)),5,hide='LR',kind='vneck')
 gr=[('L',752,850,'hold',-15),('R',1168,838,'hold',195)];[A(f,*q) for q in gr]
 with L1():envelope(960,810,.62,-3)
 [A(f,*q,part='thumb') for q in gr];cap('Charlotte mit 19',e(.05,.2)*(1-e(.85,1)))
@shot(68)
def s68():
 # told only through her, an empty chair and the closing light
 cam(1.0,1.16);mood((.8,-.3),'9FB0E8','080A22',.66)
 def wall():shade(-200,-200,2320,1450,'1E2450','080A20');window(1240,60,420,640,('1E2A66','5464AC'),view=spires);shade(-200,930,2320,400,'1A1C40','080A1C')
 still('night68',.5,wall,3)
 beam([(1240,60),(1660,60),(1240,1150),(300,1150)],'9FB4FF',.16,40)
 with L1(.9):
  a=1-e(.55,.95);vol(rr(1330,880,300,120,10),'3A2A44',12,9);fill(rr(1330,880,300,120,10),'0A0C24',.3)
  with at(1470,880,.42,4):envelope(0,0,1,0)
 f=F('charlotte',760,420,.92,1,-.75,8+3*sin(G.T*.6),hide='LR',eyes=1-.92*(e(.3,.36)-e(.52,.6)),brow=-.6);A(f,'L',802,852,'hold',-22);A(f,'R',728,826,'flat',200)
 for k in range(7):
  p=sat(G.t*1.3-k*.1);x=1000+k*120+60*p;y=240+(k*83)%420+120*p;fill(pl([(x,y),(x+30,y-20),(x+44,y+16),(x+12,y+30)]),'C9D2FF',.35*sin(pi*p),1)
 dark(.35*e(.7,1))
# ---------- 69-75 the second letter ----------
@shot(69)
def s69():
 cam(1.04,1.1,(-30,30));postwall();dark(.15)
 F('charlotte',560,430,.96,2,-.25,0,brow=-.2,look=6*sin(G.T*1.4));cap('Vor Hans’ Ankunft',e(.05,.2)*(1-e(.85,1)))
@shot(70)
def s70():
 cam(1.0,1.5,(0,120),(0,70));postwall()
 with L1(.8):
  X=-150+5*226;Y=-120+3*204
  with at(X+103,Y+120,1,-3+2*sin(G.T*2)*e(.5,.7)):glow(0,0,260,'FFD98A',.5*e(.35,.7));envelope(0,0,.3,0,'D8E6FA')
@shot(71)
def s71():
 cam(1,1.12);postwall();dark(.35);p=e(0,.45)
 with L1():
  y=lerp(1000,540,p);gr=[('charlotte',240,1350,500,y+190,'hold',1.4,-30),('charlotte',1680,1350,1418,y+170,'hold',1.4,210)];[reach(*q) for q in gr];envelope(960,y,1.35,-3,'D8E6FA');[reach(*q,part='thumb') for q in gr]
@shot(72)
def s72():
 cam(1.02,1.08);library();f=F('student',1120,390,.80,-1,.4,3,hide='LR');table(840)
 with L1():sheetp(1080,970,420,210,-3);lb(-180,-70,360,6,26);end();greenlamp(1560,780,1.1)
 A(f,'L',960,960,'flat',10);A(f,'R',1280,960,'hold',190)
 F('charlotte',300,380,1.0,2,-.4,0,d=1.25,legs=False);dark(.1)
@shot(73)
def s73():
 cam(1,1.1);desk('4A3444',900,100);p=e(0,.35);q=e(.25,.6)
 with L1():
  for x,y,c,ic,sd,a in((590,lerp(1500,540,p),'F8EED6','2B3366',3,-4),(1330,lerp(1500,560,q),'DCE8FA','5A2A3E',9,4)):sheetp(x,y,620,440,a,c);scrawl(-250,-140,500,7,42,ic,sd);seal(236,150,.72);end()
@shot(74)
def s74():
 cam(1.02,1.07);office();a=F('alex',1320,330,.76,-2,-.3,0,hide='LR',brow=-.4);c=F('charlotte',600,370,.74,2,-.3,0,hide='LR');table(820);p=e(0,.6)
 with L1():lamp(1700,700,1.0);envelope(lerp(760,900,p),940,.42,-6);envelope(lerp(780,1080,p),960,.42,5,'D8E6FA');lampglow(1700,720,640)
 A(c,'L',470,950,'flat',14);A(c,'R',lerp(640,760,p),955,'flat',6);A(a,'L',1200,960,'flat',174);A(a,'R',1450,950,'flat',170)
@shot(75)
def s75():cam(1,1.13);office();F('hans',960,460,1.08,-1,-.5,3*e(.3,.8),scarf=True,brow=-.6);sprk(20)
# ---------- 76-78 boxing ----------
@shot(76)
def s76():
 cam(1.0,1.12);ring();ropes();mat()
 with L1(.9):
  shadow(700,1040,140,20);shadow(1220,1040,140,20);b=6*abs(sin(G.T*5));B='2F5CB8';j1=sin(pi*sec(1.4,1.8));j2=sin(pi*sec(2.1,2.5))
  f=fig('hansBox',700,380-b,.33,2,-.2,legs=True,hide='LR');g=fig('rival',1220,370+b-6,.34,-2,-.4,legs=True,hide='LR')
  for q,sd,x,y,c in((f,'L',760,520,'D2384C'),(f,'R',815+190*j1,490-20*j1,'D2384C'),(g,'R',1160,515,B),(g,'L',1105-190*j2,485-20*j2,B)):q.arm(sd,x,y-b,'none',rot=-50 if q is f else 230,item=lambda c=c:glove(46,0,1.12,90,c))
 ropes(0)
@shot(77)
def s77():
 cam(1.04,1.08);ring();ropes();p=max(sin(pi*sec(0,.6)),.8*sin(pi*sec(.55,1.05)))**1.5;q=max(0,sin(pi*sec(1.2,2.0)),sin(pi*sec(1.95,2.45)))**1.5;sh=9*sin(G.T*80)*(p>.85 or q>.85);B='2F5CB8'
 with at(sh,sh*.6):
  g=F('rival',1390+70*q-60*p,320,.86,-2,-.5-.4*q,14*q,hide='LR',lean=6*q-5*p,eyes=1-.9*q);h=F('hansBox',560+70*q-30*p,340,.86,2,-.4,-8*p,hide='LR',lean=7*q-5*p,brow=-.7)
  A(h,'L',690+60*q,690,'none',rot=-55,item=lambda:glove(46,0,1.12,90));A(g,'R',1270-60*p,690,'none',rot=235,item=lambda:glove(46,0,1.12,90,B))
  A(g,'L',lerp(1160,790,p),lerp(640,470,p),'none',rot=lerp(240,190,p),item=lambda:glove(46,0,1.12,90,B));A(h,'R',lerp(800,1190,q),lerp(640,450,q),'none',rot=lerp(-60,-10,q),item=lambda:glove(46,0,1.12,90))
  glow(690,430,300,'FFFFFF',.8*(p>.9));glow(1330,390,340,'FFFFFF',.9*(q>.9))
 ropes(0)
@shot(78)
def s78():
 cam(1.06,1.0);ring();ropes();p=e(.05,.4);f=F('hansBox',960,430,.84,0,1.2*p,-3,hide='LR',talk=p*.6);box_arm(f,'R',lerp(1210,1200,p),lerp(840,220,p));box_arm(f,'L',705,900)
 for k in range(60):x=(k*331)%1960-20;y=((k*197)%1200+G.s*(190+k%5*40))%1250-100;
 [ (lambda x,y,k:(G.C.save(),G.C.translate(x,y),G.C.rotate(G.T*160+k*40),box(-9,-5,18,10,[gold,red,aqua,white][k%4],2,.9*p),G.C.restore()))((k*331)%1960-20+20*sin(G.T*2+k),((k*197)%1200+G.s*(190+k%5*40))%1250-100,k) for k in range(60)]
 cap('CAMBRIDGE',e(.3,.5),1000)
# ---------- 79-82 josh ----------
@shot(79)
def s79():
 cam(1,1.08);mood((-.5,-.9),'FFE3A8','3A2A40',.45)
 def k_():
  shade(-200,-200,2320,1450,'F0D6A8','A8785C');[vol(rr(-160+k*290,30,270,250,8),'E9C48E',14,10) for k in range(8)];[oval(-60+k*290,160,9,9,'8A5A3A') for k in range(8)]
  shade(-200,360,2320,330,'F6E6C8','E0C098');[line([(-200,360+k*66),(2120,360+k*66)],'D2B08A',3,.5) for k in range(6)];[line([(k*110-180,360),(k*110-180,690)],'D2B08A',3,.4) for k in range(22)]
  shade(-200,690,2320,40,'8A5A44','5E3A34');shade(-200,730,2320,540,'B4754C','5E3A34');vol(rr(1420,560,230,130,16),'B8505A',18,14);vol(rr(1400,540,270,26,10),'C9606A',7,5);[vol(ov(300+k*60,664,34,30),['D8503E','E8A23A','6FA850'][k%3],9,7) for k in range(4)]
 still('kitch2',.5,k_,1.5)
 with L1(.6):[(line([(x,-200),(x,90)],'3A2A30',5),vol(pl([(x-70,150),(x+70,150),(x+26,90),(x-26,90)]),'4A3A44',10,8),lampglow(x,160,460,'FFD890',.4)) for x in(480,960,1440)]
 with L1():[line(sm([(1520+k*20,540-G.s*0),(1506+k*22+14*sin(G.T*2+k),470),(1524+k*20+20*sin(G.T*1.6+k),380)],False),'FFFFFF',12,.22,8) for k in range(3)]
 F('josh',860,380,.86,1,1.1,3,talk=.8,R=(1130,700,'open',-40))
@shot(80)
def s80():
 cam(1.0,1.07);club();[F(w,240+k*360,330-(k==2)*20,.60,a,.5,hide='LR',d=.95) for k,(w,a) in enumerate((('club1',1),('club2',1),('joshBow',0),('club3',-1),('club4',-1)))];table(700,'8A5A48',1)
 with L1():
  [plate(240+k*360,800,.72,3) for k in range(5)];[glass(400+k*360,760,.42) for k in range(4)];[(vol(rr(x,600,16,120,4),'F6EEDC',4,3),oval(x+8,584,8,18,'FFD98A'),glow(x+8,586,200,'FFC870',.6)) for x in(560,1340)]
 F('hans',960,760,.95,only='back',d=1.3,legs=False)
@shot(81)
def s81():
 cam(1.1,1.0);club();u=back(e(0,.34),.6);mood((0,-1),'FFC87E','170F2C',.5)
 for k,(w,a) in enumerate((('club1',1),('club2',1),('joshBow',0),('club3',-1),('club4',-1))):
  x=240+k*360;d=1 if k<3 else -1;f=F(w,x,430-(k==2)*20,.66,a,.9,hide='R' if d>0 else 'L');gx=x+d*lerp(152,158,u);gy=lerp(566,520,u)-8*sin(G.T*8)*(u>.95)
  with L1():glass(gx,gy-20,.46)
  A(f,'R' if d>0 else 'L',gx-d*46,gy+92,'hold',-50 if d>0 else 230,flip='-' if d>0 else '+')
 glow(960,280,700,'FFE2A0',.35*u)
@shot(82)
def s82():
 cam(1.0,1.06);desk('4A2434',960,540)
 with L1():
  line(ov(960,540,560,330),'E8B45A',5,.5*e(0,.15))
  for k,w in enumerate(('joshBow','club1','club2','club3','club4')):
   a=e(.03+k*.05,.12+k*.05);an=-pi/2+k*2*pi/5;x=960+560*cos(an);y=530+345*sin(an);out=(k==2)*e(.52,.66)
   x+=700*out;y+=300*out
   if a>0 and out<1:
    with at(x,y,back(a)):vol(ov(0,0,142),'C8963F',10,8);G.C.save();G.C.clipPath(ov(0,0,126),doAntiAlias=True);shade(-130,-130,260,260,'5C6A9A','262C58');fig(w,0,10,.48,0,.3,legs=False);G.C.restore()
  a=e(.70,.86)
  if a>0:
   an=-pi/2+2*2*pi/5;x=lerp(960,960+560*cos(an),a);y=lerp(560,530+345*sin(an),a)
   with at(x,y,lerp(.4,1,a)):vol(ov(0,0,142),'E0475C',10,8);G.C.save();G.C.clipPath(ov(0,0,126),doAntiAlias=True);shade(-130,-130,260,260,'8A4A5E','3A1E3E');fig('hansBow',0,10,.48,0,.1,legs=False);G.C.restore()
  seal(960,540,1.7)
# ---------- 83-102 the party (restrained) ----------
@shot(83)
def s83():
 cam(1,1.2);party();dark(1-sec(0,.3))
 with L1():glass(960,620,2.7);glow(900,560,420,'FF9A8A',.25)
 cap('Drei Wochen nach dem Kampf',e(.0,.25))
@shot(84)
def s84():cam(1.02,1.1);party();F('hansBow',960,440,1.0,1,-.2,0,brow=-.2,look=0);cap('Drei Wochen nach dem Kampf',1-e(.3,.7))
def lucia(x=1260,y=380,s=.8,m=.4,ang=-1,tilt=0,gl=1,**k):
 f=F('lucia',x,y,s,ang,m,tilt,hide='R' if gl else '',**k)
 if gl:
  with L1():glass(x-70*s/.8,y+330*s/.8,.62*s/.8)
  A(f,'R',x-10*s/.8,y+430*s/.8,'hold',180)
 return f
@shot(85)
def s85():
 cam(1.02,1.1);party();p=e(0,.55);lucia(1240,390,.84,.35,1);j=F('joshBow',lerp(200,700,p),340,.88,2,.1,2,brow=-.3)
 F('hansBow',90,520,1.2,only='back',d=1.3,legs=False)
@shot(86)
def s86():
 cam(1.02,1.12);party();a=e(.05,.38)-e(.72,.95)
 with L1():
  glass(1060,640,2.1,powder=sat((G.t-.36)/.4)*1.1 if G.t>.36 else 0)
  x=lerp(640,850,a);y=lerp(200,240,a);
  with at(x+110,y,1.05,lerp(20,112,a)):vial(0,0,1,0,1-e(.36,.7))
  reach('joshBow',-300,620,x-110,y+44,'pinch',1.2)
  if .34<G.t<.72:[oval(1000+6*sin(k*4),300+((G.T*420+k*47)%210),4,8,'EEF0FF',.7) for k in range(5)]
@shot(87)
def s87():
 cam(1,1.05);party('fl');still('pfloor',.8,lambda:(shade(-200,700,2320,560,'5E3A5A','1E1030'),[line([(960+(k-10)*80,700),(960+(k-10)*300,1260)],'3A2044',4,.6) for k in range(21)]))
 q=e(-.1,.36);b=sin(pi*sat((G.t-.36)/.21))*70+sin(pi*sat((G.t-.57)/.15))*16
 with L1():shadow(1010,960,130*q+10,18,.5*q);vial(lerp(700,1010,q),lerp(-100,890,q*q)-b,1.35,lerp(0,-262,q)+b*.3);glow(1010,900,260,'BFC8FF',.35*q)
@shot(88)
def s88():
 cam(1.05,1.0);party('fl');still('pfloor',.8,lambda:None);q=e(.05,.4);u=e(.5,1);y=lerp(200,820,q)-900*u
 with L1():
  shade(-200,700,2320,560,'5E3A5A','1E1030');shadow(1010,960,130*(1-u),18,.5*(1-u))
  vial(1010,890 if u==0 else min(890,y+110),1.35,-262)
  with at(1010,min(880,y+90)):vol(sm([(-150,30),(-120,-50),(10,-74),(140,-40),(160,30),(80,46),(20,20),(-60,50)]),'F6F0E4',14,10);folds([[(-110,-10),(-20,-40),(60,-30)]],'F6F0E4',.4,6)
  reach('hansBow',1500,y-1150,1100,y-150,'hold',1.45,fl=1)
@shot(89,93)
def s89():
 # jacket pocket, close
 cam(1,1.08);n=G.shot==93;party();mood((-.7,-.7),'FFC98A','0E0C28',.5)
 def fn():
  p=sm([(180,-200,0),(1800,-200,0),(1760,400),(1840,1300,0),(140,1300,0),(240,500)]);vol(p,'23254A',60,44);vol(pl([(560,-200),(1000,-200),(700,900),(620,980)]),'32345E',18,12);fill(pl([(180,-200),(600,-200),(640,940)]),'F0EADC',.95);folds([[(1640,100),(1590,420),(1620,700)],[(760,300),(810,480),(790,760)]],'23254A',.5,22);vol(rr(880,560,620,60,10),'0C0B22',4,3)
 still('jacket',1,fn)
 with L1():
  if not n:
   y=lerp(330,800,e(.05,.65));vial(1170,y-10,1.25,-14);v=900*e(.72,1);reach('hansBow',1800,y-1150-v,1275,y-235-v,'hold',1.45,fl=1)
  else:
   u=e(.35,.9);y=lerp(720,400,u);nut(1170,y,1.5);reach('hansBow',1800,y-1150,1275,y-225,'hold',1.45,fl=1);glow(1160,y,420,gold,.4*u)
 def front():
  box(880,612,620,480,'23254A')
  vol(rr(860,590,660,92,14),'2E3058',12,9);line([(880,664),(1500,664)],'151534',5,.8)
 still('jacketf',1,front)
@shot(90)
def s90():
 cam(1.0,1.08);party('oath');[F(w,210+k*375,290,.56,0,-.1,d=.8) for k,w in enumerate(('club1','joshBow','club3','club4','club2'))];dark(.18)
 f=F('hansBow',960,420,.94,0,-.35,0,hide='R',talk=.7,brow=-.3);A(f,'R',lerp(1180,1040,e(0,.3)),lerp(980,780,e(0,.3)),'flat',200);[glow(x,980,320,'FFC870',.5) for x in(120,1800)]
@shot(91)
def s91():
 cam(1.0,1.08);party();lucia(1290,420,.78,-.1,-1,7+3*sin(G.T));F('hansBow',620,350,.86,2,-.1,0)
@shot(92)
def s92():
 # he comes too close: only the distance and the darkness tell it
 cam(1.1,1.24,(0,30));party();p=e(0,.9);lucia(1270,430,.86,-.5,1,9,gl=0,eyes=.5);F('hansBow',lerp(560,800,p),340,.98,2,-.4,4*p,brow=-.4);dark(.35*p,'14061E')
@shot(94)
def s94():
 cam(1.0,1.08);ring();p=e(.05,.5);h=F('hansBox',1270,340,.80,-2,.5,0,hide='L');b=F('billy',660,330,.82,2,1.1,3,hide='R',talk=.8);box(-100,-100,2200,1300,'FFD9A0',0,.10)
 A(h,'L',1090,770,'open',190,flip=1);x=lerp(800,880,p)
 with L1():nut(x+125,lerp(770,722,p),.62)
 A(b,'R',x,lerp(770,700,p),'pinch',12)
@shot(95)
def s95():
 cam(1.18,1.02);party();p=e(.2,.8);lucia(1290,430,.82,-.6,-1,8,gl=0,eyes=.4);f=F('hansBow',lerp(800,430,p),340,.94,turn(.5,2,-1),-.7,-4*p,brow=-.7,lean=-5*p,hide='R')
 with L1():nut(lerp(1010,640,p)+36,720,.6)
 A(f,'R',lerp(960,610,p),810,'hold',-62)
@shot(96)
def s96():cam(1.02,1.1);party();lucia(1330,440,.80,-.6,-1,10,gl=0,eyes=.4);F('joshBow',lerp(100,720,e(0,.9)),320,.92,2,.1,0,brow=-.5)
@shot(97)
def s97():
 cam(1.0,1.12);party();p=e(0,1);F('joshBow',420,360,.56,1,0,d=.6);F('lucia',610,410,.52,-1,-.6,8,d=.6);dark(.25);F('hansBow',1130,440,1.08,turn(.55,-1,1),-.6,-3+5*p,brow=-.8,look=0)
@shot(98)
def s98():
 cam(1,1.14);party('exit')
 with L1(.7):
  box(1230,170,360,760,'150C26',6);shade(1252,192,316,738,'FFE8A8','F2A85A');w=lerp(250,190,G.t);vol(rr(1252,192,w,738,3),'6A4668',14,10);oval(1252+w-24,570,10,12,'E8B85A');glow(1500,560,700,'FFD890',.5);txt('EXIT',1410,150,44,'8CF0C0','sansb')
  beam([(1500,900),(1568,900),(1500,1250),(700,1250)],'FFD890',.3,30)
 F('hansBow',620,430,1.05,only='back',legs=False,tilt=4*sin(G.T*.8));dark(.1)
@shot(99)
def s99():cam(1,1.16);party();q=e(.35,.6);F('hansBow',960,470,1.2,0,-.5-.3*q,lerp(5,0,q),brow=-.2-1.0*q,eyes=1-.92*(e(.25,.32)-e(.42,.5)));dark(.12)
@shot(100)
def s100():
 cam(1.06,1.1);party();p=e(0,.32);k=e(.25,.9);sh=8*sin(G.T*70)*(p-e(.32,.6))
 with at(sh,0):
  j=F('joshBow',lerp(760,330,k),340+60*k,.88,2,-.9,-12*k,lean=-14*k,hide='L');h=F('hansBow',1300-70*p,330,.92,-2,-.7,0,hide='LR',lean=-6*p,brow=-1)
  A(j,'L',lerp(560,150,k),lerp(660,480,k),'open',200)
  w=lerp(1000,max(lerp(760,330,k)+110,780),p);A(h,'L',w,lerp(760,690,p),'flat',182,flip='-');A(h,'R',w+50,lerp(820,770,p),'flat',182,flip='-')
@shot(101)
def s101():
 # seen from behind, into the light
 cam(1.0,1.12);party('exit')
 with L1(.7):box(660,60,600,960,'150C26',6);shade(690,90,540,930,'FFF0C0','F6B468');glow(960,520,1000,'FFE2A0',.6)
 mood((0,-1),'FFE2A0','1A0F3A',.6);sw=6*sin(G.T*5);x=960+sw*.6;y=lerp(330,300,G.t);z=lerp(.74,.62,G.t)
 with L1():
  shadow(x,1060,280,30,.5)
  with at(x,y+0,z):
   # her hair and head on the left, her legs on the right, his back in front
   for q in(0,1):p=limb([(210,330+q*14),(420+q*20,300+q*20),(500+q*26,560+q*8+sw)],[56,42,27]);vol(p,'C98863',18,13);vol(ov(512+q*26,600+q*8+sw,30,46),'8A5A2A',8,6)
   vol(sm([(120,250),(330,262),(400,330),(330,420),(120,430)]),'E2A233',24,18);vol(sm([(-200,250),(-330,210),(-430,250),(-440,380),(-400,560+sw),(-330,570+sw),(-300,400),(-200,390)]),'22162E',26,18)
  f=Fig('hansBow',x,y,z,0,None,0)
  for sd,d in(('L',-1),('R',1)):f.arm(sd,x+d*150*z/.7,y+430*z,'none')
  fig('hansBow',x,y,z,only='back',legs=True,walk=G.T*4,hide='LR')
@shot(102)
def s102():
 cam(1.02,1.08);club('dorm')
 with L1(.8):vol(rr(660,40,640,1200,8),'E9DCC4',14,10);shade(710,90,540,1150,'FFE0A8','B9785A');glow(980,400,600,'FFD890',.4)
 F('student',980,400,.80,0,-.5,3,talk=.8,brow=-.3);F('hansBow',330,460,1.15,only='back',d=1.25,legs=False)
# ---------- 103-114 press, angus ----------
@shot(103)
def s103():
 cam(1,1.12);office();table(620);p=e(-.2,.08);y=lerp(430,800,p)
 with L1():
  lamp(300,520,1.2);sheetp(1420,880,460,220,-6);lb(-190,-70,380,6,28);end();refl(960,900,420);shadow(960,930,110,16,.5);vial(960,min(y,800)+0,1.7);reach('hans',2300,1050,lerp(1160,2100,e(.3,.8)),y+10,'hold',1.35);lampglow(300,540,820)
@shot(104)
def s104():
 cam(1.0,1.07);office();a=F('alex',520,340,.74,2,-.2,0,hide='LR',talk=.9,brow=-.5);c=F('charlotte',980,390,.68,0,-.4,0,hide='LR');h=F('hans',1410,350,.74,-2,-.4,0,hide='LR',brow=-.5);table(830)
 with L1():vial(760,930,.8);refl(760,980,200);vol(rr(330,900,250,34,8),'C4C9D6',6,5);[vol(rr(346+k*28,906,22,18,3),'EDEFF6',3,2) for k in range(8)]
 A(a,'L',400,930+8*sin(G.T*14),'flat',30);A(a,'R',520,930-8*sin(G.T*14),'flat',150);A(c,'L',900,960,'flat',10);A(c,'R',1060,960,'flat',170);A(h,'L',1280,960,'fist',180);A(h,'R',1540,950,'rest',160)
@shot(105)
def s105():
 cam(1,1.12);office();F('alex',960,450,1.08,0,-.4,3*e(.2,.7),talk=.8,brow=-.6)
 with L1():lampglow(1700,300,800)
@shot(106)
def s106():
 cam(1.02,1.07);club();h=F('hansBow',620,360,.80,2,.3,0,hide='LR');a=F('angus',1290,320,.86,-2,.4,3,hide='LR',talk=1);table(850)
 with L1():glass(470,850,.42,'C07A3A',.5);glass(1480,850,.42,'C07A3A',.5);sheetp(960,960,380,180,-3);scrawl(-150,-50,300*e(.1,.9)+10,4,36,'2B3366',5);end()
 A(h,'L',520,980,'rest',30);A(h,'R',740,980,'rest',150);A(a,'L',lerp(1010,1080,.5+.5*sin(G.T*5)),940,'pinch',170);A(a,'R',1440,970,'rest',150)
@shot(107)
def s107():
 cam(1.02,1.1);club();p=e(.1,.5);a=F('angus',680,310,.90,2,.9,4,hide='R');A(a,'R',lerp(1000,1090,p),lerp(800,660,p),'none');h=F('hansBow',1130,370,.84,-2,.4,0)
@shot(108)
def s108():
 cam(1.0,1.07);cozy('4A3A4E',0,1,'lonoff');a=F('angus',1300,400,.76,-2,-.2,0,hide='LR');table(830);F('alex',lerp(280,560,e(0,.7)),320,.80,2,-.5,0,brow=-.6)
 with L1():lamp(1650,700,1.0);lampglow(1650,720,640)
 A(a,'L',1180,950,'flat',174);A(a,'R',1440,950,'fist',170)
@shot(109)
def s109():
 p=e(.42,.5);T=G.t
 if T<.46:
  cam(1.02,1.08);cozy('4A3A4E',0,1,'lonoff');F('angus',1300,350,.84,-2,-.4,5*e(.4,.9),brow=-.5);F('alex',600,330,.86,2,-.5,0,talk=.8,brow=-.4)
  with L1(.45):vol(ov(960,120,74),'F6EEDC',10,8);line(ov(960,120,74),'8A6238',12);line([(960,120),(960+44*sin(G.s*.1),120-44)],ink,6);a=int(G.s*1)*pi/30*5;line([(960,120),(960+58*sin(a),120-58*cos(a))],red,4)
 else:
  G.t=(T-.46)/.54;cam(1.0,1.18);cozy('2E2A44',0,1,'lonoff2');F('alex',960,470,1.16,0,-.75,-3,talk=.8*(1-e(.7,.8)),brow=-.3,eyes=1-.92*(e(.72,.76)-e(.86,.92)));dark(.22+.12*G.t);G.t=T
@shot(110)
def s110():
 cam(1.0,1.14);mood((-.7,-.8),'FFD493','170F2C');still('photowall2',.6,lambda:(wood(-200,-200,2320,1450,'4E2A2E',60,3,True)))
 with L1():
  shadow(980,560,760,420,.5,30);vol(rr(190,130,1540,800,8),'C08E44',24,18);box(236,176,1448,708,'F0E4CC')
  with clip(rr(276,216,1368,628)):
   shade(276,216,1368,628,'B09C7C','55463E');[fig(w,400+k*280,470+10*(k%2),.64,0,.4,legs=False) for k,w in enumerate(('club1','club3','angusClub','club4','club2'))];box(276,216,1368,628,'C08E4A',0,.34)
   k=e(.35,.65);line(ov(960,480,190,240),'E0475C',9,k)
  seal(960,930,.95);beam([(300,130),(560,130),(1000,930),(700,930)],'FFFFFF',.09,20)
@shot(111)
def s111():
 cam(1.0,1.12);cozy('4A4470');table(560);p=e(.35,.75)
 with L1():
  lamp(1640,430,1.1);lampglow(1640,450,760);envelope(560,820,.62,-12);y=lerp(860,560,p);hr=('angus',2250,1150,1300,y+110,'hold',1.45);reach(*hr);report(960,y,.86,-5+8*p);reach(*hr,part='thumb')
@shot(112)
def s112():
 cam(1,1.12);cozy('4A4470');k=e(.35,.8);f=F('angus',960,380,.98,0,-.3-.7*k,8*k,hide='LR',brow=-.4*k,eyes=1-.4*k)
 gr=[('L',700,965,'hold',-10),('R',1220,965,'hold',190)];[A(f,*q) for q in gr]
 with L1(),at(960,1010,1,2*sin(G.T*9)*k*.5):report(0,0,.72,-2)
 [A(f,*q,part='thumb') for q in gr]
@shot(113)
def s113():
 cam(1.02,1.08);cozy('4A4470');c=F('charlotte',1310,380,.80,-1,-.7,-3);a=F('angus',660,360,.86,2,-.8,9,talk=.7,brow=-.4,R=(1040,770,'open',-20))
 with L1():lampglow(200,700,600,a=.3)
@shot(114)
def s114():cam(1,1.18);cozy('2E3058',0);F('charlotte',960,450,1.14,-1,-.7,2*sin(G.T*.8),talk=1-e(.7,.8),brow=.3);dark(.14)
# ---------- 115-124 the lake, the word ----------
@shot(115)
def s115():
 cam(1.0,1.1,(-40,40));lake();terrace();olive();dark(1-sec(0,.5))
 with L1(.7),at((G.T*24)%600+500,690+4*sin(G.T*1.4),.8,2*sin(G.T)):fill(pl([(0,-20),(0,-240),(130,-30)]),'FFF8E8');fill(pl([(-10,-20),(-10,-200),(-84,-30)]),'F2D9B8');vol(sm([(-120,-10,0),(130,-10,0),(90,28),(-80,28)]),'A85A3E',8,6)
@shot(116)
def s116():
 cam(1.0,1.07);lake();terrace();c=F('charlotte',640,370,.78,2,-.2,0,hide='LR');h=F('hans',1290,340,.80,-2,-.2,0,hide='LR',talk=.6);table(850,'C89A72')
 with L1():envelope(960,970,.48,-4);glass(1520,860,.36,'E8B45A')
 A(c,'L',520,970,'flat',12);A(c,'R',780,970,'flat',8);A(h,'L',1150,970,'flat',172);A(h,'R',1430,970,'rest',165);olive()
def notep(x,y,s=1,rot=0,inv=0,hl=0):
 sheetp(x,y,760,500,rot,paper if inv else 'FBFBF6',s);scrawl(-300,-150,600,3,50,'2B3366',4 if inv else 8);w=0
 if hl:fill(rr(-150,40,300*hl,130,10),gold,.5)
 txt('Nacht',0,140,130,'1C2258','hand');inv and seal(290,170,.8);end()
def sundesk():
 mood((.7,-.8),'FFF0C0','2A3A5E',.42)
 def fn():
  shade(-200,-200,2320,1450,'D2A67C','9A6A54');[line([(-200,k*150-160),(2120,k*150-156)],'7E5444',6,.7) for k in range(10)];q=rnd(3)
  for k in range(70):Y=-190+k*20;line(sm([(-200,Y),(800,Y+q.uniform(-8,8)),(2120,Y)],False),q.choice(['B88A64','E0B890']),3,.4,1)
  for k in range(26):oval(q.uniform(-200,900),q.uniform(-200,700),q.uniform(30,80),q.uniform(14,30),'5E4450',.22,12)
 still('sundesk',.7,fn)
@shot(117)
def s117():
 cam(1,1.08);sundesk();p=e(0,.6);x=lerp(2100,960,p)
 with L1():envelope(420,300,.7,-14);notep(x,570,1.25,-4);reach('hans',x+1400,1150,x+640,800,'flat',1.4)
@shot(118,119,120)
def s118():
 T=G.T-11;q=ease((T-391.6)/9.4);k=(G.shot-118);cam(1.0+.03*k,1.05+.03*k);library();h=F('hans',600,360,.78,2,.1,3,scarf=True,hide='LR');j=F('josh',1330,350,.80,-2,.3,4,hide='LR');table(830,'6A4038')
 with L1():greenlamp(960,650,1.25)
 x=lerp(1180,880,ease((T-400.4)/.7)*.6);wr=(T>397 or G.shot==120) and T<400.7
 with L1():sheetp(x,970,300,170,-4);scrawl(-120,-50,240,2,36,'2B3366',8);txt('Nacht',10,58,54,'1C2258','hand',ease((T-398.6)/2));end()
 A(h,'L',470,960,'flat',12);A(h,'R',740,960,'flat',8);px=x+60+30*sin(G.T*7)*wr;A(j,'R',1470,960,'rest',165)
 with L1():
  if wr:line([(px-14,950),(px+34,850)],ink,12);oval(px-16,954,5,5,gold)
 A(j,'L',px+70,930,'pinch' if wr else 'flat',182)
 if G.shot==118:cap('Im Lesesaal',e(.05,.25)*(1-e(.85,1)))
 if G.shot==120:
  with L1():pass
@shot(121)
def s121():
 cam(1.0,1.22,(0,0),(0,50));library();dark(.25);still('dk',.9,lambda:shade(-200,-200,2320,1450,'6A4038','2A1A28'))
 with L1():glow(500,150,900,'FFE2A0',.4);notep(960,560,1.5,-3,hl=e(.55,.8))
@shot(122)
def s122():
 cam(1.0,1.12);sundesk();k=e(.3,.6)
 with L1():notep(520,540,1.02,-4,1,k);notep(1400,540,1.02,3,0,e(.45,.75));line(sm([(620,770),(960,900),(1300,770)],False),'E0475C',8,e(.65,.85))
@shot(123)
def s123():cam(1,1.12);lake();F('charlotte',960,440,1.1,0,-.6,0,eyes=1-.92*e(.35,.6),brow=-.3)
def postcard(x,y,s,rot):
 sheetp(x,y,1120,720,rot,'FBF3DF',s);line([(40,-310),(40,310)],'B49A78',4);vol(rr(380,-310,140,170,4),'5CB0BE',8,6);fill(pl([(384,-180),(430,-250),(470,-200),(516,-260),(516,-144),(384,-144)]),'2F6A90');line(ov(360,-190,70),'4A4A6A',5,.6);lb(100,-40,400,4,70,'8E8798');scrawl(-500,-240,470,4,52,'2B3366',14)
@shot(124,128)
def s124():
 cam(1.0,1.1);n=G.shot==124;sundesk() if n else desk('4A3444',500,200);p=e(0,.22) if n else 1;x=lerp(2100,900,p)
 with L1():
  hr=('charlotte' if n else 'angus',x+1500,1150,x+705,800,'hold',1.45);reach(*hr)
  postcard(x,540,1.08,-4+2*G.t);w=ease((G.t-.3)/.3) if n else 1
  with clip(pl([(-520,20),(-520+500*w,20),(-520+500*w,170),(-520,170)])):txt('Josh Levan',-270,110,86,'8A1E34','hand')
  scrawl(-500,210,380*(e(.6,.75) if n else 1)+8,2,50,'2B3366',22);end()
  reach(*hr,part='thumb')
 if not n:cap('Einen Monat später',e(.05,.25)*(1-e(.85,1)))
# ---------- 125-136 the end ----------
@shot(125)
def s125():
 cam(1.35,1.0);desk('3E2A38',900,100);k=back(e(0,.35),.5)
 with L1():
  [ (sheetp(960+(q-1)*600,700+80*abs(q-1),1000,1200,(q-1)*12,'E3D8C2'),lb(-440,-520,880,1,90,'3A3048'),lb(-440,-420,880,26,36,'9A8E94'),end()) for q in(0,2)]
  paperpress(960,900,lerp(1.5,.98,k),lerp(-40,-3,k))
  with clip(rr(-590,-420,760,470)):shade(-590,-420,760,470,'5A4A6A','2A2040');[fig(w,-450+j*150,-190,.34,0,0,legs=False) for j,w in enumerate(('club1','club3','joshBow','club4','club2'))];box(-590,-420,760,470,'6A5A5A',0,.35)
  lb(210,-410,380,13,36,'8E8290');lb(-590,90,360,20,34,'8E8290');lb(-190,90,360,20,34,'8E8290');lb(210,90,380,20,34,'8E8290');end()
@shot(126)
def s126():
 cam(1.05,1.18);desk('3E2A38',900,100);p=e(0,.5)
 with L1():
  sheetp(960,560,1500,1100,-3,'F3EAD6');lb(-660,-460,600,24,40,'8E8290');lb(60,-460,600,9,40,'8E8290');fill(rr(50,-88,620*e(.35,.7),104,8),gold,.65);txt('Hans Stichler',360,-8,86,'1C1830');lb(60,60,600,11,40,'8E8290');end()
 with L1():reach('angus',2350,1300,lerp(2150,1570,p),lerp(1150,770,p),'point',1.45)
@shot(127)
def s127():
 cam(1.0,1.12);cambridge(0);k=e(.35,.75);F('hans',960,450,1.05,0,-.4+.3*k,0,scarf=True,brow=-.2)
 for q in range(7):
  a=e(.02+q*.05,.3+q*.05);x=[260,1650,330,1600,180,1740,960][q];y=[250,220,620,640,900,900,1010][q]
  with alpha(a*(1-.75*k)):
   with at(x,y-60*(1-a),.36,[-9,8,6,-7,4,-6,0][q]):shadow(10,16,420,170,.4,18);vol(rr(-420,-150,840,300,6),'F3EAD6',10,8,.2);txt('Hans Stichler',0,30,110,'1C1830')
 moth(960+420*sin(G.t*3)-0,300-260*k,.5*k+.01,15*sin(G.T*3))
@shot(129)
def s129():
 cam(1.02,1.1);club('jd')
 with L1(.9):vol(rr(1010,20,620,1240,8),'8A5A40',14,10);vol(rr(1060,70,520,1190,4),'6A2E44',24,18);[line(rr(1120,130+k*480,400,400,4),'8E4A5E',8,.8) for k in(0,1)];oval(1110,640,24,24,'E8B85A')
 f=F('angus',560,360,.94,2,-.6,0,hide='R',brow=-.4);kn=18*max(0,sin(G.s*2*pi/.32)) if G.s<1.1 else 0;A(f,'R',1010+kn,470,'fist',-60)
@shot(130)
def s130():
 cam(1.0,1.2);mood((-.8,-.6),'BFC8FF','0C1034',.58)
 def wall():shade(-200,-200,2320,1450,'2E3566','0E1234');window(150,40,420,620,view=spires)
 still('joshroom',.5,wall,3);table(800,'5A3A40')
 with L1():
  shadow(1000,850,380,30,.5);vol(rr(660,250,680,600,8),'C8963F',20,14);box(700,290,600,520,'F2E6CE')
  with clip(rr(730,320,540,460)):shade(730,320,540,460,'9CCFDC','E9DDB8');fig('hans',890,510,.52,1,.9,3,scarf=True,legs=False);fig('josh',1115,505,.53,-1,1.1,-3,legs=False)
  beam([(700,250),(860,250),(1160,850),(960,850)],'FFFFFF',.12,18)
 F('angus',1720,420,1.25,only='back',d=1.3,legs=False);dark(.45*e(.6,1))
@shot(131)
def s131():
 cam(1.0,1.08);cozy('2A2C52',0);still('nt',.9,lambda:shade(-200,560,2320,700,'5A3A44','1E1426'));r_=1 if ((G.T-452.8)%2.8)<1.6 else 0;sh=5*sin(G.T*90)*r_;a=e(.7,.97)
 with L1():
  glow(960,600,700,'9CC8FF',.35);phone(960+sh,560,1.25,-8+sh*.3);[line(ov(960,560,300+k*90+40*((G.T*2)%1)),'BFE0FF',5,.35*r_*(1-k*.3)) for k in range(3)]
  reach('charlotte',2250,1330,lerp(2150,1210,a),lerp(1290,925,a),'point',1.4)
@shot(132)
def s132():
 cam(1.02,1.09);cozy('3A3C66',1);c=F('charlotte',640,380,.80,1,-.5,5,hide='LR',brow=-.2);h=F('hans',1280,350,.82,-1,-.5,3,hide='LR',scarf=True,brow=-.4);table(840)
 with L1():
  with at(960,930,1,0,.5):phone(0,0,.62,88,call=0)
  [line(sm([(960+d*(150+k*34),930-26-k*8),(960+d*(168+k*38),950),(960+d*(150+k*34),976+k*8)],False),'BFE0FF',6,(.7-k*.2)*(.5+.5*abs(sin(G.T*6-k)))) for d in(-1,1) for k in range(3)];glow(960,940,340,'9CC8FF',.35)
 A(c,'L',520,970,'flat',14);A(c,'R',690,980,'flat',6);A(h,'L',1240,980,'fist',178);A(h,'R',1420,970,'rest',165)
@shot(133)
def s133():
 cam(1.0,1.2);cozy('24264A',0);k=e(.35,.6);F('charlotte',960,450,1.1,0,-.6-.4*k,9*k,brow=.4*k,eyes=1-.93*e(.55,.68),R=(lerp(1150,1080,e(.36,.55)),lerp(1420,830,e(.36,.55)),'flat',-120) if G.t>.36 else None);dark(.12+.2*k)
@shot(134)
def s134():
 cam(1.0,1.12);mood((-.7,-.8),'E6ECFF','14162E',.5);still('steel',.6,lambda:(shade(-200,-200,2320,1450,'8E9CB4','4A5678'),dabs(160,-160,-160,2080,1240,['A8B4CA','7484A2'],(60,200),(2,4),.3,3)))
 def jk():
  shadow(980,600,520,520,.5,30);p=sm([(560,60,0),(820,20),(1100,20),(1380,60,0),(1470,700),(1440,1300,0),(500,1300,0),(470,700)]);vol(p,'7A583F',50,36);G.C.save();G.C.clipPath(p,doAntiAlias=True);[line([(480+k*40,20),(470+k*41,1300)],'5E4230' if k%2 else '94704E',3,.4) for k in range(25)];[line([(460,60+k*50),(1480,70+k*50)],'94704E' if k%2 else '5E4230',3,.3) for k in range(25)];G.C.restore()
  vol(pl([(700,20),(900,20),(960,760),(880,560),(800,520),(850,440)]),'8E6A4C',16,12);vol(pl([(1220,20),(1020,20),(960,760),(1040,560),(1120,520),(1070,440)]),'8E6A4C',16,12)
 still('tweedj',1,jk);u=e(.2,.75)
 with L1():
  with clip(pl([(900,-200),(1600,-200),(1600,800),(900,800)])):
   with at(1230,lerp(1000,640,u),.55,4):polaroid(0,0,1,0,famphoto)
  vol(rr(1070,790,330,300,20),'6E4E38',18,14);vol(rr(1060,776,350,60,10),'8A6648',10,8)
def famphoto():
 shade(-226,-266,452,442,'9CD0D8','E9DDA8');bush(-160,40,130,90,'3F8F6C',3);bush(170,30,130,90,'2F7F6B',5);glow(150,-200,220,'FFF2C0',.8)
 fig('angus',-104,-96,.34,1,1.1,3,legs=False);fig('mother',100,-86,.32,-1,1.1,-3,legs=False);fig('charlotteK',0,40,.32,0,1.2,0,legs=False)
@shot(135)
def s135():
 cam(1.0,1.14);desk('2C2A44',960,300);mood((-.7,-.8),'FFE3B0','14162E',.45)
 with L1():polaroid(960,560,1.45,-4+2*G.t,famphoto)
 sprk(30)
@shot(136)
def s136():
 # the photo turns, the sentence is written, one moth stays, the light goes
 cam(1.14,1.26);desk('2C2A44',960,300);mood((-.7,-.8),'FFE3B0','14162E',.45);q=ease((G.s-2.7)/1.3);a=cos(pi*q)
 with L1():
  with at(960,560,1.45*max(.012,abs(a)),-2,1.45):
   if a>0:polaroid(0,0,1,0,famphoto)
   else:
    sheetp(0,0,520,600,0,'EFE6D0');dabs(40,-230,-270,230,270,['D9CCB0','F8F0DC'],(10,40),(4,10),.35,3);w=ease((G.s-6.2)/3.0)
    with clip(rr(-250,-80,500*w,190)):txt('Es ist alles wahr.',0,14,52,'2B2F5E','hand')
    end()
 m=ease((G.s-9.4)/2.4)
 if m>0:moth(lerp(2050,1290,m)+50*sin(G.s*2)*(1-m),lerp(160,250,m)+40*sin(G.s*3)*(1-m),.72,-14,flap=None if m<.97 else .55+.4*abs(sin(G.s*1.3)))
 sprk(30);dark(ease((G.s-12.6)/2.8))
