# Der Club V8, shots 0-26
from scenes import *
def P(who,x,y,s,yaw=0,lean=0,kind=None):
 # a person that is not drawn: for arms that have to lie behind somebody
 f=Fig(who,x,y,s,0,kind,lean);f.yaw=yaw;return f
def O(f,side,*a,part='fing',**k):
 # only the fingers (or the thumb) of a hand, over a thing that was drawn after the arm
 with layer(1):f.arm(side,*a,part=part,**k)
def OH(f,side,*a,lo=8,**k):
 # the hand once more, in front of what was drawn since: from the wrist on (lo = where it comes out)
 with layer(1):
  with clip(pl([f.hp(side,*q) for q in((lo,-150),(340,-150),(340,150),(lo,150))])):f.arm(side,*a,part='hand',**k)
def feet(x,y,s,who='hans',w=.46):
 q=CAST[who][4]*CAST[who][5]*w*s;Y=y+(220-NK+1750*CAST[who][5])*s;return((x-q,Y),(x+q,Y))
def bow(x,y,s,a,who='hans',drop=0):
 # head position when the upper body leans by a degrees and the hips stay where they are
 L=830*CAST[who][5]*s;r=a*pi/180;return x+L*sin(r),y+L*(1-cos(r))+drop
def kid(x,y,s,hip,knee,foot,front=1):
 # jeans leg and shoe of the boy
 q=limb([hip,((hip[0]+knee[0])/2,(hip[1]+knee[1])/2),knee,((knee[0]+foot[0])/2,(knee[1]+foot[1])/2),foot],[68*s,62*s,52*s,46*s,38*s]);w=sk.Path(q);w.offset(5,8);fill(w,'070822',.3,7);vol(q,'2F5C8C',14,10)
 with clip(q):folds([[(knee[0]-40*s,knee[1]-10*s),(knee[0],knee[1]+8*s),(knee[0]+40*s,knee[1]-8*s)]],'2F5C8C',.5,6*s/.5*.6)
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
   dn=sec(1.15,2.03);sy=lerp(-760,508,dn)-lerp(0,1250,sec(2.2,2.95));sx=962+90*sec(2.25,2.95)+120*(1-dn)
   if sy>-700:
    r=('club1',sx+1250,sy-560,sx+4,sy-300,'wrap',2.0,176,-1);reach(*r,grab=(108,2))
    with at(sx,sy):vol(rr(-46,-470,92,330,40),'7A4326',22,16);vol(ov(0,-470,80,66),'8C5030',22,16);vol(rr(-78,-150,156,110,14),'C8963F',20,14);vol(rr(-92,-52,184,54,10),'E2B25C',14,10)
    reach(*r,grab=(108,2),part='fing')
  sprk(40);dark(1-sec(0,.5));return
 if T<6.15:
  G.t=(T-3)/3.15;cam(1,1.22,(-30,10),(0,-10));cambridge()
  F('hans',716,560,.36,.6,only='back',scarf=True,legs=True)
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
 with at(960+jx,520,sc):txt('Der Club',0,0,250,white,'serif',h,sh=.5)
 txt('von Takis Würger',960,672,80,'FFE08A','serifi',ease((q-.7)/.6),sh=.6)
 w=ease((q-.8)/.5)
 with alpha(w):fill(rr(300,822,1320,152,30),'0A0D2C',.80,1);line(rr(300,822,1320,152,30),gold,3,.7)
 txt('Mit Ende. Es geht auch um',960,884,40,'EFE4D2','sans',w);txt('sexualisierte Gewalt, Tötung und Suizid.',960,942,50,white,'sansb',w)
 txt('PLOTFALTER',110,118,40,aqua,'sansb',ease((q-.4)/.8),left=True)
 g=ease((q-.3)/2.9);moth(lerp(1900,1600,g)+70*sin(q*2.3)*(1-g),lerp(860,390,g)+50*sin(q*3.1)*(1-g),lerp(.8,.62,g),22*(1-g)+14,flap=None if g<.98 else .55+.4*sin(q*2)**2)
 sprk(50,'C9CCFF',.4);box(-100,-100,2200,1300,'FFF6E0',0,.9*(1-ease(q/.28)));dark(ease((q-4.3)/.5))
# ---------- 1-6 birthday ----------
def climb(c,k):
 # hold of one hand or foot while climbing down: stays, then moves one step lower
 n=math.floor(c+k);f=c+k-n;return n-k+ease(sat((f-.12)/.62)),sin(pi*sat((f-.12)/.62))
@shot(1)
def s1():
 cam(1.14,1.05,(-150,-70),(-60,40));garden();c=3.1*lerp(G.t,e(0,1),.5);st=112;y=150+st*c-6*sin(c*2*pi);x=326+9*sin(c*2*pi);s=.5
 with L1(.95):
  hl,ml=climb(c,0);hr,mr=climb(c,.5);fl,nl=climb(c,.55);fr,nr=climb(c,.05)
  for d,(q,m) in((-1,(fl,nl)),(1,(fr,nr))):   # legs hug the trunk, soles on the bark
   fy=150+st*q+585;hx=x+d*34;kid(x,y,s,(hx,y+395),(x+d*(104+14*m),lerp(y+470,fy-86,.6)),(x+d*(52+22*m),fy));vol(sm([(x+d*(24+22*m),fy-4),(x+d*(52+22*m),fy-14),(x+d*(80+22*m),fy),(x+d*(78+22*m),fy+30),(x+d*(52+22*m),fy+40),(x+d*(26+22*m),fy+30)]),'E9E4DA',9,7)
  fig('boy',x,y,s,-.8 if c>1.6 else .8,tilt=5*sin(c*2*pi),only='back',legs=False,lean=2.5*sin(c*2*pi),
   L=(206-16*ml,150+st*hl-30,'drape',-62,dict(thumb=1,free=1,z=60)),R=(446+16*mr,150+st*hr-30,'drape',-118,dict(thumb=-1,free=1,z=60)))
 canopy();sprk(30)
@shot(2)
def s2():
 cam(1,1.08,(0,30));garden();k=act(.15,.8);y=412-16*k-3*sin(G.T*2.2);x=1000+5*sin(G.T*1.1)
 F('boy',x,y,.86,lerp(-.7,.5,e(.35,.7)),1.3,2.5*sin(G.T*1.4)+3*k,brow=.5,nod=-.45*k,yaw=.12,shrug=.5*k,lean=-1.5,
  L=(x-150,770-5*k,'fist',52,dict(el=(1.5,.55,-.3),free=1,thumb=1)),R=(x+150,770-5*k,'fist',128,dict(el=(1.5,.55,-.3),free=1,thumb=-1)))
 canopy(5,24,20);sprk(30)
@shot(3)
def s3():
 cam(1.38,1.48,(-330,-318),(130,140));k=act(.35,.95)-act(1.45,1.95)*.62+act(2.15,2.6)*.35;x=404+62*k;y=665;f=[None]
 def boy():
  with L1(.95):f[0]=fig('boy',x,y,.72,1.1-.5*k,.9,4*k,legs=False,gaze=(.75-1.5*e(.45,.6)+1.5*e(.75,.85),.05),brow=.4,yaw=.4,R=(476,872,'drape',188,dict(free=1,grab=(74,0),z=30)))
 garden(1,behind=boy)
 with L1(.95):f[0].arm('R',476,872,'drape',188,free=1,grab=(74,0),z=30,part='fing')
 canopy(8,18,120,0,1.2);sprk(24)
@shot(4)
def s4():
 cam(1.14,1.02,(60,-20),(-10,10));p=e(.1,.95);garden()
 with alpha(p):dusk()
 still('g_trunk',.95,lambda:None)
 with L1(.95):
  x,y,s=800,262,.52;sw=[9*sin(G.T*2.1+k*1.9) for k in(0,1)]
  l=limb([(-400,746),(500,696),(800,678),(1300,616),(1800,496)],[66,54,50,38,18]);br=mixc('63403C','3A2440',p)
  f=fig('boy',x,y,s,lerp(1.3,-1.1,e(.42,.56))+1.4*e(.74,.88),.7*(1-p)+.1,2,legs=False,hide='LR',nod=.15*p,yaw=.15)
  f.arm('L',668,660,'drape',96,grab=(60,0),free=1,thumb=-1);f.arm('R',934,646,'drape',84,grab=(60,0),free=1,thumb=1)
  q=sk.Path(l);q.offset(0,14);fill(q,'120C28',.3,12);vol(l,br,20,15)
  with clip(l):[line(sm([(200+k*170,656+k%3*14),(330+k*170,648+k%3*14),(440+k*170,636+k%3*12)],False),dk(br,.6 if k%2 else 1.35),5,.5,1) for k in range(8)]
  for k,d in enumerate((-1,1)):
   hx=x+d*34;kx,ky=x+d*52,710;fx,fy=x+d*50+sw[k],832
   kid(x,y,s,(hx,644),(kx,ky),(fx,fy))
   with at(fx,fy,1,-sw[k]*.8):vol(sm([(-24,-2),(24,-2),(30,20),(28,42),(-28,42),(-30,20)]),'E9E4DA',9,7);line([(-27,34),(27,34)],'B9A9A0',4,.7)
  f.arm('L',668,660,'drape',96,grab=(60,0),free=1,thumb=-1,part='fing');f.arm('R',934,646,'drape',84,grab=(60,0),free=1,thumb=1,part='fing')
 with alpha(1-.75*p):canopy(3,24,-10);canopy(12,12,1130,4,1.4)
 with alpha(.75*p):canopy(3,24,-10,cs=('2A4560','31506A','4A4470','233A58'))
 box(0,0,1920,1080,'2A1A50',0,.18*p)
@shot(5)
def s5():
 cam(1,1.07,(0,20));dusk();b=act(.05,.7);mx,my=bow(1330,250,.80,-9*b,'mother');bx,by=720,560
 m=F('mother',mx,my,.80,-1.7,.15,2,see=(bx+20,by),lean=-9*b,yaw=-.75,hide='L',nod=.35);f=F('boy',bx,by,.72,1.6,-.05,-3,talk=1,see=(mx,my),yaw=.6,brow=.5,nod=-.35,R=(912,850,'open',-24,dict(mix=ease((G.s-.35)/.42),thumb=-1)))
 h=(lerp(1010,858,b),lerp(820,738,b),'drape',168);A(m,'L',*h,free=1,grab=(70,0));sprk(20,'FFC890')
@shot(6)
def s6():
 cam(1,1.12,(-30,30));dusk()
 with L1(.8):
  rope=lambda u:250+190*u+90*sin(u*pi)*(1-u*.4)+6*sin(G.T*2+u*17-.5)*sin(u*pi)
  line(sm([(300+1260*k/20,rope(k/20)+3) for k in range(21)],False),'2A2348',5)
  for k in range(17):
   u=(k+.5)/17;x=300+1260*u;y=rope(u);fill(pl([(x-22,y),(x+22,y+4),(x+2+4*sin(G.T*3+k),y+48)]),[red,gold,aqua,'B79BFF'][k%4])
  for x in(640,850,1190,1400):chair(x,745,.78,'6A4A48')
  shadow(1010,972,560,36,.5)
  for x in(560,1420):vol(rr(x,860,26,116,4),'5A3E48',7,5)
  shade(520,770,980,30,'FFF3DC','E6CDB8');vol(sm([(520,798,0),(516,880),(540,914),(700,900),(860,918),(1010,900),(1170,918),(1330,900),(1480,914),(1504,880),(1500,798,0)]),'D8C2B8',16,12);[line(sm([(560+k*78,802),(556+k*78,900)],False),'A98A98',8,.4,4) for k in range(12)]
  vol(rr(900,690,220,86,14),'F6E3E4',16,12);vol(rr(900,690,220,28,12),'E77E8C',8,6);oval(1010,778,140,10,'FFFFFF',.7)
  for k in range(8):vol(rr(922+k*25,656,8,36,3),[gold,aqua][k%2],3,2);line(sm([(926+k*25,652),(930+k*25+5*sin(G.T+k),634),(924+k*25,616)],False),'D8D0E8',3,.35,2)
  for x,t in((640,0),(760,14),(1230,-8),(1360,0)):
   with at(x+19,778,1,t):vol(rr(-19,-50,38,50,5),[red,aqua,gold,'B79BFF'][x//10%4],7,5)
 with L1(1.2):fig('boy',400,600,.9,1.2,tilt=-2-5*e(.3,.6),only='back',legs=False,shrug=0,lean=1)
 dark(.22*e(.62,.85));dark(e(.94,1))
# ---------- 7-10 Cambridge ----------
@shot(7)
def s7():
 cam(1,1.12,(20,-10),(0,-10));cambridge();p=G.t;ph=G.T*5.2
 F('hans',lerp(690,752,p),596-34*p+5*cos(2*ph),lerp(.36,.325,p),.7,only='back',scarf=True,legs=True,walk=ph,lean=1.2*sin(ph))
 with L1(1.08):streetlamp(300,1040,1.7);streetlamp(1660,1010,1.45)
 dark(1-sec(0,.45))
@shot(8)
def s8():
 cam(1.02,1.08);club('friends');p=act(0,.7);late=e(.38,.62);hx,hy=960+6*sin(G.T*4),400
 bx,jx=lerp(480,620,p),lerp(1500,1395,p);pat=abs(sin(G.s*5.2))*sat(G.s-.7)
 B=F('billy',bx,322,.76,1.5,1.2,3,see=(hx,hy),talk=.8,yaw=.6,lean=3,hide='R');J=F('josh',jx,316,.76,-1.5,1.1,-3,see=(hx,hy),yaw=-.6,lean=-3,hide='L')
 if p>.5:A(B,'R',1100,618,'drape',66,free=1,grab=(60,0))
 F('hans',hx,hy,.76,turn(.42,-1,.9),.15+1.0*late,2*sin(G.T*3),scarf=True,shrug=.6*late,nod=-.1)
 if p>.5:OH(B,'R',1100,618,'drape',66,free=1,grab=(60,0))
 A(J,'L',1190-24*pat,790,'flat',186,free=1)
@shot(9)
def s9():
 cam(1,1.1);cambridge(0);mx,my=lerp(1950,1370,e(0,.9)),330+70*sin(G.T*2.4)
 F('hans',860,480,1.10,None,-.1-.25*e(.5,.9),-3*e(.2,.8),scarf=True,brow=-.4,see=(mx,my),yaw=.25);moth(mx,my,.62,-20+12*sin(G.T*3));sprk(24,'C9CCFF',.4)
def sil(x,y,arm=0,side=1,seat=0,c='4A2436',ph=0.):
 # one member behind the window: x,y = head. arm 0..1 lifts a glass
 b=4*sin(G.T*1.5+ph);tl=5*sin(G.T*.9+ph*2)
 with at(x,y+b,1,tl):oval(0,0,54,70,c,1,1.5)
 y+=b;fill(sm([(x-126,1060,0),(x-122,y+222),(x-72,y+116),(x-22,y+88),(x-20,y+50),(x+20,y+50),(x+22,y+88),(x+72,y+116),(x+122,y+222),(x+126,1060,0)]),c,1,1.5)
 if arm>=0:
  ex,ey=x+side*(118+16*arm),y+250-60*arm;hx,hy=x+side*(74+44*arm),y+230-250*arm;fill(limb([(x+side*92,y+160),(ex,ey),(hx,hy)],[34,28,19]),c,1,1.5);fill(ov(hx,hy-8,20,22),c,1,1.5)
  with at(hx,hy-34,1,-8*side*(1-arm)):fill(sm([(-22,-52,0),(-26,-16),(0,6),(26,-16),(22,-52,0)]),'8E3A46',.95);line([(0,4),(0,34)],c,5)
@shot(10)
def s10():
 cam(1.05,1.16,(30,-10));mood((.9,-.2),'FFCB7C','0B0E30',.6);still('c_sky',.1,nightsky)
 def wall():
  shade(-200,-60,2320,1400,'2C3670','121741');q=rnd(4)
  for k in range(260):box(q.uniform(-200,2060),q.uniform(-60,1240),q.uniform(40,90),13,q.choice(['36427F','232B62']),2,.5)
  vol(rr(640,120,1010,740,10),'4C588E',14,10);shade(670,150,950,680,'FFE2A0','E8944E')
 still('spywall',.8,wall)
 with L1(.8),clip(rr(670,150,950,680)):
  sil(1150,520,-1,1,1,'6A3442',1);sil(1330,560,-1,1,1,'6A3442',4)
  sil(820,410,e(.18,.42),1,0,ph=0);sil(1010,480,e(.34,.58),-1,ph=2.2);sil(1500,392,e(.27,.52),-1,ph=3.4)
  box(660,790,980,60,'3A1C2C',0,1);[box(670+k*316,150,12,680,'2A2450') for k in(1,2)];box(670,470,950,10,'2A2450')
 with L1(.8):glow(1140,500,900,'FFB868',.3)
 F('hans',340,430,1.0,1.7,-.25,-2,scarf=True,yaw=.7,see=(1140,520),lean=2+2*e(.2,.7),brow=-.4)
# ---------- 11-14 the road ----------
@shot(11)
def s11():
 cam(1.04,1.0);road();x=lerp(-120,1290,lerp(G.t,e(0,1),.35))
 with L1(.8):[box((k*230-G.T*160)%2500-240,800,130,10,'E6DDB8',4,.7) for k in range(11)]
 with L1():car(x,740+1.5*sin(G.T*21),.95)
def warntri(x,y,s=.9,rot=0):
 # x,y = tip
 with at(x,y,s,rot):vol(pl([(-46,80),(46,80),(0,0)]),'E8404F',5,4);fill(pl([(-24,67),(24,67),(0,26)]),'1A1E44');line([(-50,82),(50,82)],'8A2A3A',6)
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
 b=2*sin(G.T*9);f=F('hans',1250,360+b,.84,-1.5,.35,1.5*sin(G.T*5)*.5,hide='LR',legs=False,yaw=-.35,gaze=(-.7,.1));A(f,'R',1400,930,'relax',170)
 with L1():
  glove(560,930+b*.5,1.22,-112);glove(800,884+b*.5,1.35,-74)
 A(f,'L',948,838+b*.5,'hold',178,grab=(84,0),free=1,el=(-1,1,.1))
 with L1():fill(limb([(1790,-20),(1490,470),(1120,1060)],[24,24,24]),'12142E',.95);glow((G.T*700)%2700-300,300,500,'FFD9A0',.25)
@shot(13)
def s13():
 cam(1,1.08,(30,-20));road();hz=((G.T-51.6)*1.7)%1<.55;s=.235;X0,Y0=0,552
 with L1():car(1450,740,.95,hazard=hz,who=2)
 w=ease(G.s/1.15);hx=lerp(1130,690,lerp(sat(G.s/1.15),w,.4));b=ease((G.s-1.15)/.45)-ease((G.s-1.95)/.42);a=-46*b;x,y=bow(hx,Y0,s,a,'father',118*b);ph=gait(1130-hx,'father',s);wk=G.s<1.15
 ft=feet(hx,Y0,s,'father',.62);sc=e(.72,1);wv=ease((G.s-2.3)/.42)
 with L1():
  shadow(hx,1026,90,13,.45)
  if wk:f=fig('father',x,y+7*cos(2*ph)*s,s,-1.7,-.2,yaw=-.8,walk=ph,legs=True,lean=-3,L=(hx-34,Y0+196,'hold',96,dict(free=1,thumb=1)),R=(hx+26-30*sin(ph),Y0+212,'relax',90,dict(thumb=-1)))
  elif wv<=0:
   k=ease((G.s-1.2)/.4);r=ease((G.s-1.85)/.25);f=fig('father',x,y,s,-1.7,-.2,yaw=-.8,legs=True,feet=ft,lean=a,nod=.4*b,L=(lerp(hx-34,hx-112,k-.0)+60*r,lerp(Y0+196,898,k)-90*r,'hold' if r<.4 else 'relax',96+14*k,dict(free=1,thumb=1)),R=(hx+26-30*sin(ph)*(1-k)-36*b,lerp(Y0+212,Y0+290,b),'relax',90+10*b,dict(thumb=-1)))
  else:
   q=G.s*8.5;f=fig('father',hx+6*wv,Y0,s,-1.7,-.3-.4*sc,yaw=lerp(-.8,-.55,wv),legs=True,feet=ft,lean=2*wv+4*sc,brow=.8,gaze=(-1,0),
     L=(hx-lerp(52,96,wv)-16*sin(q)*wv-34*sin(pi*wv),lerp(808,Y0-30,wv)-10*cos(q)*wv,'open' if wv>.3 else 'relax',lerp(110,252,wv)-14*sin(q)*wv,dict(free=1,el=(lerp(.36,1,wv),lerp(1,.6,wv),lerp(-.75,0,wv)),thumb=1)),R=(hx+lerp(26,70,wv)+16*sin(q)*wv+34*sin(pi*wv),lerp(Y0+212,Y0-34,wv)-10*cos(q)*wv,'open' if wv>.3 else 'relax',lerp(90,-70,wv)+14*sin(q)*wv,dict(free=1,el=(lerp(.36,1,wv),lerp(1,.6,wv),lerp(-.75,0,wv)),thumb=-1)))
  tx,ty=(hx-120,934)
  if G.s<1.85:tx,ty=f.hp('L',78,0);ty=min(ty,934)
  warntri(tx,ty,.95,0 if not wk else 6*sin(ph))
  if G.s<1.85:f.arm('L',*((hx-34,Y0+196,'hold',96) if wk else (lerp(hx-34,hx-112,ease((G.s-1.2)/.4)),lerp(Y0+196,898,ease((G.s-1.2)/.4)),'hold',96+14*ease((G.s-1.2)/.4))),free=1,thumb=1,part='thumb')
 g=e(.58,1);glow(-60,760,200+800*g,'FFF4D0',.25+.65*g);beam([(-80,740),(700*g,660),(700*g,900),(-80,800)],'FFF4D0',.25*g,30)
@shot(14)
def s14():
 cam(1.05,1.14,(0,-60),(0,40));road();hz=((G.T-51.6)*1.7)%1<.55;s=.235
 with L1():
  car(1450,740,.95,hazard=hz,who=2)
  if G.s<.30:
   q=(G.s+3.8)*8.5;u=ease(G.s/.26);shadow(690,1026,90,13,.45)   # the waving of shot 13 goes on, then he flinches: arms closer, eyes shut
   fig('father',696+5*u,552,s,-1.7,-.7,yaw=-.55,legs=True,feet=feet(690,552,s,'father',.62),lean=6+5*u,brow=.8,gaze=(-1,0),eyes=1-.8*u,L=(690-96-16*sin(q)*(1-u)+22*u,522-10*cos(q)*(1-u)+26*u,'open',252-14*sin(q)*(1-u)+14*u,dict(free=1,el=(1,.6,0),thumb=1)),R=(760+16*sin(q)*(1-u)-8*u,518-10*cos(q)*(1-u)+30*u,'open',-70+14*sin(q)*(1-u)-14*u,dict(free=1,el=(1,.6,0),thumb=-1)));warntri(570,934,.95);glow(-20,760,1100,'FFF4D0',.95)
  else:
   shadow(600,962,80,11,.5)
   with at(600,958,1.3,0,.42):warntri(0,-62,.95,9)
 box(-100,-100,2200,1300,'FFF8E8',0,sec(.10,.28)*(1-sec(.36,.85)));dark(.30*e(.6,1));dark(e(.94,1))
# ---------- 15-20 the mother, the house ----------
@shot(15)
def s15():
 cam(1,1.12,(0,20));mood((.6,-.8),'FFF0C4','3A3A5E',.42);dark(1-sec(0,.4))
 def wall():
  shade(-200,-200,2320,1450,'E9DDC4','A8968E')
  def v(x,y,w,h):
   shade(x,y,w,h,'8FCBDC','FFE9BC');[bush(x+k*150,y+h-150+20*sin(k*3),110,80,['2F7F6B','3B8F6D'][k%2],k) for k in range(7)];shade(x,y+h-110,w,110,'5FAE74','2F7A60')
   for k in range(26):line(sm([(x+w*.36+k*8,y+h),(x+w*.36+k*8+6*sin(k),y+h-90-20*sin(k*2))],False),'2F8A52',4);(k%3==0) and oval(x+w*.36+k*8+6*sin(k),y+h-96-20*sin(k*2),11,10,'B79BE8')
  window(560,110,800,560,view=v,cols=2,rows=1);curtain(470,40,130,720,'D98A78');curtain(1320,40,130,720,'D98A78')
  shade(-200,790,2320,500,'B98A66','6E4A44');shade(-200,780,2320,14,'E0B890','B98A66');frame(1560,220,190,230,inner='C2D2C6')
 still('kitchen',.6,wall)
 with L1(.9):chair(960,800,1.75,'8A5A44')
 table(830,'B07A56')
 with L1():plate(960,940,1.1);vol(limb([(664,930),(668,1000)],[5,7]),'C9CEDC',4,3);vol(limb([(1254,930),(1250,1000)],[6,7]),'C9CEDC',4,3)
 beam([(600,140),(1340,140),(1700,1100),(300,1100)],'FFF0C0',.16,50);sprk(40,'FFF4D8',.6)
 q=e(.34,1)
 with L1(.7):q>0 and bee(lerp(470,1010,q),lerp(330,430,q)+36*sin(G.T*3.4),.95)
@shot(16)
def s16():
 cam(1,1.12,(-20,20));garden(0)
 def blades(n,x0,dx,lo,hi,sd,top=1):
  q=rnd(sd)
  for k in range(n):
   x=x0+k*dx+q.uniform(-8,8);h=q.uniform(lo,hi);w=14*sin(G.T*1.5+k*.35);line(sm([(x,1150),(x+w*.4,1150-h*.55),(x+w,1150-h)],False),q.choice(['2F8A52','3FA05E','23734A','62B56C']),q.uniform(6,11))
   if top and k%5==0:
    with at(x+w,1150-h):vol(ov(0,0,28,25),'B08AE0',9,7);[line([(0,0),(26*cos(a),24*sin(a))],'D8BEF6',2.4,.7) for a in np.arange(0,6.3,.7)]
 with L1(1.05):
  blades(64,460,13,330,640,5)
  shadow(1500,1016,190,34,.45)
  with at(1500,900,1.08,-7):
   line(sm([(-112,-10),(0,-170),(112,-10)],False),'8A5A34',15);line(sm([(-112,-14),(0,-174),(112,-14)],False),'C08A52',5,.7);oval(0,-8,122,26,'5A3A24')
   for k in range(9):line(sm([(-60+k*13,0),(-66+k*14,-46),(-84+k*20,-84-6*(k%3))],False),['3FA05E','2F8A52','62B56C'][k%3],7)
   vol(sm([(-126,-8,0),(-112,70),(-84,122),(84,122),(112,70),(126,-8,0),(60,12),(-60,12)]),'B98048',20,14);[line(sm([(-122+k*7,14+k*28),(0,34+k*28),(122-k*7,14+k*28)],False),'7E5230',5,.6) for k in range(4)];[line([(-90+k*30,20),(-74+k*25,118)],'DDA868',4,.4) for k in range(7)]
  blades(30,1340,12,90,200,8,0)
 bee(lerp(420,1160,e(0,.7)),500+90*sin(G.T*2.6)-60*G.t,1.7);canopy(6,8,1160,6,1.5);sprk(30);dark(.5*e(.75,1),'1A1B45')
@shot(17)
def s17():
 cam(1,1.06);dining()
 with L1(.9):chair(330,900,1.9);chair(1560,900,1.9)
 k=act(2.3,3.1,0,.03);r=ease((G.s-4.3)/.8);gx=560-70*ease((G.s-3.1)/.7);look=(lerp(1010,gx,ease((G.s-1.9)/.4)*(1-ease((G.s-4.2)/.5))),940)
 x,y=bow(960,360,.76,-2-3*k*(1-r),'hans');f=F('hans',x,y,.76,None,-.6,3*e(.1,.6),see=look,hide='LR',brow=-.5,nod=.62,lean=-2-3*k*(1-r),yaw=-.12*k*(1-r));table(830)
 with L1():plate(985,935,.92,9);glove(gx,930,1.12,-28)
 A(f,'R',1206,966,'relax',192);A(f,'L',lerp(lerp(752,gx+72,k),760,r),lerp(lerp(958,884,k),962,r),'relax' if (k<.5 or r>.4) else 'drape',lerp(12,160,k*(1-r)),free=1,thumb=1)
 with L1():lampglow(960,40,700,'FFCB86',.35)
@shot(18)
def s18():
 cam(1.0,1.14,(0,40));dining();F('hans',1120,470,1.08,-.5,-.9,5*e(0,.6),brow=-.7,eyes=1-.85*(e(.42,.5)-e(.62,.72)),nod=.35+.45*e(0,.5),gaze=(-.35,.8),yaw=-.1,lean=1,shrug=.25)
 dark(.18)
@shot(19)
def s19():
 cam(1.02,1.08);cozy('3E3F6E',1);b=e(.08,.2);hope=e(.18,.3)-e(.62,.8);k=ease((G.s-.5)/.7);hx,hy=1150,752+4*sin(G.T);up=-14*ease((G.s-1.1)/.5)*(1-e(.66,.85))
 f=F('hans',730,360-12*hope,.78,lerp(-1.3,1.0,0)*1 if G.t<.62 else lerp(-1.3,1.2,e(.62,.74)),.1+.6*hope-.55*e(.7,.95),0,scarf=True,hide='R',gaze=(-.5+1.0*e(.62,.74),.1+.7*e(.7,.85)),nod=.55*e(.72,.92),brow=.5*hope,yaw=.15,shrug=.3*hope)
 g=(lerp(960,hx,k),lerp(880,hy+up,k),'wrap',46);A(f,'R',*g,grab=(104,0),free=1,el=(-.6,1,0),thumb=-1)
 with L1():suitcase(hx,1084+up,.95)
 if k>.9:O(f,'R',*g,grab=(104,0),free=1,el=(-.6,1,0),thumb=-1)
 with L1(.5):q=e(.1,.6);glow(lerp(1500,500,q),330,460,'FFF0C0',.8*sin(pi*q))
@shot(20)
def s20():
 cam(1,1.08);dusk(0)
 with L1(.7):
  k=int(G.t*6.2);house(960,430,2.0,'B9A6B8','5E3A5E',lit=0)
  for q,X in enumerate((-140,-30,84)):
   if q>=k:shade(960+X*2,550,116,148,'FFE2A0','FFB45A');glow(960+X*2+58,620,190,'FFC46A',.5)
  shadow(1500,965,160,18,.4);vol(rr(1490,700,20,270,3),'E9DCC4',5,4)
  with at(1500,740,1,-4*back(e(.05,.3))):vol(rr(-170,-70,340,140,8),'FBF3E0',12,9);txt('VERKAUFT',0,22,56,'C93C4C','sansb')
# ---------- 21-26 boarding school ----------
@shot(21)
def s21():
 cam(1,1.1,(0,10));set21();p=G.t;ph=G.T*4.4;s=lerp(.35,.325,p);x=lerp(850,900,p);y=lerp(560,528,p)+6*cos(2*ph)*s;sw=5*sin(ph+.6)
 r=(x+s*268,y+s*(168+184+552),'wrap',88+sw*.6);kw=dict(free=1,thumb=-1)
 f=F('hans',x,y,s,.5,only='back',scarf=True,legs=True,walk=ph,lean=1.5+1.2*sin(ph),R=r+(kw,),front=True)
 with L1():
  hx,hy=f.hp('R',104,0)
  with at(hx,hy,s*1.22,sw):suitcase(0,350,1)
 O(f,'R',*r,**kw)
@shot(22)
def s22():
 cam(1.02,1.07,(20,-20));club('school');k=act(.35,1.0);hx,hy=lerp(850,958,k),lerp(860,742,k)-6*sin(G.T*2.5);a=e(.38,.5);u=e(.62,.76);g=(640,310)
 x,y=bow(600,310,.78,6*k,'gerald')
 h=F('hans',1340,410,.74,lerp(-.4,-1.5,a),-.5+.35*u,3-3*u,see=(lerp(1250,lerp(hx,g[0],u),a),lerp(1000,lerp(hy,g[1],u),a)),yaw=-.3,lean=1.5-1.5*u,shrug=.5-.4*u,nod=.6*(1-u)+.02,brow=.3*u)
 F('gerald',x,y,.78,1.6,.8,3,see=(1340,410),talk=.8,yaw=.6,lean=6*k,R=(hx,hy,'open',-14,dict(thumb=1,free=1)))
def cushion(x,y,s=1,rot=0,dent=0.,side=-1):
 with at(x,y,s,rot):
  j=side*(1-.42*dent);p=sm([(-120,-150,0),(0,-136),(120,-150,0),(108*(1 if side<0 else 1-.42*dent),0),(120,150,0),(0,138),(-120,150,0),(-108*(1 if side>0 else 1-.42*dent),0)]);shadow(10,16,120,150,.35,16);vol(p,'E0A85A',30,22,.5,.5)
  folds([[(-90,-110),(-40,-40),(-10,0)],[(90,110),(40,40),(10,0)]],'E0A85A',.4,8);vol(ov(0,0,13),'A86A34',4,3)
  if dent>.1:
   with clip(p):oval(-96*(1 if side<0 else -1),0,52,64,'8A5628',.55*dent,16);[line(sm([(side*100,-60*d),(side*50,-34*d),(side*20,-52*d)],False),'9A6230',7,.6*dent,3) for d in(-1,1)]
@shot(23)
def s23():
 cam(1.18,1.02,(0,0),(-60,20));cellar();k=act(.5,1.4);y=lerp(900,800,k)
 F('hans',590,390,.74,1.5,-.2,0,see=(1130,lerp(300,y,k)),yaw=.45)
 g=F('gerald',1290,306,.78,-1.6,.6,0,see=(590,390),yaw=-.4,hide='LR');c=.8
 for sd,x in(('R',1330),('L',1120)):
  rr_=lerp(-12,-42,k);a=(x+(74 if sd=='R' else -74)*c,y+70*c,'wrap',rr_ if sd=='L' else 180-rr_);A(g,sd,*a,grab=(80,0),free=1,el=(.9,1.1,.1),thumb=1 if sd=='L' else -1)
  with L1():cushion(x,y,c)
  O(g,sd,*a,grab=(80,0),free=1,el=(.9,1.1,.1),thumb=1 if sd=='L' else -1)
 sprk(40)
@shot(24,25)
def s24():
 cam(1.02,1.08);cellar();n=G.shot==25;ph=(G.s-.15)/.62;k=int(ph) if n and ph>0 else -1;f=ph%1 if n and ph>0 else 0
 def pun(u):return ease((u-.02)/.25) if u<.30 else 1-ease((u-.34)/.42)      # fast out, slower back
 def imp(u):return sat((u-.20)/.08)*(1-ease((u-.30)/.5))
 p=pun(f) if k>=0 else 0;im=imp(f) if k>=0 else 0;side=k%2 if k>=0 else 0;wind=(1-sat(f/.12)) if k>=0 else 0
 up=1 if n else act(.1,1.0);c=.8;y=lerp(800,560,up)
 g=F('gerald',1330+16*im,306+6*im,.78,-1.5,.9,1.5*im,see=(700,440),hide='LR',talk=.6 if not n else .2,yaw=-.35,lean=2+3*im,brow=.3*im)
 for q,(sd,x) in enumerate((('R',1290),('L',1080))):
  q=1-q;hit=im if (side==q and k>=0) else 0;X=x+34*hit;a=(X+(74 if sd=='R' else -74)*c,y+70*c-(12 if q else 0),'wrap',(-42 if sd=='L' else 222)+7*hit);kw=dict(grab=(80,0),free=1,el=(.9,1.1,.1),thumb=1 if sd=='L' else -1);A(g,sd,*a,**kw)
  with L1():cushion(X,y-(12 if q else 0),c,(-5 if q==0 else 5)+7*hit,dent=hit)
  O(g,sd,*a,**kw)
 gd=1 if n else e(.35,.95);st=0 if k<0 else p*(46 if side==0 else 150);x0,y0=560+st,400+10*p+5*sin(G.T*7)*n;tw=p*(.55 if side==1 else -.25)
 x1,y1=bow(x0,y0,.76,3+7*p,'hans')
 h=dict(lean=3+7*p,yaw=.62+tw*.5)
 def fist(q):   # q 0 = far hand (R) on the first cushion, 1 = near hand (L) on the second
  a=p if (k>=0 and side==q) else 0;gx,gy=(x1+(236 if q==0 else 158),y1+(196 if q==0 else 250)+5*sin(G.T*7+q));lx,ly=(x1+(170 if q==0 else -60),y1+470)
  bx,by=lerp(lx,gx,gd),lerp(ly,gy,gd);tx=1080-96*c-78+34*im if q==0 else 1290-96*c-78+34*im
  return lerp(bx,tx,a),lerp(by,y+10,a),'fist',lerp(lerp(60,-66,gd),2,a),dict(free=1,thumb=1,el=(.15,1.3,.1))
 F('hans',x1,y1,.76,1.55,-.1+.5*n,0,see=(1330,lerp(360,520,p)),brow=-.4*n,L=fist(1),R=fist(0),**h)
 sprk(30)
@shot(26)
def s26():
 cam(1,1.12,(0,-30));cellar();a=e(.12,.3);F('hans',830,470,1.08,lerp(-.2,1.2,a),.6*e(.3,.75)-.05,-2*e(.1,.6),gaze=(lerp(-.1,.75,e(.04,.12)),lerp(.8,-.12,e(.04,.16))),nod=.7*(1-a)-.12*a,talk=e(.42,.5)*.9,brow=.5*a,yaw=lerp(0,.3,a),shrug=.2*(1-a));sprk(40)
