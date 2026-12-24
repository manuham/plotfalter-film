# Der Club V8, shots 104-137
from a4 import *
def lon(o=1):
 # a clock tower behind the window says: London
 with L1(.45),clip(rr(766,40,388,560,0)):
  c='1B2150';box(1040,250,64,360,c);box(1032,240,80,16,c);fill(pl([(1034,240),(1072,130),(1110,240)]),c);line([(1072,132),(1072,96)],c,5);oval(1072,292,25,25,'FFE9B0',o);line([(1072,292),(1072,276)],c,4);line([(1072,292),(1084,298)],c,4);glow(1072,292,70,'FFDFA0',.4*o);[box(1056,340+k*52,10,26,'FFD27A',0,.6) or box(1078,340+k*52,10,26,'FFD27A',0,.6) for k in range(4)]
  box(766,221,388,10,'2B1E33');box(766,408,388,10,'2B1E33')
def newsp(x,y,rot=0,sy=.6):
 with at(x,y,1,0,sy):sheetp(0,0,360,250,rot,'E9DFC8');txt('ZEITUNG',0,-70,56,'2A2438');line([(-150,-52),(150,-52)],'2A2438',4);lb(-150,-34,140,6,24,'8E8290');box(14,-34,136,92,'8A7E8C',3);end()
@shot(104)
def s104():
 cam(1.0,1.08,(0,-10),(0,20));office();T=G.s;k=act(.55,1.5,.03,.02);vx,vy=lerp(1010,660,k),930
 a=F('alex',470,336,.78,None,-.15,0,see=(1390,350) if G.t>.4 else (vx,900),yaw=.4,lean=2.5*(1-k)+1,hide='LR',talk=.9,brow=-.55)
 c=F('charlotte',985,410,.66,None,-.55,2,see=(vx,900) if G.t<.55 else (470,330),yaw=-.15,lean=2.5*k,L=(905,770,'drape',10,dict(free=1)),R=(1060,752,'drape',190,dict(free=1)));h=F('hans',1470,352,.78,None,-.35,0,hide='LR',see=(470,340),yaw=-.42,lean=-2-1.5*k,brow=-.4);table(830)
 with L1():newsp(330,960,-7)
 kw=dict(grab=(104,0),free=1);g=(vx,vy+4,'wrap',6);refl_=0
 with L1():refl(vx,980,180);shadow(vx,974,56,9,.5,6)
 A(a,'R',*g,**kw)
 with L1():vial(vx,vy,.80,0,.08,0)
 O(a,'R',*g,**kw);A(a,'L',300,962,'flat',20,free=1);A(h,'L',1290,958,'fist',184,free=1);A(h,'R',1600,966,'relax',165,free=1)
@shot(105)
def s105():
 cam(1,1.12,(0,20));office();u=e(.10,.28);v=e(.72,.86);F('alex',860,450,1.08,lerp(-.3,1.35,u),-.4,3*u,talk=.85 if G.t<.70 else 0,brow=-.6-.3*v,gaze=(lerp(0,.6,u),.05),yaw=lerp(0,.35,u),lean=1.5*u,nod=.12*sin(G.s*5)*(G.t<.7))
 with L1():lampglow(1700,300,800)
@shot(106)
def s106():
 # Angus says the names quietly, Hans writes them down one under the other
 cam(1.02,1.09,(0,10),(0,20));club();T=G.s;h=F('hansBow',620,366,.80,None,.1,2,hide='LR',see=(1290,340) if T<.7 or T>2.9 else (820,960),yaw=.35,lean=2);x,y=bow(1300,322,.86,-6,'angus');a=F('angus',x,y,.86,None,.25,-4,hide='LR',see=(620,366),yaw=-.5,lean=-7,talk=.9 if T<3 else 0);table(850)
 n=4;u=sat((T-.45)/2.6)*n;i=min(n-1,int(u));f=sat((u-i)/.62);tr=ease((u-i-.62)/.38) if i<3 else 0;W_=(170,138,186,150);px,py=800,960
 with L1():
  glass(276,846,.42,'C07A3A',.5);glass(1640,846,.42,'C07A3A',.5)
  with at(px,py,1,0,.66):
   sheetp(0,0,360,300,-3)
   for k in range(n):
    q=1 if k<i else f if k==i else 0
    if q>0:
     with clip(rr(-150,-130+k*62,W_[k]*q,60,0)):scrawl(-145,-96+k*62,W_[k]*1.05,1,34,'2B3366',5+k*3);
     line([(-156,-98+k*62),(-164,-98+k*62)],'2B3366',7)
   end()
 ex,ey=px-145+W_[i]*f*(1-tr)+6,py+(-96+(i+tr)*62)*.66+3*sin(T*24)*(0<f<1)-22*sin(pi*tr);A(h,'L',446,968,'relax',18,free=1);kw=dict(grab=(118,6),free=1,el=(1.5,.7,.1));A(h,'R',ex,ey,'pen',202,**kw)
 with L1():line([(ex-12,ey+10),(ex+44,ey-66)],ink,11);line([(ex-12,ey+10),(ex-7,ey+3)],gold,8)
 O(h,'R',ex,ey,'pen',202,part='thumb',**kw);A(a,'L',lerp(1180,1155,.5+.5*sin(T*2.4)),968,'flat',8,free=1);A(a,'R',1470,972,'relax',150,free=1)
@shot(107)
def s107():
 cam(1.02,1.1,(0,15));club();k=act(.35,1.35,0,.02);T=G.s;hx,hy=1140,384;u=e(.45,.62);a=F('angus',640,310,.88,None,.75,3,hide='R',see=(hx,hy),yaw=.45,lean=3,nod=.1*sin(T*2))
 pt=sin(pi*sat((T-.45)/.32))+sin(pi*sat((T-.95)/.32));w=(hx+186+8*pt,hy+262-34*pt,'drape',62-9*pt);kw=dict(free=1,z=-60,grab=(60,0),el=(.3,.9,-.2));A(a,'R',*w,**kw)
 F('hansBow',hx,hy+6*sin(pi*sat((T-1.1)/.4)),.82,lerp(-1.2,.35,u),lerp(.45,-.25,u),2*u,yaw=-.1,gaze=(lerp(-.6,.15,u),lerp(0,.95,u)),nod=.6*u,eyes=1-.2*u,shrug=.12*pt);OH(a,'R',*w,**kw)
@shot(108)
def s108():
 cam(1.0,1.07,(0,10));cozy('4A3A4E',0,1,'lonoff');lon();p=act(-.3,1.0,0,.0);x,y=bow(lerp(330,500,p),lerp(300,306,p),.82,8*e(.5,.8),'alex')
 a=F('angus',1330,420,.76,None,-.15,0,hide='LR',see=(x,y),yaw=-.35,nod=-.15);al=F('alex',x,y,.82,None,-.5,0,brow=-.6,see=(1330,420),yaw=.45,lean=8*e(.5,.8),hide='LR');table(830)
 with L1():lamp(1700,700,1.0);lampglow(1700,720,640);tilt_=0
 A(al,'L',lerp(300,390,p),962,'flat',16,free=1);A(al,'R',lerp(640,720,p),956,'flat',8,free=1)
 A(a,'L',1165,958,'relax',10,free=1);A(a,'R',1480,962,'fist',176,free=1)
@shot(109)
def s109():
 # told only through the two faces
 T=G.t
 if T<.44:
  G.t=T/.44;cam(1.0,1.08,(0,-10));cozy('4A3A4E',0,1,'lonoff');lon();u=e(.55,.85);F('alex',560,350,.86,1.3,-.5,1,talk=.8,brow=-.45,yaw=.4,gaze=(.55,.05),lean=1.5);F('angus',1390,372,.86,lerp(-1.4,-.4,u),-.35-.2*u,3*u,brow=-.3+.4*u,yaw=-.35,gaze=(lerp(-.6,-.1,u),lerp(0,.85,u)),nod=.45*u,lean=2*u)
 else:
  G.t=(T-.44)/.56;cam(1.0,1.2,(0,-10));cozy('2E2A44',0,1,'lonoff2');q=e(.62,.72)-e(.84,.92);F('alex',900,470,1.14,.75,-.75,-2,talk=.75*(1-e(.58,.66)),brow=-.3,eyes=1-.92*q,gaze=(.55,.0),yaw=.2)
  dark(.22+.10*G.t)
  with L1(1.3):fig('angus',1830,430,1.12,-.9,only='back',legs=False,tilt=5*e(.5,.8))
 G.t=T
def spec(x,y,s):
 # round glasses for a man in the old picture
 for d in(-1,1):line(ov(x+d*66*s,y+6*s,46*s,42*s),'4A3428',6*s)
 line([(x-20*s,y),(x+20*s,y)],'4A3428',6*s)
@shot(110)
def s110():
 cam(1.0,1.14);mood((-.7,-.8),'FFD493','170F2C');still('photowall2',.6,lambda:(wood(-200,-200,2320,1450,'4E2A2E',60,3,True)))
 with L1():
  shadow(980,560,760,420,.5,30);vol(rr(190,110,1540,800,8),'C08E44',24,18);box(236,156,1448,708,'F0E4CC')
  with clip(rr(276,196,1368,628)),photo():
   shade(276,196,1368,628,'B09C7C','55463E')
   for w,x,y,s,a,ex in(('club4',420,440,.60,.5,'g'),('billyClub',700,414,.60,.2,''),('club3',1250,418,.60,-.3,'m'),('fatherClub',1520,450,.60,-.5,''),('angusClub',965,470,.72,-.1,'')):
    fig(w,x,y,s,a,.3,legs=False)
    if ex=='g':spec(x+8,y,s)
    if ex=='m':vol(sm([(x-46*s,y+92*s),(x-6*s,y+70*s),(x+34*s,y+92*s),(x+20*s,y+98*s),(x-6*s,y+88*s),(x-34*s,y+98*s)]),'3A2A2A',4,3)
   box(276,196,1368,628,'C08E4A',0,.34);[oval(300+(k*211)%1330,210+(k*97)%600,3,3,'F4E4C0',.5) for k in range(26)]
  k=e(.35,.65);line(sm([(965+205*cos(-1.9+q*k*6.6/30),500+255*sin(-1.9+q*k*6.6/30)) for q in range(31)],False),'E0475C',9,sat(k*8))
  vol(rr(640,916,640,96,6),'D9A85A',9,7);[oval(640+640*u,964,5,5,'8A6230') for u in(.03,.97)];txt('Vor vierzig Jahren',960,983,56,'3A2420','serif');beam([(300,110),(560,110),(1000,910),(700,910)],'FFFFFF',.09,20)
@shot(111)
def s111():
 cam(1.0,1.12);cozy('4A4470');table(560);T=G.s;p=act(1.55,2.9,.03,.01);k=ease((T-.35)/.9)
 with L1():
  lamp(1700,430,1.1);lampglow(1700,450,760)
  # a small framed picture: this is her home
  vol(pl([(250,640),(330,560),(350,650)]),'5E3A34',5,4);vol(rr(140,500,240,290,6),'C08E44',12,9);box(162,522,196,246,'F6EEDC')
  with clip(rr(174,534,172,222)),photo():shade(174,534,172,222,'9CD0D8','E9DDA8');fig('angus',228,626,.22,.6,1.1,3,legs=False);fig('charlotteK',300,680,.22,-.4,1.2,-3,legs=False)
  with at(620,870,1,0,.62):envelope(0,0,.72,-10)
  y=lerp(850,540,p);sy=lerp(.62,1,p);R=lerp(-7,2,p);x=lerp(1010,980,p);wx,wy=x+246*lerp(.95,1,p),y+70*sy
  h=('angus',2200,1180,lerp(2150,wx,k),lerp(1080,wy,k),'sheet',1.45,194);kw=dict(grab=(70,-10),fl=1);k>0 and reach(*h,**kw)
  with at(x,y,1,0,sy):report(0,0,.86,R)
  k>.98 and reach(*h,part='thumb',**kw)
@shot(112)
def s112():
 # he reads; we see the back of the sheet and his face over it. Then the sheet sinks
 cam(1,1.12);cozy('4A4470');T=G.s;k=e(.42,.62);rd=.35*sin(T*5)*(1-k);f=F('angus',930,370,.96,.05,-.25-.75*k,3*k,hide='LR',brow=-.35+1.0*k,eyes=lerp(.7,1.12,k),nod=.65*(1-k),gaze=(rd,lerp(.95,.05,k)))
 y=lerp(905,990,k)+3*sin(T*14)*k;gr=[('L',758,y-20,'sheet',14),('R',1112,y-20,'sheet',166)];kw=dict(grab=(70,-10),free=1);[A(f,*q,**kw) for q in gr]
 with L1():
  sheetp(935,y,400,520,-1.5+1.5*sin(T*11)*k,'E9EBE8')
  with at(0,0,1,0,1):[box(-150+(0 if j%5<4 else 120),-170+j*36,(300 if j%5<4 else 180),4,'9AA2B0',2,.22) for j in range(10)]
  fill(rr(92,-238,44,44,6),teal,.16);fill(pl([(-200,250),(-200,200),(-150,252)]),'D4D8D6',.9);end()
 [A(f,*q,part='thumb',**kw) for q in gr]
@shot(113)
def s113():
 # his hand lies on his own chest; between the two there is air
 cam(1.02,1.08);cozy('4A4470');k=act(.5,1.4);r=e(.45,.75);F('charlotte',lerp(1360,1420,r),384+2*r,.80,lerp(-1.3,-.9,r),-.7,-3,yaw=-.35,gaze=(-.6,.0),lean=3*r,brow=.2,L=(1290+40*r,900,'relax',60),R=(1500+40*r,905,'relax',120));a=F('angus',600,360,.86,1.3,-.75,6,talk=.75 if G.t<.85 else 0,brow=.2,yaw=.35,gaze=(.55,.35*e(.6,.8)),nod=.2+.3*e(.6,.8),lean=1.5,hide='R')
 A(a,'R',lerp(800,640,k),lerp(1000,780,k),'flat',lerp(110,196,k),free=1,grab=(60,0),el=(lerp(.35,.8,k),1,.1))
 with L1():lampglow(200,700,600,a=.3)
@shot(114)
def s114():
 cam(1,1.18,(0,20));cozy('2E3058',0);t=G.t;q=e(.62,.72);F('charlotte',1040,450,1.12,-1.35,-.7,2*sin(G.T*.8)-2*q,talk=.85*(1-e(.66,.74)),brow=.4-.5*q,yaw=-.35,gaze=(-.62,.05),lean=-1.5);dark(.10)
 with L1(1.25):fig('angus',190,470,1.18,.85,only='back',legs=False,tilt=5*e(.55,.85))
# ---------- 115-124 the lake, the word ----------
@shot(115)
def s115():
 cam(1.0,1.1,(-40,40));lake()
 bx=700+20*G.T%600 if 0 else 560+26*G.s
 with L1(.45):
  with at(bx,672+3*sin(G.T*1.4),.62,2*sin(G.T)):fill(sm([(-130,30),(0,20),(140,30),(60,44),(-70,44)]),'BFF0EE',.6,3);fill(pl([(0,-20),(0,-240),(130,-30)]),'FFF8E8');fill(pl([(-10,-20),(-10,-200),(-84,-30)]),'F2D9B8');line([(-5,-10),(-5,-250)],'6A4A38',6);vol(sm([(-120,-10,0),(130,-10,0),(90,28),(-80,28)]),'A85A3E',8,6);[line([(-90+q*26,44+q*7),(80-q*20,44+q*7)],'FFF8E8',4,.5) for q in range(3)]
 terrace();F('charlotte',1235,470,.36,-.7,only='back',d=.95,legs=True,tilt=2*sin(G.T*.8));F('hans',1440,440,.375,-1.0,only='back',d=.95,legs=True);olive();cap('Gardasee',sec(.5,.9)*(1-e(.88,1)),x=1560,y=210,size=84);dark(1-sec(0,.5))
@shot(116)
def s116():
 cam(1.0,1.07,(0,0),(0,10));lake();terrace();T=G.s;p=act(.5,1.7,0,.02);q=act(1.9,3.3,0,.02);b=F
 c=F('charlotte',560,378,.78,None,-.2,1,hide='LR',see=(760,900) if T<3 else (1100,930),yaw=.35,nod=.4);h=F('hans',1330,346,.80,None,.05,-1,hide='LR',talk=.7 if 1<T<4 else 0,see=(600,380) if T<1.7 else (1090,930) if T<3.4 else (560,378),yaw=-.38,lean=-1.5);table(850,'C89A72')
 with L1():glass(1660,860,.36,'E8B45A')
 ex,ey=640,940;gl_=('L',ex-150,ey+8,'sheet',16);gr=('R',lerp(ex+90,ex+136,p),lerp(ey-20,ey-150,p),'sheet',lerp(190,176,p));kw=dict(grab=(70,-10),free=1);A(c,*gl_,**kw);A(c,*gr,el=(1.4,.8,.1),**kw)
 with L1():
  sheetp(ex+10,lerp(ey+4,ey-104,p),300,200,-3-3*p,'F8EED6');lb(-120,-60,240,4,28,'5A5A86');end()
  p<1 and None;envelope(ex,ey+16,.58,-4,sealed=0) if 0 else envelope(ex,ey+16,.58,-4)
 A(c,*gl_,part='thumb',**kw);A(c,*gr,part='thumb',el=(1.4,.8,.1),**kw)
 nx,ny=lerp(1130,1075,q),lerp(812,940,q)-26*sin(pi*q);g=('L',nx+60,ny+6,'sheet',lerp(200,186,q));A(h,*g,el=(-.7,1,.1),**kw)
 with L1():
  if 1:
   with at(nx,ny,1,lerp(-20,-5,q),lerp(1,.7,q)):sheetp(0,0,190,130,0,'FBFBF6');lb(-70,-34,140,3,30,'5A5A86');end()
 A(h,*g,part='thumb',el=(-.7,1,.1),**kw)
 A(h,'R',1500,966,'relax',165,free=1);olive()
def libnote(x,y,s,rot,u=(1,1,1),hl=0,lo=0):
 # the slip from the reading room: first line Hans, then Josh. u = how much of each line is written
 sheetp(x,y,820,520,rot,'FBFBF6',s);L=[(-350,-140),(-350,-10),(-350,140)];P_=None
 def part(i,w,fn):
  if u[i]>0:
   with clip(rr(L[i][0]-30,L[i][1]-120,30+(w+40)*u[i],180,0)) if u[i]<1 else at(0,0):fn()
 part(0,520,lambda:txt('Wie war die Feier?',*L[0],58,'7A4A2E','script',left=True))
 part(1,470,lambda:txt('Frag nicht mich.',*L[1],64,'1C2258','hand',left=True))
 def l3():w=txt('Es war deine',*L[2],64,'1C2258','hand',left=True);nacht(L[2][0]+w+62,L[2][1],78,'1C2258',1,hl)
 part(2,700,l3);end()
def sundesk():
 mood((.7,-.8),'FFF0C0','2A3A5E',.42)
 def fn():
  shade(-200,-200,2320,1450,'D2A67C','9A6A54');[line([(-200,k*150-160),(2120,k*150-156)],'7E5444',6,.7) for k in range(10)];q=rnd(3)
  for k in range(70):Y=-190+k*20;line(sm([(-200,Y),(800,Y+q.uniform(-8,8)),(2120,Y)],False),q.choice(['B88A64','E0B890']),3,.4,1)
  for k in range(26):oval(q.uniform(-200,900),q.uniform(-200,700),q.uniform(30,80),q.uniform(14,30),'5E4450',.22,12)
 still('sundesk',.7,fn)
@shot(117)
def s117():
 cam(1,1.08);sundesk();p=act(.0,1.2,0,.01);r=ease((G.s-1.6)/.7);x=lerp(2250,1010,p);wx,wy=x+470,650
 h=('hans',wx+780+760*r,wy+560+420*r,wx+760*r,wy+420*r,'sheet' if r<.1 else 'relax',1.45,200);kw=dict(grab=(70,-10),fl=1)
 with L1():
  handletter(330,330,-12,'F8EED6','2B3366',1,0,s=.66);r<.1 and reach(*h,**kw);libnote(x,590,1.18,-4);reach(*h,part='thumb' if r<.1 else None,**kw)
@shot(118,119)
def s118():
 # 118: they pass a slip to and fro, a sign asks for silence. 119: closer on Josh, who writes; Hans waits
 T=G.s;n=G.shot==118
 if n:
  cam(1.0,1.06);library();q=act(.9,1.9,0,.02);h=F('hans',560,360,.78,None,.2,2,scarf=True,hide='LR',see=(1370,350) if T>1.7 else (900,950),yaw=.35,lean=2*q);j=F('josh',1370,350,.80,None,.35,2,hide='LR',see=(560,360) if T<1.1 else (1000,950),yaw=-.35,lean=-1.5);table(830,'6A4038')
  with L1():
   greenlamp(960,640,1.2)
   with at(165,905,1):shadow(6,40,120,14,.45,8);fill(pl([(-104,36),(-84,-64),(84,-64),(104,36)]),'2A1A28');vol(pl([(-112,40),(-92,-66),(92,-66),(112,40)]),'F2E6CE',7,5);txt('Bitte Ruhe',0,4,31,'8A1E34','serif')
  x=lerp(800,1090,q);g=('R',x-84,966,'flat',lerp(6,2,q))
  with L1():
   with at(x,962,1,0,.6):sheetp(0,0,300,210,-4);scrawl(-120,-50,240,2,46,'7A4A2E',8);end()
  r=ease((T-2.0)/.6);A(h,'L',430,966,'relax',14,free=1);A(h,'R',lerp(x-84,760,r),966,'flat',6,free=1);A(j,'L',lerp(1290,x+110,r),966,'flat' if r>.4 else 'relax',178,free=1,el=(-.25,.7,.8));A(j,'R',1540,968,'relax',165,free=1);cap('Im Lesesaal',e(.04,.18)*(1-e(.88,1)),y=122,size=76)
 else:
  cam(1.06,1.12,(0,10));library();w=1-e(.8,.9);j=F('josh',1180,352,.92,-.7,.25,3,hide='LR',yaw=-.25,nod=.6,gaze=(-.2,.95),eyes=.75,lean=-2);table(870,'6A4038')
  px,py=1010+120*sat(T/2.0)+8*sin(T*15)*w,968+6*sin(T*21)*w
  with L1():
   greenlamp(1640,700,1.25)
   with at(1060,985,1,0,.62):sheetp(0,0,420,260,-3);scrawl(-160,-70,300,1,46,'7A4A2E',8);clip_=0;scrawl(-160,-10,10+300*sat(T/2.0),1,40,'1C2258',5) if T>.05 else None;end()
  A(j,'L',900,1000,'flat',14,free=1);kw=dict(grab=(118,6),free=1,el=(1.5,.7,.1));A(j,'R',px,py,'pen',204,**kw)
  with L1():line([(px-14,py+12),(px+50,py-78)],ink,12);line([(px-14,py+12),(px-8,py+4)],gold,9)
  O(j,'R',px,py,'pen',204,part='thumb',**kw)
  with L1(1.25):fig('hans',250,400,1.1,1.0,only='back',legs=False,scarf=True,lean=1+1*sin(T*2),tilt=3*sin(T*1.4))
def penhand(px,py,a=1,who='josh'):
 # the hand from the lower right, the pen tip at px,py
 h=(who,px+760,py+980,px+66,py-6,'pen',1.45,218);kw=dict(grab=(118,6),fl=1);reach(*h,**kw);line([(px,py),(px+118,py-128)],ink,20);line([(px,py),(px+16,py-17)],gold,14);reach(*h,part='thumb',**kw)
@shot(120)
def s120():
 # from above: Hans pushes the slip over, the letters come out of Josh's pen; he stops before the last word
 cam(1.0,1.06);desk('5A3834',500,150);T=G.s;z=1-ease(T/.6);u1=sat((T-.95)/1.1);u2=sat((T-2.3)/.95)*.56;s,R=1.32,-3-5*z;x,y=960-520*z,520-60*z
 L2=T>2.05;X,Y=(-350+740*u2,140) if L2 else (-350+510*u1,-10);w=.95<T<2.05 or 2.3<T<3.25;j=8*sin(T*26)*w;m=ease((T-2.05)/.25) if L2 else 0
 if L2 and m<1:X,Y=lerp(160,-350,m),lerp(-10,140,m)-50*sin(pi*m)
 px=x+s*(X*cos(R*pi/180)-(Y-12)*sin(R*pi/180))+j*.5;py=y+s*(X*sin(R*pi/180)+(Y-12)*cos(R*pi/180))+j-14*ease((T-3.3)/.3)
 a=ease((T-.45)/.45);b=ease((T-.55)/.5)
 with L1():
  libnote(x,y,s,R,(1,u1,u2))
  if b<1:hx,hy=x-400-700*b,y+150+330*b;reach('hans',hx-760,hy+640,hx,hy,'flat',1.45,-38,grab=(60,0))
  if a>0:q=1-a;penhand(px+620*q,py+560*q)
@shot(121)
def s121():
 # the slip once more, closer: the last word is written, its first letter stands out
 T=G.s;cam(1.0,1.2,(0,60),(0,60));desk('5A3834',500,150);u=.56+.44*sat((T-.35)/1.3);o=ease((T-1.8)/.6);s=1.5;R=-4;X,Y=-350+740*u,140;j=8*sin(T*26)*(.35<T<1.65);px=960+s*(X*cos(R*pi/180)-(Y-12)*sin(R*pi/180));py=500+s*(X*sin(R*pi/180)+(Y-12)*cos(R*pi/180))+j
 with L1():
  libnote(960,500,s,R,(1,1,u),hl=.5*ease((T-3.3)/.8))
  if o<1:penhand(px+460*o,py+420*o)
@shot(122)
def s122():
 cam(1.0,1.12);sundesk();T=G.s;h1=ease((T-1.1)/1.2);h2=ease((T-2.4)/1.2)
 with L1():
  handletter(470,460,-4,'F8EED6','2B3366',1,0,hl=h1,s=1.2);libnote(1365,610,1.03,3,hl=h2)
@shot(123)
def s123():
 cam(1.02,1.14);lake();T=G.s;q=e(.08,.28);c=e(.62,.80);F('charlotte',960,440,1.1,lerp(-.8,.8,q)*(1-.7*c),-.6,3*c,eyes=(1-.3*(1-c))*(1-.93*c),brow=lerp(.3,-.25,c),gaze=(lerp(-.5,.5,q),.85),nod=.55+.1*c,shrug=.25*sin(pi*e(.5,1)))
def pcard(x,y,s,rot,u=(1,1,1)):
 # the postcard from the lake: three short lines
 sheetp(x,y,1120,720,rot,'FBF3DF',s);line([(90,-310),(90,310)],'B49A78',4);vol(rr(390,-320,140,170,4),'5CB0BE',8,6);fill(pl([(394,-190),(440,-260),(480,-210),(526,-270),(526,-154),(394,-154)]),'2F6A90');line(ov(370,-200,70),'4A4A6A',5,.6);lb(140,-40,360,4,70,'8E8798')
 for i,(tx,yy,z) in enumerate((('Papa,',-190,66),('der Mann war',-40,62),('Josh Levan.',130,84))):
  if u[i]>0:
   with clip(rr(-530,yy-110,590*u[i],170,0)):txt(tx,-510,yy,z,'2B2F5E','script',left=True)
 end()
def pfront(x,y,s,rot):
 # its picture side
 sheetp(x,y,1120,720,rot,'FBF7EC',s)
 with clip(rr(-530,-330,1060,660)):
  shade(-530,-330,1060,400,'8CC8E0','FFF0CC');[fill(sm([(-560,40,0)]+[(-560+k*160,b-a*abs(sin(k*1.9+b))) for k in range(8)]+[(560,40,0)]),c_) for b,a,c_ in((0,200,'8FB0D0'),(20,150,'6488B8'),(40,90,'426A98'))];shade(-530,30,1060,330,'5CC8D0','12607E');fill(pl([(-120,120),(-120,-60),(0,112)]),'FFF8E8');fill(pl([(-130,120),(-130,-30),(-200,112)]),'F2D9B8');vol(sm([(-220,124,0),(20,124,0),(-16,156),(-184,156)]),'A85A3E',8,6)
 txt('Gardasee',250,270,92,'FFFFFF','serif',sh=.4);end()
@shot(124)
def s124():
 cam(1.0,1.1,(0,-40));sundesk();T=G.s;U=((.45,.75,-190),(1.45,1.7,-40),(4.15,1.75,130));u=[sat((T-a)/d) for a,d,_ in U];o=ease((T-6.1)/.8);s=1.22;R=-3   # between two lines the hand is lifted and travels
 P_=[(-510+(200,480,500)[j]*u[j],U[j][2]-14) for j in range(3)];m1=ease((T-1.2)/.25);m2=ease((T-3.55)/.6);X=lerp(lerp(P_[0][0],P_[1][0],m1),P_[2][0],m2);Y=lerp(lerp(P_[0][1],P_[1][1],m1),P_[2][1],m2)-26*sin(pi*m1)-34*sin(pi*m2);w=any(0<v<1 for v in u);px=880+s*(X*cos(R*pi/180)-Y*sin(R*pi/180));py=530+s*(X*sin(R*pi/180)+Y*cos(R*pi/180))+8*sin(T*24)*w
 pa=ease((T-3.15)/.35)*(1-m2);px+=70*pa+520*o;py+=70*pa+460*o
 with L1():
  pcard(880,530,s,R,[u[0]*(200/590) if u[0]<1 else 1,u[1]*(500/590) if u[1]<1 else 1,u[2]*(520/590) if u[2]<1 else 1])
  if o<1:penhand(px,py,who='charlotte')
@shot(128)
def s128():
 cam(1.0,1.09,(0,20));cozy('4A3A4E',0,1,'lonoff');lon();T=G.s;k=e(.55,.8);f=F('angus',720,366,.96,lerp(.1,.9,k),-.6-.2*k,4*(1-k),hide='LR',brow=-.45-.4*k,nod=.65*(1-k),gaze=(.1+.6*k,lerp(.95,.1,k)),eyes=lerp(.7,1,k))
 y=910+30*k;gr=[('L',560,y,'sheet',14),('R',884,y,'sheet',166)];kw=dict(grab=(70,-10),free=1);[A(f,*q,**kw) for q in gr]
 with L1():pfront(722,y-10,.33,-1.5)
 [A(f,*q,part='thumb',**kw) for q in gr];cap('Einen Monat später',e(.02,.14)*(1-e(.9,1)),x=1440,y=760,size=84)
# ---------- 125-136 the end ----------
@shot(125)
def s125():
 cam(1.3,1.0);desk('3E2A38',900,100);T=G.s;k=back(ease(T/1.15),.45)
 with L1():
  [(sheetp(960+(q-1)*600,700+80*abs(q-1),1000,1200,(q-1)*12,'E3D8C2'),lb(-440,-520,880,1,90,'3A3048'),lb(-440,-420,880,26,36,'9A8E94'),end()) for q in(0,2)]
  paperpress(960,900,lerp(1.5,.98,k),lerp(-34,-3,k))
  with clip(rr(-590,-420,760,470)),photo():shade(-590,-420,760,470,'5A4A6A','2A2040');[fig(w,-510+j*150,-196+8*(j%2),.31,0,0,legs=False) for j,w in enumerate(('club1','club3','joshBow','club4','club2'))];box(-590,-420,760,470,'6A5A5A',0,.35)
  lb(210,-410,380,13,36,'8E8290');lb(-590,90,360,20,34,'8E8290');lb(-190,90,360,20,34,'8E8290');lb(210,90,380,20,34,'8E8290');end()
@shot(126)
def s126():
 cam(1.05,1.18,(0,30));desk('3E2A38',900,100);T=G.s;p=ease((T-.15)/.95);sw=ease((T-1.15)/.75);hl=ease((T-2.0)/.6)
 with L1():
  sheetp(960,560,1500,1100,-3,'F3EAD6');lb(-660,-460,600,24,40,'8E8290');lb(60,-460,600,9,40,'8E8290');fill(rr(50,-92,620*hl,108,8),gold,.65);txt('Hans Stichler',360,-8,86,'1C1830');lb(60,110,600,10,40,'8E8290');end()
  fx=lerp(1130,1500,sw);fy=lerp(1300,632,p)-(fx-1130)*.052;reach('student',fx+720,fy+760,fx,fy,'point',1.45,218,grab=PT,fl=1)
@shot(127)
def s127():
 cam(1.0,1.12);cambridge(0);T=G.s;k=e(.45,.8);u=e(.25,.45);F('hans',960,470,1.02,lerp(-.3,.25,u),-.45+.25*k,2*(1-k),scarf=True,brow=-.1,gaze=(lerp(-.5,.1,u),lerp(.3,-.1,u)),shrug=.2*(1-k))
 for x,y0,r0,t0,s in((330,430,-9,.1,.46),(1600,360,7,.45,.46),(1500,820,-5,.8,.40)):
  a=ease((T-t0)/.6);z=ease((T-2.6-t0*.6)/1.0);y=y0-120*(1-a)+520*z*z;x_=x+60*sin(T*1.1+x)*.5+40*z
  if a>0 and z<1:
   with alpha(a*(1-z)),at(x_,y,s,r0+5*sin(T*1.3+x)):shadow(10,16,420,150,.4,18);vol(rr(-420,-130,840,260,6),'F3EAD6',10,8,.2);txt('Hans Stichler',0,34,112,'1C1830')
 moth(lerp(1320,1230,k)+40*sin(T*1.6),lerp(180,250,k)+18*sin(T*2.3),.42,14*sin(T*1.7))
@shot(129)
def s129():
 cam(1.04,1.12,(20,30));club('jd');T=G.s;kn=sum(math.exp(-((T-q)/.045)**2) for q in(.22,.52,.82));near=ease(T/.16);w=ease((T-1.0)/.3)
 with L1(.95):vol(rr(1040,10,640,1260,8),'8A5A40',14,10);vol(rr(1090,60,540,1220,4),'6A2E44',24,18);[line(rr(1150,120+k*490,420,410,4),'8E4A5E',8,.8) for k in(0,1)];oval(1136,650,24,24,'E8B85A');shadow(1256,454,34,26,.35*near*(1-w),10)
 f=F('angus',640,360,.94,1.45,-.6,0,hide='R',brow=-.4,yaw=.5,lean=2+.8*kn,gaze=(.55,.1));A(f,'R',lerp(1196,1262,kn)-90*w,440+30*w,'fist',-16,free=1,grab=(96,0),el=(.4,1.25,.1))
@shot(130)
def s130():
 cam(1.0,1.16,(0,-20));mood((-.8,-.6),'BFC8FF','0C1034',.58)
 def wall():shade(-200,-200,2320,1450,'2E3566','0E1234');window(150,40,420,620,view=spires)
 still('joshroom',.5,wall,3);table(800,'5A3A40')
 with L1():
  shadow(1000,850,380,30,.5);vol(rr(660,250,680,600,8),'C8963F',20,14);box(700,290,600,520,'F2E6CE')
  with clip(rr(730,320,540,460)),photo():shade(730,320,540,460,'9CCFDC','E9DDB8');fig('hans',888,512,.52,.9,.9,3,scarf=True,legs=False);fig('josh',1118,506,.53,-.9,1.1,-3,legs=False)
  beam([(690,250),(740,250),(980,850),(900,850)],'FFFFFF',.08,18)
 u=e(.55,.8);F('angus',1790,430,1.25,-.9,only='back',d=1.3,legs=False,tilt=5*u,lean=1.5*sin(G.T*1.2));dark(.40*e(.65,1))
def callscreen(on=1,sp=0,t='00:07'):
 # phone face: ringing, or a running call with the loudspeaker on
 shadow(16,24,150,280,.5,24);vol(rr(-146,-276,292,552,42),'0E1024',14,10,.5,.5);line(rr(-146,-276,292,552,42),'8E96B8',5,.7);shade(-126,-252,252,504,'2C3C72','141C44');box(-40,-268,80,10,'2A2E4A',5)
 oval(0,-130,54,54,'DCE6FA');oval(0,-144,19,21,'5A6EA0');fill(sm([(-36,-94,0),(-28,-117),(0,-122),(28,-117),(36,-94,0)]),'5A6EA0');txt('Polizei',0,-30,46,'F6FAFF','sansb')
 if not sp:
  txt('ruft an',0,8,26,'B8C6EA','sans');vol(ov(0,150,48),'2FA56A',9,7);c='FFFFFF'
  p=sm([(-20,8,0),(-24,-14),(-8,-20),(-4,-6),(6,6),(20,4),(22,20),(4,24)]);p.offset(0,146);fill(p,c)
 else:
  txt(t,0,10,28,'B8C6EA','sans');vol(ov(-54,130,46),'F4F8FF',7,5);fill(pl([(-76,120),(-64,120),(-48,106),(-48,154),(-64,140),(-76,140)]),'2C3C72');[line(sm([(-40+k*9,116-k*4),(-34+k*11,130),(-40+k*9,144+k*4)],False),'2C3C72',5) for k in(0,1)];vol(ov(54,130,46),'E0475C',7,5);line(sm([(32,138),(54,122),(76,138)],False),'FFFFFF',11)
@shot(131)
def s131():
 cam(1.0,1.08);desk('4A3444',1500,150);T=G.s;r_=1 if ((G.T-452.8)%2.8)<1.6 and T<4.0 else 0;a=ease((T-2.9)/.9);tap=math.exp(-((T-3.95)/.09)**2);sh=5*sin(G.T*90)*r_*(1-e(.86,.9));fx,fy=lerp(1900,968,a),lerp(1200,746+14*(1-tap),a)+90*ease((T-4.08)/.3)
 with L1():
  handletter(300,250,-14,'F8EED6','2B3366',1,0,s=.8);shadow(1640,300,120,110,.45,20);vol(ov(1630,290,112,112),'E8DCC8',18,13);oval(1630,290,88,88,'5A3424');oval(1610,268,40,22,'8A5A40',.5,8);vol(sm([(1730,250),(1800,250),(1806,320),(1734,326),(1738,304),(1778,300),(1776,272),(1732,276)]),'E8DCC8',7,5)
  glow(960,560,620,'8CB4FF',.22);[line(sm([(960+sh+d*(215+k*42),440-k*18),(960+sh+d*(232+k*48),560),(960+sh+d*(215+k*42),680+k*18)],False),'BFE0FF',7,.5*r_*(1-k*.3)*(.6+.4*sin(T*14-k))) for d in(-1,1) for k in range(3)]
  with at(960+sh,560,1.32,-7+sh*.3):callscreen(sp=T>4.05,t='00:00')
  a>0 and reach('charlotte',fx+760,fy+700,fx,fy,'point',1.45,222,grab=PT,fl=1)
@shot(132)
def s132():
 cam(1.02,1.09,(0,0),(0,15));cozy('3A3C66',1);T=G.s;u=e(.5,.75);c=F('charlotte',560,392,.80,None,-.5,4,hide='LR',brow=.1,see=(930,960) if G.t<.7 else (1200,1200),yaw=.3,nod=.45,lean=2.5);h=F('hans',1360,356,.82,None,-.5,2,hide='LR',scarf=True,brow=-.4,see=(960,960) if G.t<.6 else (560,392),yaw=-.35,lean=-3,nod=.4*(1-u));table(840)
 with L1():
  glow(950,950,300,'8CB4FF',.22)
  with at(950,945,1,0,.5),at(0,0,.66,-14):callscreen(sp=1,t='00:%02d'%(7+int(T)))
  [line(sm([(950+d*(152+k*26),920-k*6),(950+d*(164+k*29),945),(950+d*(152+k*26),970+k*6)],False),'BFE0FF',5,(.42-k*.12)*(.45+.55*max(0,sin(T*6-k*.9)))) for d in(-1,1) for k in range(3)]
 A(c,'L',400,968,'relax',16,free=1);A(c,'R',lerp(735,700,u),lerp(974,800,u),'relax' if u<.5 else 'drape',lerp(4,214,u),free=1,thumb=-1);A(h,'L',1215,972,'fist',184,free=1,el=(-.25,.7,.8));A(h,'R',1530,966,'relax',165,free=1)
@shot(133)
def s133():
 # first the look goes, then the eyes close, then the hand comes up
 cam(1.0,1.2,(0,10),(0,10));cozy('24264A',0);g=e(.22,.34);k=e(.42,.62);h=e(.60,.76);F('charlotte',960,450,1.1,lerp(0,-.7,g),-.6-.4*k,-7*k,brow=.15+.35*k,eyes=(1-.25*g)*(1-.93*e(.50,.58)),gaze=(-.5*g,.85*g),nod=.35*g+.25*k,shrug=.4*h+.05*sin(G.T*2.2)*h,L=(lerp(780,925,h),lerp(1420,770,h),'drape',lerp(-60,-32,h),dict(free=1,el=(.35,1.2,.1))));dark(.12+.2*k)
def famphoto():
 with photo():
  shade(-226,-266,452,442,'9CD0D8','E9DDA8');bush(-160,40,130,90,'3F8F6C',3);bush(170,30,130,90,'2F7F6B',5);glow(150,-200,220,'FFF2C0',.8)
  fig('angus',-104,-96,.34,.9,1.1,3,legs=False);fig('mother',100,-86,.32,-.9,1.1,-3,legs=False);fig('charlotteK',0,40,.32,0,1.2,0,legs=False)
@shot(134)
def s134():
 # his jacket lies folded on a steel table; a hand draws the picture out of the inside pocket
 cam(1.0,1.12,(0,30));mood((-.7,-.8),'E6ECFF','14162E',.5);still('steel',.6,lambda:(shade(-200,-200,2320,1450,'8E9CB4','4A5678'),dabs(160,-160,-160,2080,1240,['A8B4CA','7484A2'],(60,200),(2,4),.3,3)));TW='7A583F'
 def plaid(p,rot=0):
  with clip(p):[line([(380+k*40,-60),(370+k*41,1300)],'5E4230' if k%2 else '94704E',3,.4) for k in range(30)];[line([(300,-60+k*50),(1640,-50+k*50)],'94704E' if k%2 else '5E4230',3,.3) for k in range(28)]
 def jk():
  shadow(980,560,560,500,.5,34)
  for d in(-1,1):p=limb([(980+d*330,150),(980+d*470,430),(980+d*400,760),(980+d*250,900)],[120,104,92,82]);vol(p,TW,40,28);plaid(p);folds([[(980+d*400,380),(980+d*470,440),(980+d*540,430)],[(980+d*330,700),(980+d*400,750),(980+d*470,740)]],TW,.6,20);vol(rr(980+d*250-86,868,172,74,14),'8A6648',12,9)
  p=sm([(640,90,0),(840,24),(1120,24),(1320,90,0),(1360,560),(1330,1240,0),(630,1240,0),(600,560)]);vol(p,TW,46,34);plaid(p)
  # collar with the lining, one front side folded open
  vol(sm([(800,30),(980,92),(1160,30),(1120,-10),(980,30),(840,-10)]),'3A2A38',12,9);op=sm([(1000,90),(1190,60),(1290,200),(1300,700),(1270,1240,0),(960,1240,0),(950,560)]);vol(op,'4E3444',26,19);[line([(1000+k*60,100+k*8),(980+k*66,1240)],'5E4254',4,.5) for k in range(5)]
  vol(pl([(1190,40),(1330,110),(1400,520),(1330,640),(1300,560),(1290,300)]),'8E6A4C',16,12);vol(pl([(820,20),(690,90),(640,470),(720,560),(760,470),(740,400),(900,640),(950,560)]),'8E6A4C',16,12);vol(rr(1010,560,240,22,6),'1E1220',3,2)
  with at(520,960,1,-6):shadow(6,10,130,60,.4,10);vol(rr(-130,-56,260,112,8),'F0C24A',8,6);txt('POLIZEI',0,-6,46,'2A2438','sansb');lb(-100,14,200,2,20,'6A5426')
 still('tweedj2',1,jk);T=G.s;k=ease((T-.1)/.75);u=act(1.0,2.9,.03,.01);px,py=1122,lerp(720,400,u);wx,wy=px+128,py-128
 h=('police',wx+640+420*(1-k),wy-900-620*(1-k),lerp(wx+560,wx,k),lerp(wy-830,wy,k),'sheet',1.3,118);kw=dict(grab=(70,10),fl=-1)
 with L1():
  k>0 and reach(*h,**kw)
  with clip(rr(700,-400,900,972,0)):
   with at(px,py,.50,lerp(3,-2,u)):polaroid(0,0,1,0,famphoto)
  k>.95 and reach(*h,part='thumb',**kw)
 still('pockf',1,lambda:(vol(rr(980,570,316,330,10),'563A4C',12,9),vol(rr(972,562,332,40,8),'6A4A5E',7,5)))
@shot(135)
def s135():
 cam(1.0,1.14);desk('2C2A44',960,300);mood((-.7,-.8),'FFE3B0','14162E',.45)
 with L1():polaroid(960,560,1.45,-4+2*G.t,famphoto)
 sprk(30)
def turned(x,y,s,rot,th,f=1500.):
 # canvas turned around the upright axis of a sheet, seen in perspective
 G.C.translate(x,y);G.C.rotate(rot);G.C.scale(s,s);c,n=cos(th),sin(th);G.C.concat(sk.Matrix.MakeAll(c,0,0,0,1,0,n/f,0,1))
@shot(136)
def s136():
 # a hand turns the photo over, light finds the sentence, it stands alone, then one moth comes, the light goes
 T=G.s;cam(1.14,1.22);desk('2C2A44',960,300);mood((-.7,-.8),'FFE3B0','14162E',.45);q=ease((T-2.5)/1.7);th=pi*q;k=ease((T-1.55)/.75);r=ease((T-3.45)/.7);li=ease((T-5.9)/1.0)
 up=sin(pi*q);x,y,s=960,560-46*up,1.45*(1+.05*up);X=260*cos(th)*1500/(1500+260*sin(th))
 hx,hy=x+s*X+6,y+70;hx,hy=lerp(2200,hx,k)+760*r,lerp(1150,hy,k)+420*r;h=('charlotte',hx+760,hy+700,hx,hy,'sheet' if r<.1 else 'relax',1.45,200);kw=dict(grab=(70,-10),fl=1);F_=q<.5
 with L1():
  shadow(960+40*up,570+26*up,1.45*(262*max(.10,abs(cos(th)))+30*up),1.45*300,.40*sat(q*6)*(1-sat(q*6-5)) if 0<q<1 else 0,26+20*up)
  k>0 and r<1 and F_ and reach(*h,**kw)
  G.C.save();turned(x,y,s,-2,th if F_ else th-pi)
  if F_:polaroid(0,0,1,0,famphoto)
  else:
   sheetp(0,0,520,600,0,'EFE6D0')
   with clip(rr(-258,-298,516,596)):dabs(40,-230,-270,230,270,['D9CCB0','F8F0DC'],(10,40),(4,10),.35,3);oval(-150,190,90,60,'C9B890',.35,20)
   txt('Es ist alles wahr.',0,14,47,'2B2F5E','script',lerp(.10,1,li));end()
  G.C.restore()
  if .02<q<.98:
   w=sat(1-abs(cos(th))*5);w>0 and line([(x-10,y-296*s),(x+10,y+296*s)],'FFF8E8',7*w+1)
   G.C.save();turned(x,y,s,-2,th if F_ else th-pi);box(-262,-302,524,604,'0B0C24' if q<.5 else 'FFF0C8',4,.30*up);G.C.restore()
  if k>0 and r<1:reach(*h,part='thumb',**kw) if (F_ and r<.1) else (not F_ and reach(*h,**kw))
 dark(.24*ease((T-3.6)/1.2)*(1-li))
 with L1():glow(960,560,620,'FFE0A0',.20*li)
 m=ease((T-10.7)/2.0)
 if m>0:moth(lerp(2050,1290,m)+50*sin(T*2)*(1-m),lerp(160,250,m)+40*sin(T*3)*(1-m),.72,-14,flap=None if m<.97 else .55+.4*abs(sin(T*1.3)))
 sprk(30);dark(ease((T-13.2)/2.4))
# ---------- 137 outro (the sound of the old one, second by second) ----------
CRE='FFF3DF';MINT='86E0CF';ORA='F2603E'
WNG=(([(-8,9),(-52,-54),(-100,-85),(-106,-24),(-68,18),(-8,44)],ORA),([(-17,11),(-48,-26),(-84,-52),(-80,-20),(-60,-2)],gold),([(-104,18),(-50,24),(-5,54),(-5,85),(-54,60),(-104,55)],CRE),([(-109,65),(-50,70),(0,94),(0,108),(-54,86),(-109,79)],MINT))
def plogo(x,y,s,k=1.,flap=0.,a=1.):
 # book pages as wings, painted like the film
 if k<=0 or a<=0:return
 with alpha(a) if a<1 else at(0,0),at(x,y,s):
  glow(0,10,190,gold,.25*k)
  for d in(-1,1):
   with at(0,0,1),at(0,0,d*k*(1-.5*flap),0,1/max(.02,abs(k*(1-.5*flap)))):
    for n,(P,c) in enumerate(WNG):p=sm(P) if n<2 else sm([P[0]+(0,),P[1],P[2]+(0,),P[3]+(0,),P[4],P[5]+(0,)]);vol(p,c,7,5)
  z=1.2*back(k);fill(sm([(0,-71-24*z,0),(3*z,-71-4*z),(18*z,-71,0),(3*z,-71+4*z),(0,-71+24*z,0),(-3*z,-71+4*z),(-18*z,-71,0),(-3*z,-71-4*z)]),gold);vol(ov(0,-9,10,10),CRE,3,2);vol(sm([(-6,7),(0,3),(6,7),(0,40)]),CRE,3,2)
def words(s,x,y,size,t,c=CRE,f='serif',d=.7):
 a=ease(t/d);a>0 and txt(s,x,y+18*(1-a),size,c,f,a,sh=.5)
@shot(137)
def s137():
 T=G.s;cam(1.0,1.06);cambridge(0);dark(.46);mood((-.5,-.8),'FFE3B0','14162E',.45)
 oval(960,720,980,300,'0A0F30',.62,110)
 with L1(.9):
  op=ease((T-4.05)/.55);up=ease((T-5.85)/.7);cta=ease((T-12.0)/.6);end_=ease((T-17.35)/.7);ly=lerp(lerp(365,210,up),420,end_);ls=lerp(lerp(2.5,1.25,up),2.1,end_)
  # the closed book lies there first
  b=ease((T-.95)/.25)*(1-ease((T-4.02)/.2))
  if b>0:
   dy=-60*(1-ease((T-.9)/.25));sh=5*sin(T*60)*ease((T-3.2)/.9);glow(960,400,420,gold,.35*ease((T-3.15)/1.0))
   with alpha(b),at(960+sh,400+dy,1.05,sh*.3):shadow(14,20,150,190,.5,20);vol(rr(-138,-180,290,364,8),'F6EEDC',8,6);vol(rr(-150,-186,290,372,10),'24386E',18,13);line(rr(-132,-168,254,336,6),gold,4,.8);moth(-5,-10,.52,0,gold,1)
   words('Danke fürs Zuschauen!',960,730,76,T-1.3) if T<3.75 else txt('Danke fürs Zuschauen!',960,730,76,CRE,'serif',1-ease((T-3.75)/.35),sh=.5)
  if op>0:plogo(960,ly,ls,back(op),.16*(.5+.5*sin(T*2.2))*(T>5))
  t1=1-ease((T-5.7)/.4)
  if T>4.4 and t1>0:
   with alpha(t1):words('Plotfalter',960,815,128,T-4.4);words('Romane in Bewegung',960,890,48,T-4.75,MINT,'sansb')
  # eight minutes: eight marks light up with the ticks
  t2=1-ease((T-7.75)/.3)
  if T>6.1 and t2>0:
   with alpha(t2):
    for k in range(8):
     an=-pi/2+k*pi/4;on=ease((T-6.25-k*.15)/.12);line([(960+150*cos(an),620+150*sin(an)),(960+178*cos(an),620+178*sin(an))],gold if on>.5 else '5A6494',15,.35+.65*on)
    words('8',960,668,150,T-6.2);words('Minuten',960,866,56,T-6.6,MINT,'sansb')
  t3=1-ease((T-11.7)/.4)
  if T>7.95 and t3>0:
   for s_,x_,t_ in(('Animiert.',330,8.0),('Verständlich.',800,8.82),('Bis zur letzten Seite.',1450,10.25)):
    if T>t_:
     with alpha(t3):words(s_,x_,640+40*(1-t3),62,T-t_,d=.35);line([(x_-90*ease((T-t_)/.5),680),(x_+90*ease((T-t_)/.5),680)],gold,6)
  t4=1-ease((T-17.1)/.3)
  if T>12 and t4>0:
   with alpha(t4):
    words('Hat dir die Geschichte gefallen?',960,520,74,T-12.15);v=back(ease((T-14.62)/.28));don=ease((T-15.62)/.2);pr=math.exp(-((T-15.6)/.07)**2)
    if v>0:
     with at(960,700,v*(1-.06*pr)):
      shadow(8,16,270,60,.45,16);vol(rr(-270,-62,540,124,62),mixc(ORA,'2E6E62',don),14,10);txt('Abonniert' if don>.5 else 'Abonnieren',-20 if don>.5 else 0,19,56,'FFFFFF','sansb');don>.5 and line([(150,0),(172,22),(214,-26)],'FFFFFF',12)
     bl=ease((T-15.95)/.55);bl>0 and moth(lerp(1500,1190,bl),lerp(430,632,bl)-60*sin(pi*bl),.42,lerp(-30,12,bl),gold,flap=None if bl<1 else .5+.4*abs(sin(T*2)))
    cu=ease((T-13.4)/1.6);cx,cy=lerp(1750,1060,cu),lerp(1120,735,cu)+8*pr+500*ease((T-16.0)/.8);P_=pl([(cx,cy),(cx,cy+62),(cx+15,cy+48),(cx+26,cy+72),(cx+38,cy+66),(cx+28,cy+43),(cx+48,cy+42)]);T>13.4 and cy<1150 and (shadow(cx+24,cy+44,24,24,.4,8),fill(P_,'FFFFFF'),line(P_,'14162E',3))
  if T>17.3:
   words('Bis zum nächsten Buch.',960,830,88,T-17.6)
   for k in range(3):
    m=ease((T-17.3-k*.2)/2.4);X=lerp(960,(560,1390,1240)[k],m)+30*sin(T*1.3+k*2);Y=lerp(440,(330,300,560)[k],m)+24*sin(T*1.9+k)-90*sin(pi*m)*.6;m>0 and moth(X,Y,.30+.05*k,(-18,20,8)[k]+8*sin(T*2+k),ORA if k%2 else gold)
 # stays black longer after the last picture, and goes to black softly
 dark(1-ease((T-1.0)/1.9) if T<3 else ease((T-22.2)/1.5),'05060F')
