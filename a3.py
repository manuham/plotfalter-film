# Der Club V8, shots 48-75
from a2 import *
def bless(f,side,*a,**k):
 # arm with a hand on somebody's shoulder: the arm behind that person, the hand again in front
 A(f,side,*a,**k);return lambda:OH(f,side,*a,**k)
def tieknot(f,s,sw=0,drop=0,ty=790):
 # the club tie around a collar: the knot sits at the neck, the long end hangs and swings a little
 x,y=f.wp(700,ty);y+=drop
 with at(x,y+34*s,s,sw):
  p=sm([(-26,30,0),(26,30,0),(70,560),(0,640,0),(-70,560)]);shadow(16,330,70,320,.35,16);vol(p,'2A5296',16,11)
  with clip(p):[line([(-120,60+k*86),(120,-30+k*86)],gold,22) for k in range(9)]
  k_=sm([(-38,-34,0),(38,-34,0),(27,36,0),(-27,36,0)]);vol(k_,'2F5BA6',10,8);
  with clip(k_):line([(-50,22),(50,-18)],gold,14)
@shot(48)
def s48():
 cam(1.03,1.08,(0,10),(10,20));cozy('4A4470');t=act(.5,1.7,0,.02);p=act(2.4,3.1,.1,.05);b=2*sin(G.T*1.6)
 hx,hy=1230,330;c0=F('charlotte',760,372+b,.74,None,.5,3,see=(hx,hy) if G.t<.8 else (hx,hy),hide='LR',talk=.9,yaw=.75,lean=2)
 h=F('hans',hx,hy,.76,None,.05+.35*e(.6,.9),-2,see=(760,372),yaw=-.35,nod=.35*(1-e(.55,.7)),lean=-1)
 d=lerp(70,0,p)
 with L1():tieknot(h,.60,3*sin(G.T*3)*(1-e(.7,1)),d)
 kx,ky=h.wp(700,790);ky+=d+16
 A(c0,'L',lerp(900,kx-6,t),lerp(860,ky+130+40*sin(G.T*3.1)*(1-p),t),'pinch',lerp(-20,2,t),grab=(120,8),free=1,el=(.1,1.2,.2))
 A(c0,'R',lerp(1000,kx+2,t),lerp(780,ky,t),'pinch',lerp(-20,-10,t),grab=(120,8),free=1,el=(.2,1.2,.1))
@shot(49)
def s49():
 cam(1,1.08,(30,10));cozy('4A4470');k=1-e(.62,.85);q=sin(G.T*3.2);F('charlotte',760,410+3*sin(G.T*1.5),.96,None,.55,3*sin(G.T*1.4),talk=.9 if G.t<.8 else 0,see=(1720,330),yaw=.35,lean=1.5,R=(1010+90*k+14*q,lerp(960,800,k)-14*q,'open',lerp(20,-30,k)-7*q,dict(free=1,el=(.05,1.3,.2))))
 with L1(1.25):fig('hans',1720,330,.98,-.9,only='back',legs=False,lean=-1)
@shot(50)
def s50():
 cam(.96,1.05);mood((-.7,-.8),'FFD493','191A42');still('photowall',.6,lambda:(shade(-200,-200,2320,1450,'6A4A5E','2E1E38'),[line([(k*78-200,-200),(k*78-200,1250)],'7E5A6A',3,.3) for k in range(30)]))
 with L1():
  shadow(980,520,440,470,.5,30);vol(rr(540,40,840,850,8),'C08E44',24,18);box(584,84,752,762,'F0E4CC')
  with clip(rr(624,124,672,682)):
   shade(624,124,672,682,'A8987C','5E5048');[line([(600,400+k*110),(1320,400+k*110)],'D8C8A8',10) for k in range(3)]
   with photo():f=fig('angusYoung',960,360,.84,-.35,.9,-2,hide='LR',legs=False,yaw=-.25);box_arm(f,'L',800,640,'9C3A40');box_arm(f,'R',1108,690,'9C3A40')
   box(584,84,752,762,'C89A5A',0,.20)
  q=e(.2,.8);beam([(620+260*q,60),(740+260*q,60),(980+260*q,900),(800+260*q,900)],'FFFFFF',.10,20)
  vol(rr(690,930,540,96,6),'D9A85A',9,7);[oval(690+540*u,978,5,5,'8A6230') for u in(.03,.97)];txt('Cambridge',960,998,64,'3A2420','serif')
@shot(51)
def s51():
 cam(1.02,1.09,(0,20));cozy('5A3F52',0,1,'lon');l=act(1.7,2.5)-.35*act(3.7,4.4);j=abs(sin(G.T*8.4))*sat(l)*(1-.5*e(.8,1));an=-7*l
 x,y=bow(1360,330,.80,an,'angus');a=F('angus',x,y+7*j,.80,-1.5+.35*l,.3+1.4*l,-6*l-2*j,see=None,gaze=(-.6,.1),hide='LR',talk=l*(G.t<.85),yaw=-.42,lean=an,eyes=1-.35*l)
 h=F('hans',540,368,.74,None,.35+.35*e(.45,.6)-.3*e(.8,1),1,see=(x,y),hide='LR',yaw=.4,lean=1,brow=.4*e(.75,.9));table(830,'8A5A48',1)
 with L1():
  plate(490,964,.86,5);plate(1420,968,.86,5)
  for q in(905,1035):vol(rr(q,740,18,120,4),'F6EEDC',4,3);oval(q+9,718+2*sin(G.T*11+q),9,20+2*sin(G.T*13+q),'FFD98A');glow(q+9,720,170,'FFC870',.6);oval(q+9,866,30,8,'B08040')
 A(h,'L',334,962,'relax',22,free=1);g=(812,926,'wrap',2)
 with L1():glass(812,812,.52,lvl=.8)
 A(h,'R',g[0]-0,g[1],'wrap',4,grab=(104,0),free=1)
 with L1(),clip(rr(700,690,220,190)):glass(812,812,.52,lvl=.8)
 A(a,'R',1580,960,'relax',170,free=1);A(a,'L',1190,955-34*j*l,'flat',8-7*j,free=1)
@shot(52)
def s52():
 cam(1,1.05);mood((-.7,-.7),'FFD9A0','1A1B45',.45);S_=1.62
 for q,(w,c1,c2,n) in enumerate((('angus','8A5A54','3E2638','Angus'),('father','5E7A9A','26345E','Hans’ Vater'))):
  x=480+q*960;k=e(.06+q*.30,.24+q*.30);g=e(.12+q*.30,.36+q*.30);b=abs(sin(G.T*6.5))*k*(1-e(.7,.85))
  with clip(rr(q*960+(8 if q else 0),0,952,1080)):
   shade(q*960,0,960,1080,c1,c2);glow(x-200,200,700,'FFD9A0',.35);fig(w,x,430+8*b,S_,0,.35+1.25*k,-1.5*b,eyes=1-.30*k,legs=False,nod=-.05*k)
   u=S_/1.05;ex=x;ey=432+8*b
   for d in(-1,1):
    for r_ in range(3):
     a0=(r_-1)*.36;X=ex+d*(88+0)*u;Y=ey+2;L0,L1_=16*u,lerp(18,46,g)*u;line(sm([(X+d*L0*cos(a0),Y+L0*sin(a0)*1.5),(X+d*(L0+L1_)/2*cos(a0),Y+(L0+L1_)/2*sin(a0)*1.35-3),(X+d*L1_*cos(a0),Y+L1_*sin(a0)*1.7)],False),'8A4638',6,.75*g,1)
   fill(rr(x-250,930,500,96,48),'0E1130',.66*k,1);txt(n,x,996,64,white,'serif',k)
 h=e(.74,.86);[line(rr(480+q*960-300,432-105,600,210,100),gold,7,.85*h,1) for q in(0,1)]
def doorset(o,inside):
 box(720,150,480,860,'2A1520',6)
 with clip(rr(745,175,430,835,0)):
  inside()
 for d in(-1,1):
  w=215*(1-.86*o);X=745 if d<0 else 1175-w;vol(rr(X,175,w,835,2),mixc('6E3A2C','2A1520',.35*o),14,10);[line(rr(X+w*.14,220+k*390,w*.72,340,2),'9A5E40',6,.8) for k in(0,1)];oval(X+(w-18 if d<0 else 18),600,9,12,'E8B85A')
@shot(53)
def s53():
 cam(1,1.22,(0,0),(0,10));club('door');o=e(.12,.72);st=e(.45,.95);ph=G.T*4.6
 def room():
  shade(745,175,430,835,'FFE2A0','FFB45A')
  for k,(x,h) in enumerate(((835-10*st,470),(950+165*st,455),(1085+30*st,480))):
   with alpha(.86):sil(x,h,.25 if k==0 else -1,1,ph=k*2,c='8A4A3A')
 with L1(.6):doorset(o,room);glow(960,560,900*o+50,'FFCB7C',.6*o)
 p=G.t;F('angus',lerp(560,650,p),440-14*p+4*cos(2*ph),.62,.7,only='back',legs=True,walk=ph,d=1.1,lean=sin(ph));F('hansOpen',lerp(1350,1255,p),462-14*p+4*cos(2*ph+1),.60,-.7,only='back',legs=True,walk=ph+.5,d=1.1,lean=sin(ph+.5))
@shot(54)
def s54():
 cam(1.0,1.09,(0,10));club();k=act(.5,1.7,0,.03)
 F('club4',1700,262,.52,-1.2,.6,-1,d=.8,yaw=-.5,see=None);F('club1',330,286,.56,1.3,.8,2,d=.8,yaw=.5,talk=.6,L=(300,640,'relax',100));F('club3',585,240,.50,.9,.6,-3*sin(G.T*1.4),d=.75,yaw=.4)
 h=F('hansOpen',900,372,.80,lerp(-.2,1.25,e(.3,.55)),lerp(.2,.75,e(.5,.9)),0,yaw=.15,gaze=(lerp(-.2,.7,e(.25,.45)),.12*e(.4,.6)))
 x=lerp(1660,1500,k);f=F('club2',x,330,.80,None,.8,-2,see=(900,372),yaw=-.55,lean=-3*k,hide='LR',talk=.7);tx,ty=lerp(1340,1190,k),lerp(740,640,k)
 with L1():
  with at(tx,ty+6,.60,5*sin(G.T*3)):
   q=sm([(-26,-20,0),(26,-20,0),(72,560),(0,640,0),(-72,560)]);shadow(14,330,70,320,.3,14);vol(q,'2A5296',16,11)
   with clip(q):[line([(-120,40+j*86),(120,-50+j*86)],gold,22) for j in range(9)]
 A(f,'L',tx+4,ty+4,'pinch',188,grab=(118,8),free=1,el=(.3,1.2,.1))
@shot(55)
def s55():
 cam(1.0,1.08,(0,10),(0,10));club();p=act(.35,1.5,.04,.03);pull=act(1.7,2.1,.15,.1);d=lerp(120,0,p);sm_=e(.72,.95)
 h=F('hansOpen',700,300,1.12,turn(.62,.1,1.1),.05+.75*sm_,2-3*sm_,yaw=.18,nod=lerp(.0,-.35,p)*(1-e(.6,.75)),gaze=(lerp(.1,.6,e(.6,.75)),lerp(.7,0,e(.58,.72))),lean=1+1.5*pull)
 with L1():tieknot(h,.95,2.2*sin(G.T*3.4)*(1-.6*p),d,806)
 kx,ky=h.wp(700,806);ky+=d+34
 a=F('angus',1470,236,1.12,None,.75,-3,see=(kx+40,ky-60),yaw=-.72,lean=-2-2*p,hide='LR',nod=.3)
 r=e(.80,.96);lo=(lerp(kx+6,1545,r),lerp(ky+205+46*pull,1230,r));A(a,'R',*lo,'pinch',lerp(196,110,r),grab=(120,8),free=1,el=(.2,1.2,.1));A(a,'L',lerp(kx+10,1225,r),lerp(ky,1290,r),'pinch',lerp(186,92,r),grab=(120,8),free=1,thumb=-1,el=(-.4,1.2,.2))
@shot(56)
def s56():
 cam(1.02,1.07);club();T=G.s;pt=sin(pi*sat((T-.55)/.34))+sin(pi*sat((T-1.05)/.34));hx,hy=1140,372;a=F('angus',650,300,.84,None,-.25,4,see=(hx,hy),hide='R',talk=.9,yaw=.45,lean=3)
 w=(hx+186+8*pt,hy+252-32*pt,'drape',62-9*pt);kw=dict(free=1,z=-60,grab=(60,0),el=(.3,.9,-.2));A(a,'R',*w,**kw)
 F('hansClub',hx,hy,.78,turn(.38,-.1,-1.25),.2-.45*e(.4,.9),-1,yaw=-.12,gaze=(-.5*e(.3,.45),0),lean=.6+.8*pt,shrug=.10*pt)
 OH(a,'R',*w,**kw)
@shot(57)
def s57():
 cam(1,1.10,(20,20));club();s=e(.72,.82);F('angus',800,420,1.08,1.25,-.5,2+2*sin(G.T*2.1)*(1-s),brow=-.9,talk=1-s,gaze=(.7,0),yaw=.35,lean=2,nod=.25*sin(G.T*5)*(1-s)+.12*s)
 with L1(1.25):fig('hansClub',1720,330,1.0,-.9,only='back',legs=False,tilt=-2*e(.5,.8))
@shot(58)
def s58():
 cam(1.12,1.0,(0,0),(20,0));club('door');o=1-ease(sat((G.t-.42)/.36))
 def out():
  shade(745,175,430,835,'3E4E96','161C4E');glow(1080,300,240,'DCE4FF',.35);oval(1090,290,30,30,'F2EEDA')
  for k in range(4):box(735+k*120,560+20*(k%2),104,300,'1A2154');box(752+k*120,600,22,30,'FFC870',4,.8)
  shade(745,860,430,150,'2C3470','141A44');fig('charlotte',960-22*e(.3,.5),420,.50,.1,-.4,2*e(.3,.6),legs=True,brow=.3,L=(905,690,'relax',84),R=(1010,690,'relax',96))
 with L1(.6):doorset(o,out);beam([(760,1010),(1160,1010),(1300,1200),(620,1200)],'9AB0FF',.12*o,20)
@shot(59)
def s59():
 cam(1,1.12,(10,20));club('door')
 with L1(.6):doorset(.0,lambda:None)
 k=act(.8,1.7,0,.02);u=e(.62,.8)
 f=F('charlotte',760,400,.96,lerp(-.1,1.0,u),lerp(.35,-.45,e(.35,.7)),3-3*u,hide='LR',nod=.65*(1-u),gaze=(lerp(.15,.6,u),lerp(.9,.0,u)),eyes=lerp(.8,1,u),yaw=.1)
 ex,ey=800,812-10*k;gr=[('L',ex-160,ey+10,'sheet',18),('R',ex+160,ey+10,'sheet',162)];kw=dict(grab=(70,-10),free=1);[A(f,*q,**kw) for q in gr]
 with L1():envelope(ex,ey,.60,-2)
 [A(f,*q,part='thumb',**kw) for q in gr];mood((-.7,-.8),'FFC87E','170F2C',.52);box(0,0,1920,1080,'C89A5A',0,.13);cap('Jahre zuvor',e(.03,.12)*(1-e(.88,1)),x=1420,y=420,size=80);dark(1-sec(0,.35))
# ---------- 60-68 charlotte and hans ----------
def clasp(h,c,J,w=6,sc=1):
 # two hands that hold each other: Hans' palm below, Charlotte's fingers on it, his thumb above
 kh=dict(grab=(96,4),free=1,el=(-.3,1.2,0));kc=dict(grab=(104,0),free=1,el=(-.3,1.2,0));A(h,'R',*J,'open',-6+w,**kh);A(c,'L',J[0]+8,J[1]-6,'relax',184+w,**kc);O(h,'R',*J,'open',-6+w,part='thumb',**kh)
@shot(60)
def s60():
 cam(1.0,1.1,(0,0),(0,20));dancefloor();p=e(.05,.75);b=3*sin(G.T*1.3);h=F('hans',lerp(610,655,p),350+b,.76,None,.4+.5*p,4*p,see=(1265,390),hide='R',yaw=.42,lean=2*p);c=F('charlotte',lerp(1330,1265,p),388-b,.73,None,.45+.5*p,-5*p,see=(655,350),hide='L',yaw=-.42,lean=-2*p)
 k=act(.8,2.0,0,.02);J=(955,lerp(905,800,k)+3*sin(G.T*2));
 if k>.985:clasp(h,c,J,3*sin(G.T*1.7))
 else:
  A(h,'R',lerp(870,955,k),J[1],'open',-6,grab=(96,4),free=1,el=(-.3,1.2,0));A(c,'L',lerp(1060,963,k),J[1]-6,'relax',178,grab=(104,0),free=1,el=(-.3,1.2,0))
 sprk(30)
@shot(61)
def s61():
 cam(1.0,1.07,(0,0),(0,30));dancefloor();s=.42;T=G.s;seg=T*1.55;n=int(seg);u=ease(sat((seg-n)/.8));X=[0,150,300,190,60,-60,40];q=lerp(X[n],X[n+1],u);x=850+q;gph=lambda w,o:gait(q,w,s,o);dirn=1 if X[n+1]>X[n] else -1
 rise=9*sin(pi*sat((seg-n)/.8));yh,yc=232-rise*.4,268-rise*.4;ln=4*dirn*sin(pi*sat((seg-n)/.8));bx=128
 with L1():
  shadow(x,1062,270,24,.5)
  h=Fig;pc=P('charlotte',x+bx,yc,s*.97,-.75,-2+ln);ph=P('hans',x-bx,yh,s,.75,3+ln)
  J=(x+4,418-rise)
  ph.arm('R',*J,'open',-64,grab=(96,4),free=1,z=-60,el=(.2,1.2,-.2));pc.arm('L',J[0]+3,J[1]-3,'relax',236,grab=(104,0),free=1,z=-60,el=(.2,1.2,-.2))
  rb=(x+bx+4,yc+300,'drape',10);kb=dict(free=1,grab=(60,0),z=40)
  c=fig('charlotte',x+bx,yc,s*.97,-1.4,.55,-5,hide='LR',legs=True,walk=-gph('charlotte',.4),yaw=-.75,lean=-2+ln,eyes=.75)
  h=fig('hans',x-bx,yh,s,1.4,.5,4,hide='LR',legs=True,walk=gph('hans',0),yaw=.75,lean=3+ln,eyes=.85)
  h.arm('L',*rb,free=1,grab=(60,0),z=60,el=(.2,1.2,.2));c.arm('R',x-bx+34,yh+172,'drape',186,free=1,grab=(66,0),z=60,el=(.3,1,.2))
 sprk(30)
@shot(62)
def s62():
 cam(1.04,1.12,(0,10));dancefloor();r=e(.60,.95);h=F('hans',585,345,.86,None,-.1,3,see=(1300,385),talk=1 if .2<G.t<.72 else 0,hide='R',yaw=.42,brow=.4,lean=2);u=e(.55,.7);c=F('charlotte',1345,385,.83,lerp(-1.4,-.5,u),.65-1.25*u,-3+4*u,hide='L',yaw=-.42+.2*u,gaze=(lerp(-.6,.1,u),.75*u),lean=-2+3*u)
 J=(965,812)
 if r<=0:clasp(h,c,J,2*sin(G.T*1.6))
 else:
  A(h,'R',*J,'open',-6,grab=(96,4),free=1,el=(-.3,1.2,0));A(c,'L',lerp(J[0]+8,1140,r),lerp(J[1]-6,1110,r)-20*sin(pi*r),'relax',lerp(184,112,r),grab=(104,0),free=1,el=(-.3,1.2,0))
@shot(63)
def s63():
 cam(1,1.1,(10,20));dancefloor();q=e(.12,.40);l=act(.3,1.3)
 F('hans',520,360,.68,None,-.35-.3*q,1,see=(1150,430),d=.8,yaw=.4,brow=.4,R=(lerp(770,690,l),lerp(700,860,l),'open' if l<.6 else 'relax',lerp(-8,60,l),dict(free=1)))
 k=act(.5,1.5);F('charlotte',1160,430,1.0,lerp(-.6,1.15,q),-.6,5*q,brow=-.4,eyes=1-.92*(e(.45,.53)-e(.72,.8)),gaze=(.35*q,.75*q),nod=.35*q,yaw=lerp(-.2,.35,q),shrug=.35*k,L=(lerp(900,1085,k),lerp(960,800,k),'relax' if k<.5 else 'drape',lerp(80,-30,k),dict(free=1,el=(1,.8,.1),thumb=-1,mix=k)))
@shot(64)
def s64():
 cam(1,1.08);desk('4A3A48',400,150);p=act(.0,1.15,0,.01);r=ease((G.s-1.45)/.55);x=lerp(1950,860,p);R=-4;ex,ey=x+305,600
 h=('charlotte',ex+800+960*r,ey+560+380*r,ex+960*r,ey+380*r,'sheet' if r<.2 else 'relax',1.5,200);kw=dict(grab=(70,-10),fl=1)
 with L1():
  r<.2 and reach(*h,**kw);report(x,570,1.12,R);reach(*h,part='thumb' if r<.2 else None,**kw)
@shot(65)
def s65():
 cam(1,1.08);desk('4A3A48',500,150);k=ease(G.s/.45);p=ease((G.s-.25)/.75);r=ease((G.s-1.25)/.45);x=lerp(2300,1130,p);ex,ey=x+345,600
 h=('charlotte',ex+800+760*r,ey+560+320*r,ex+760*r,ey+320*r,'sheet' if r<.2 else 'relax',1.5,200);kw=dict(grab=(70,-10),fl=1)
 with L1():
  report(lerp(860,480,k),570,1.12,lerp(-4,-8,k));r<.2 and reach(*h,**kw);envelope(x,560,1.25,-2+3*(1-p));reach(*h,part='thumb' if r<.2 else None,**kw)
@shot(66)
def s66():
 cam(1.0,1.14);desk('4A3A48',500,150)
 with L1():envelope(960,lerp(530,500,e(0,1)),lerp(2.5,2.75,G.t),-2);fill(pl([(0,0),(1,1),(1,0)]),white,0)
 glow(lerp(300,1700,G.t),200,500,'FFE9B0',.3);sprk(30)
@shot(67)
def s67():
 cam(1,1.1,(0,10));postwall();u=e(.5,.68);f=F('charlotte',700,350,.86,lerp(.15,-.2,u),lerp(.7,-.05,e(.55,.9)),3-5*u,hide='LR',nod=.6*u,gaze=(lerp(.3,.1,u),lerp(-.1,.95,u)),eyes=1-.25*u)
 j=3*sin(G.T*1.5);gr=[('L',528,764+j,'sheet',8),('R',884,764+j,'sheet',172)];kw=dict(grab=(70,-10),free=1,el=(.8,1.3,.1));[A(f,*q,**kw) for q in gr]
 with L1():envelope(706,756+j,.68,-2)
 [A(f,*q,part='thumb',**kw) for q in gr];cap('Charlotte mit 19',e(.02,.12)*(1-e(.9,1)),x=1390,y=330,size=84)
@shot(68)
def s68():
 # told only through her, a table, the letter and the closing light
 cam(1.0,1.16,(0,-20),(0,20));mood((.8,-.3),'9FB0E8','080A22',.66)
 def wall():shade(-200,-200,2320,1450,'1E2450','080A20');window(1240,60,420,640,('1E2A66','5464AC'),view=spires);shade(-200,930,2320,400,'1A1C40','080A1C')
 still('night68',.5,wall,3)
 beam([(1240,60),(1660,60),(1240,1150),(300,1150)],'9FB4FF',.16,40)
 with L1(.9):
  for x in(1300,1640):vol(rr(x,880,26,260,4),'2A2038',7,5)
  shade(1230,836,520,26,'5A4860','3E3048');shade(1230,860,520,30,'2E2238','241A30');oval(1470,838,120,12,'05061A',.55,6)
  with at(1470,812,.40,0,.20):envelope(0,0,1,-6)
 br=2.5*sin(G.T*1.1);t=e(.42,.56);f=F('charlotte',730,412+br,.94,lerp(.85,-.75,t),-.75,6*t+2*sin(G.T*.6),hide='LR',eyes=1-.92*(e(.30,.36)-e(.44,.52))-.2*e(.7,1),brow=-.6,nod=.35+.3*t,gaze=(lerp(.5,-.35,t),.55),yaw=lerp(.12,-.10,t),shrug=.5+.1*sin(G.T*1.1))
 A(f,'R',668,824+br,'drape',196,free=1,el=(.2,1.2,.2));A(f,'L',790,846+br,'drape',-18,free=1,el=(.2,1.2,.2))
 for k in range(7):
  p=sat(G.t*1.3-k*.1);x=1000+k*120+60*p;y=240+(k*83)%420+120*p;fill(pl([(x,y),(x+30,y-20),(x+44,y+16),(x+12,y+30)]),'C9D2FF',.28*sin(pi*p),1)
 dark(.35*e(.7,1))
# ---------- 69-75 the second letter ----------
def slot(k,r):return -150+k*226+103,-120+r*204+120
@shot(69)
def s69():
 cam(1.02,1.10,(0,30),(0,10));postwall();dark(.12);sx,sy=slot(5,3);q=e(.35,.6)   # the still empty hole where the second letter lies in 70
 with L1(.8):glow(sx,sy,190,'FFD98A',.35*q);line(rr(sx-104,sy-122,208,186,8),gold,6,.75*q,1)
 u=e(.12,.3)*(1-e(.42,.5))+e(.55,.66);F('charlotte',520,430+2*sin(G.T*1.3),.96,lerp(.6,1.5,u),-.25,0,brow=-.2,gaze=(lerp(.2,.75,u),lerp(.1,.3,u)),yaw=.45,lean=1+1.5*u)
 cap('Vor Hans’ Ankunft',e(.03,.12)*(1-e(.88,1)),x=1330,y=870,size=72)
PX,PY=120,40
@shot(70)
def s70():
 p=e(0,.75);X,Y=slot(5,3);cam(1.0,1.95,(0,PX),(0,-20+PY));postwall();r=ease((G.s-1.75)/.75)
 hq=('charlotte',lerp(1560,1440,r),1130,lerp(1390,1172,r),lerp(900,612,r),'sheet',.60,200);hk=dict(grab=(70,-10),fl=1)
 with L1():r>0 and reach(*hq,**hk)
 with L1(.8):
  glow(X,Y,260,'FFD98A',.5*e(.3,.6));envelope(X,Y,.3,-3+2.5*sin(G.T*2.4)*e(.35,.5)*(1-e(.66,.76)),'D8E6FA')
 with L1():r>0 and reach(*hq,part='thumb',**hk)
@shot(71)
def s71():
 cam(1.92,1.98,(10,10),(-20,-20))
 with alpha(1):postwall()
 q=act(.1,1.45,.05,.02);dark(.45*q)
 G.C.save();z=1/1.95;X,Y=960,540
 with L1():
  with at(960-10,540+20,z):
   s=lerp(.60,1.55,q);y=lerp(14,-20,q);R=lerp(-3,-2,q);k=act(1.2,1.9,0,.02);wx=280*s
   fr=dict(grab=(70,-10),fl=1);h1=('charlotte',wx+520,1000,wx-6,y+60*s,'sheet',lerp(1.15,1.5,q),200);h2=('charlotte',-wx-560,1000,lerp(-wx-420,-wx+6,k),lerp(700,y+74*s,k),'sheet',1.5,-20)
   reach(*h1,**fr);k>0 and reach(*h2,grab=(70,-10));envelope(0,y,s,R,'D8E6FA');reach(*h1,part='thumb',**fr);k>.9 and reach(*h2,grab=(70,-10),part='thumb')
 G.C.restore()
@shot(72)
def s72():
 cam(1.02,1.09,(20,40),(0,10));library();u=e(.58,.72);w=1-e(.5,.58);wx=15*sin(G.T*9)*w
 f=F('student',1220,380,.80,lerp(-.35,-1.35,u),.35+.5*e(.7,.9),lerp(4,-2,u),hide='LR',nod=.6*(1-u),gaze=(lerp(.1,-.6,u),lerp(.95,0,u)),eyes=lerp(.75,1,u),yaw=-.2,lean=-1.5);table(840)
 with L1():
  with at(1190,966,1,0,.62):sheetp(0,0,460,250,-3);[line(sm([(-190,-80+k*34),(-100,-86+k*34),(0,-78+k*34),(150-60*(k%2),-84+k*34)],False),'2B3366',5,.8) for k in range(4)];end()
  greenlamp(1640,780,1.1)
 px,py=1236+wx+30*G.t,956;A(f,'L',1050,968,'relax',12,free=1);A(f,'R',px+2,py,'pen',200,grab=(118,6),free=1)
 with L1():line([(px-14,py+12),(px+46,py-70)],'E5A02E',11);line([(px-14,py+12),(px-8,py+4)],ink,9)
 O(f,'R',px+2,py,'pen',200,grab=(118,6),free=1,part='thumb')
 with L1(1.25):fig('charlotte',330,330,1.0,1.0,only='back',legs=False,lean=1.5*e(.3,.7));dark(.06)
def nacht(x,y,size,c,a=1.,hl=0.):
 # the word as Josh writes it: the N begins with a long hook, the t has a long bar that rises. x = left edge
 k=size/100;w=txt('Nacht',x,y,size,c,'hand',a,left=True)
 line(sm([(x-26*k,y-46*k),(x-30*k,y-70*k),(x-8*k,y-84*k),(x+14*k,y-72*k)],False),c,8.5*k,a);line(sm([(x+w-62*k,y-50*k),(x+w-10*k,y-58*k),(x+w+58*k,y-76*k)],False),c,8*k,a)
 if hl>0:
  for u,X,Y,rx,ry in((sat(hl*2),x+2*k,y-42*k,60*k,68*k),(sat(hl*2-1),x+w-4*k,y-50*k,74*k,56*k)):
   if u>0:line(sm([(X+rx*cos(-2.2+q*u*6.5/24),Y+ry*sin(-2.2+q*u*6.5/24)) for q in range(25)],False),'E0475C',9*k,.9)
 return w
def handletter(x,y,rot,c,ic,sl,seed,a=1,hl=0,s=1):
 # the invitation, written by hand. The word Nacht comes back in shot 122
 sheetp(x,y,660,470,rot,c,s);txt('Einladung',-270,-138,58,ic,'hand',a,left=True);w=txt('Eine',-270,-34,58,ic,'hand',a,left=True);nacht(-270+w+48,-34,66,ic,a,hl);txt('im Pitt Club',-270,64,62,ic,'hand',a,left=True);line(sm([(-268,96),(-100,104),(60,92),(150,82)],False),ic,5,a)
 for k in range(2):line(sm([(-270+j*48,146+k*42+6*sin(j*2.1+seed+k)+5*sin(j*.7)) for j in range(9-4*k)],False),ic,4,.55*a)
 seal(240,150,.76);end()
@shot(73)
def s73():
 cam(1,1.08);desk('4A3444',900,100);p=act(.1,1.1,0,.02);q=act(1.2,2.3,0,.02)
 with L1():
  for k,(X,Y,t,t0,c,ic,a) in enumerate(((560,530,p,1.25,'F8EED6','2B3366',-4),(1330,560,q,2.45,'DCE8FA','2B3366',4))):
   if t<=0:continue
   r=ease((G.s-t0)/.6);y=lerp(1560,Y,t);hx,hy=X+(-140 if k==0 else 150),y+226;h=('charlotte',hx+(-200 if k==0 else 220),hy+800+500*r,hx+0*r,hy+620*r,'sheet' if r<.1 else 'relax',1.45,-84 if k==0 else -96);kw=dict(grab=(70,-10),fl=1 if k==0 else -1)
   r<.1 and reach(*h,**kw);handletter(X,y,a,c,ic,1,k*3);r<1 and reach(*h,part='thumb' if r<.1 else None,**kw)
@shot(74)
def s74():
 cam(1.02,1.07,(0,20));office();k=act(.1,1.05,0,.02);r=ease((G.s-1.3)/.5);x,y=bow(600,366,.74,4*k*(1-r),'charlotte')
 a=F('alex',1340,330,.76,None,-.3,-2,see=(lerp(760,980,k),940),hide='LR',brow=-.3,yaw=-.45,nod=.5,lean=-2);c=F('charlotte',x,y,.74,None,-.25,2,see=(1340,330),hide='LR',yaw=.5,lean=4*k*(1-r));table(820)
 lx=lerp(830,1010,k)
 with L1():
  lamp(1720,690,1.0);lampglow(1720,710,640)
  for dx,dy,cc,ro in((90,-16,'F3E6C8',5),(0,8,'D8E6FA',-4)):
   with at(lx+dx,944+dy,.44,0,.30):envelope(0,0,1,ro,cc)
 A(c,'L',470,962,'relax',16,free=1);A(c,'R',lerp(lx-92,lx-270,r),lerp(944,962,r),'flat',lerp(0,10,r),free=1);A(a,'L',lerp(1270,1200,r),958,'relax',178,free=1);A(a,'R',1500,966,'relax',188,free=1)
@shot(75)
def s75():
 cam(1,1.12,(0,20));office();u=e(.42,.56);w=e(.56,.68);f=F('hans',820,420,1.02,lerp(-.2,1.3,u),-.35,3*u,brow=lerp(-.2,.5,u)-.7*w,nod=.65*(1-u),gaze=(lerp(.1,.75,u),lerp(.95,-.05,u)),eyes=lerp(.72,1.08,u),yaw=.1+.15*u,hide='R')
 y=900+60*e(.6,.9);g=(980,y+20,'sheet',-24);kw=dict(grab=(70,-10),free=1,el=(-1,1,.1));A(f,'R',*g,**kw)
 with L1(),at(1090,y-70,.56,-8):envelope(0,0,1,0,'D8E6FA')
 A(f,'R',*g,part='thumb',**kw);sprk(20)
