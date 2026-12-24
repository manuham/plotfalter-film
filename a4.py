# Der Club V8, shots 76-103
from a3 import *
BLUE='2F5CB8';RED_='D2384C'
def gl(f,side,x,y,rot,c=RED_,k=1.12,**kw):
 # arm with a glove that sits over the wrist: x,y = wrist, rot = direction of the fist
 kw.setdefault('el',(.15,1.3,.1));A(f,side,x,y,'none',rot,item=lambda:glove(52,0,k,90,c),free=1,**kw)
def backropes():ropes();
@shot(76)
def s76():
 cam(1.0,1.12,(0,0),(0,10));ring();ropes();mat();s=.41;T=G.s
 b1=7*abs(sin(T*5.2));b2=7*abs(sin(T*4.7+1));j1=sin(pi*sat((T-1.35)/.42));j2=sin(pi*sat((T-2.1)/.42));d1=26*sin(T*1.3)+30*j1;d2=22*sin(T*1.1+2)+30*j2
 with L1(.95):
  X1,X2=700+d1,1215-d2;Y=236
  shadow(X1,1052,170,20,.45);shadow(X2,1052,170,20,.45)
  g=fig('rival',X2,Y+6-b2,s*1.02,-1.7,-.4,3-7*j1,legs=True,hide='LR',yaw=-.8,lean=-4+6*j1-5*j2,feet=((X2-120,1050),(X2+105,1040)),bend=.35)
  f=fig('hansBox',X1,Y+16-b1,s,1.7,-.2,-3+7*j2,legs=True,hide='LR',yaw=.8,lean=4+5*j1-6*j2,brow=-.4,feet=((X1-105,1040),(X1+120,1050)),bend=.35)
  for q,sd,x,y,r,c in((g,'L',lerp(X2-150,X1+150,j2),Y+lerp(188,140,j2)-b2,lerp(-112,-176,j2),BLUE),(f,'R',lerp(X1+152,X2-150,j1),Y+lerp(192,140,j1)-b1,lerp(-68,-4,j1),RED_),(g,'R',X2-100,Y+206-b2,-112,BLUE),(f,'L',X1+104,Y+212-b1,-68,RED_)):
   q.arm(sd,x,y,'none',r,item=lambda c=c:glove(52,0,1.12,90,c),free=1,el=(.15,1.3,.1))
 ropes(0)
@shot(77)
def s77():
 cam(1.04,1.09,(0,10));ring()
 with layer(.75):[vol(rr(-250,640+k*150,2420,16,8),c,5,4) for k,c in enumerate(('D8475A','F3EEE2','3F6BB0'))]
 T=G.s;p=act(.16,.42,.06,.0)*(1-ease((T-.50)/.35));q=act(1.12,1.40,.10,.0)*(1-ease((T-1.55)/.5));h1=max(0,sat((T-.38)/.06))*math.exp(-max(0,T-.40)*5);h2=max(0,sat((T-1.36)/.06))*math.exp(-max(0,T-1.38)*3.4)
 sh=7*sin(T*85)*((h1>.7)+(h2>.6))
 with at(sh,sh*.6):
  hx,hy=550-46*h1+36*q+10*sin(T*4),340+14*h1;rx,ry=1420-36*p+110*h2+10*sin(T*3.6),316+10*h2
  g=F('rival',rx,ry,.88,lerp(-1.5,-.7,h2),-.5-.4*h2,3+17*h2,hide='LR',yaw=-.6+.25*p,lean=-4-5*p+13*h2,eyes=1-.9*sat(h2*1.4))
  h=F('hansBox',hx,hy,.88,1.5,-.4,-2-9*h1,hide='LR',yaw=.6-.3*q,lean=4-7*h1+9*q,brow=-.8,eyes=1-.8*sat(h1*1.2-.1))
  gl(g,'L',lerp(rx-285,hx+258,p),lerp(ry+340,hy+62,p),lerp(-108,-152,p),BLUE);gl(h,'R',lerp(hx+295,rx-254,q),lerp(hy+340,ry+66,q),lerp(-70,-28,q))
  gl(g,'R',rx-130,ry+370,-108,BLUE);gl(h,'L',hx+150,hy+362,-70)
  for a,x,y in((h1,hx+120,hy+30),(h2,rx-110,ry+40)):
   if a>.35:glow(x,y,260,'FFFFFF',.7*a);[line([(x+cos(k)*70,y+sin(k)*70),(x+cos(k)*(150+90*(1-a)),y+sin(k)*(150+90*(1-a)))],'FFF6D8',9,a) for k in(-2.4,-1.7,-1.0,1.2,2.2)]
 with layer(1.25):vol(rr(-250,985,2420,30,10),'D8475A',6,5)
@shot(78)
def s78():
 cam(1.06,1.0);ring();ropes();p=act(.25,1.05,.10,.10);w=6*sin(G.T*5.5)*e(.35,.5);b=5*abs(sin(G.T*4))*p
 f=F('hansBox',940,440-14*p-b,.84,lerp(.1,-.25,p),lerp(.1,1.25,p),lerp(0,-5,p),hide='LR',talk=.6*(.35<G.t<.7),yaw=.12,lean=-2.5*p,shrug=.3*p,gaze=(-.2,-.35*p))
 gl(f,'L',lerp(740,752,p),lerp(760,842,p),lerp(-80,60,p),el=(.7,1,.1));gl(f,'R',lerp(1130,1222,p)+w,lerp(760,322,p)-b,lerp(-100,-84,p)+w,el=(lerp(.5,.9,sat(p)),lerp(1.1,.6,sat(p)),.1))
 for k in range(60):
  q=e(.12,.4)
  with at((k*331)%1960-20+20*sin(G.T*2+k),((k*197)%1200+G.s*(190+k%5*40))%1250-100,1,G.T*160+k*40):box(-9,-5,18,10,[gold,red,aqua,white][k%4],2,.9*q)
 cap('CAMBRIDGE',e(.28,.45),x=1530,y=880,size=84)
# ---------- 79-82 josh ----------
def kitchen():
 def k_():
  shade(-200,-200,2320,1450,'F0D6A8','A8785C');[vol(rr(-160+k*290,30,270,250,8),'E9C48E',14,10) for k in range(8)];[oval(-60+k*290,160,9,9,'8A5A3A') for k in range(8)]
  shade(-200,360,2320,330,'F6E6C8','E0C098');[line([(-200,360+k*66),(2120,360+k*66)],'D2B08A',3,.5) for k in range(6)];[line([(k*110-180,360),(k*110-180,690)],'D2B08A',3,.4) for k in range(22)]
  shade(-200,690,2320,40,'8A5A44','5E3A34');shade(-200,730,2320,540,'B4754C','5E3A34');vol(rr(250,560,230,130,16),'B8505A',18,14);vol(rr(230,540,270,26,10),'C9606A',7,5);[vol(ov(1560+k*60,664,34,30),['D8503E','E8A23A','6FA850'][k%3],9,7) for k in range(4)]
 still('kitch2',.5,k_,1.5)
 with L1(.6):[(line([(x,-200),(x,90)],'3A2A30',5),vol(pl([(x-70,150),(x+70,150),(x+26,90),(x-26,90)]),'4A3A44',10,8),lampglow(x,160,460,'FFD890',.4)) for x in(240,660,1500)]
 with L1(.55):[line(sm([(350+k*20,540),(336+k*22+14*sin(G.T*2+k),470),(354+k*20+20*sin(G.T*1.6+k),380)],False),'FFFFFF',12,.22,8) for k in range(3)]
@shot(79)
def s79():
 cam(1,1.08,(0,20));mood((-.5,-.9),'FFE3A8','3A2A40',.45);kitchen();k=act(.3,1.1)*(1-e(.62,.82));w=12*sin(G.s*8.5)*sat(k*2-1)*(1-e(.42,.55))
 F('josh',760,390,.86,None,1.1,3+2*sin(G.T*1.6),talk=.8 if G.t<.8 else 0,see=(1650,360),yaw=.42,lean=1+2*k,L=(655,965,'relax',84),R=(lerp(1010,1120,k),lerp(960,640,k),'open' if k>.15 else 'relax',lerp(84,-64,k)+w,dict(free=1,el=(.7,1,.1),thumb=-1)))
 with L1(1.25):fig('hans',lerp(2060,1690,act(.5,2.0,0,.01)),380,.98,-.9,only='back',legs=False,lean=1.5*sin(G.s*4)*(1-e(.45,.55)))
@shot(80)
def s80():
 cam(1.0,1.07,(0,0),(0,10));club();ln=e(.25,.55);T=G.T
 A_=(('club1',210,336,.58,1.1,.35),('club4',1730,330,.58,-1.2,-.4),('club2',560,352,.62,.8,.2),('club3',1380,346,.62,-.8,-.2))
 for w,x,y,s,a,yw in A_:F(w,x,y,s,a+.25*sin(T*.8+x),.6,3*sin(T*.9+x*.01),hide='LR',d=.95,yaw=yw)
 lx,ly=bow(965,300-0,.68,6*ln,'joshBow');jo=F('joshBow',965,lerp(300,344,ln),lerp(.66,.72,ln),lerp(.25,-.05,ln),.9,-3+5*ln,talk=.8,see=None,gaze=(0,.45),hide='LR',nod=.15*ln);table(700,'8A5A48',1)
 with L1():
  [plate(x,800+dy,.70,3) for x,dy in((210,6),(560,-6),(960,8),(1380,-4),(1730,6))];[(vol(rr(x,600,16,120,4),'F6EEDC',4,3),oval(x+8,584+2*sin(T*12+x),8,18,'FFD98A'),glow(x+8,586,200,'FFC870',.6)) for x in(395,1545)];[glass(x,y,.40,lvl=.8) for x,y in((335,752),(690,768),(1250,760),(1600,770))]
 A(jo,'L',lerp(800,820,ln),lerp(816,850,ln),'relax',20,free=1);A(jo,'R',lerp(1120,1090,ln),lerp(818,846,ln),'open',lerp(160,120,ln),free=1)
 F('hans',760,790,.95,.5,only='back',d=1.3,legs=False,tilt=2*sin(T*1.1))
@shot(81)
def s81():
 # five glasses meet in the middle, rim to rim, and part again one after the other
 cam(1.08,1.0,(0,0),(20,0));club();mood((0,-1),'FFC87E','170F2C',.5);T=G.s;ring_=math.exp(-max(0,T-1.32)*5)*sin(max(0,T-1.32)*48)
 M=((-205,30),(-104,-26),(0,18),(104,-26),(205,30));W=(('club1',210,430,.64,1.5,.5,'R'),('club3',540,352,.62,1.0,.35,'R'),('joshBow',960,330,.66,0,.1,'R'),('club2',1385,352,.62,-1.0,-.35,'L'),('club4',1712,430,.64,-1.5,-.5,'L'))
 Q=[]
 for k in(1,3,2,0,4):
  w,x,y,s,a,yw,sd=W[k];go=act(.25+.07*k,1.3,.05,.01);off=ease((T-(2.15+.18*((k*2)%5)))/.75);u=go*(1-.55*off);d=1 if sd=='R' else -1
  f=F(w,x,y,s,a,.9,3*sin(G.T*.9+k),hide=sd,yaw=yw,lean=3*d*u*(k!=2));cx,cy=960+M[k][0]*.86+ring_*1.6*d,664+M[k][1]*.7
  sx=x+d*(70 if k==2 else 150 if k in(1,3) else 195);sy=800;gx,gy=lerp(sx,cx,u),lerp(sy,cy,u)-26*sin(pi*u)*.4;Q.append((f,sd,gx,gy,d,k))
 for f,sd,gx,gy,d,k in sorted(Q,key=lambda q:q[5]!=2):
  r=-27 if d>0 and k!=2 else 207;kw=dict(grab=(104,0),free=1,el=(1.2,1,.1) if k==2 else (-.7,1,.1));A(f,sd,gx,gy+84,'wrap',r,**kw)
  with L1():glass(gx,gy,.46,lvl=.78)
  O(f,sd,gx,gy+84,'wrap',r,**kw)
 k=math.exp(-max(0,T-1.32)*2.6)*(T>1.32);glow(960,600,420,'FFE2A0',.30*k)
def medal(w,x,y,s,c='C8963F',m=.2,new=0,**k):
 with at(x,y,s):
  shadow(8,14,140,140,.45,16);vol(ov(0,0,142),c,10,8)
  with clip(ov(0,0,126)):
   shade(-130,-130,260,260,*(('8A4A5E','3A1E3E') if new else ('5C6A9A','262C58')))
   with photo():fig(w,0,10,.48,0,m,legs=False,**k)
@shot(82)
def s82():
 cam(1.0,1.06);desk('4A2434',960,540);T=G.s;out=ease((T-3.35)/.9);n=ease((T-5.05)/.95);xo,yo=960+560*cos(-pi/2+4*pi/5),530+345*sin(-pi/2+4*pi/5)
 with L1():
  line(ov(960,540,560,330),'E8B45A',5,.5*e(0,.15));seal(960,540,1.7+.05*sin(pi*sat((T-6.0)/.6)))
  for k,w in enumerate(('joshBow','club1','club2','club3','club4')):
   a=ease((T-.15-k*.26)/.42);an=-pi/2+k*2*pi/5;x,y=960+560*cos(an),530+345*sin(an);hit_=math.exp(-max(0,T-2.6-k*.09)*4)*sin(max(0,T-2.6-k*.09)*9)*(T>2.6+k*.09)
   if k==2:x+=760*out;y+=260*out;
   if a>0 and x<2100:medal(w,x,y,back(a)*(1+.06*hit_))
   u=ease((T-2.6-k*.09)/.3)*(1-ease((T-3.15)/.2))
   if u>0:
    with at(x+104,y+92,.62*u,18):glove(0,0,.62,0,BLUE)
  if out>=1 and n<1:line(ov(xo,yo,142),'E8B45A',5,.35+.2*sin(T*6));
  if n>0:
   x,y=lerp(960,xo,n),lerp(1330,yo,n)-60*sin(pi*n);medal('hansBow',x,y,lerp(.8,1,n)+.05*sin(pi*sat((T-6.0)/.5)),'E0475C',.15,1)
# ---------- 83-102 the party (restrained) ----------
@shot(83)
def s83():
 cam(1,1.2);party();dark(1-sec(0,.3))
 with L1():glass(960,620,2.7);glow(900,560,420,'FF9A8A',.25)
 cap('Drei Wochen nach dem Kampf',e(.0,.16)*(1-e(.90,1)),y=170,size=84)
@shot(84)
def s84():
 cam(1.02,1.1);party();u=e(.25,.5);F('hansBow',900,440,1.0,lerp(.2,1.3,u),-.15-.35*u,2*u,brow=-.2-.5*u,gaze=(lerp(.1,.75,u),.12*u),yaw=.2+.15*u,lean=1.5*u)
def lucia(x=1260,y=380,s=.8,m=.4,ang=-1,tilt=0,gl=1,gy=1.,**k):
 # her glass is held at the stem, the bowl free above the hand
 f=F('lucia',x,y,s,ang,m,tilt,hide='R' if gl else '',**k)
 if gl:
  z=s/.8;gx,gt=x-92*z,y+lerp(520,352,gy)*z;kw=dict(grab=(104,0),free=1,el=(.35,1.25,.1));A(f,'L' if 0 else 'R',gx+0,gt+122*z,'wrap',196,**kw)
  with L1():glass(gx,gt,.60*z,lvl=.8)
  O(f,'R',gx,gt+122*z,'wrap',196,**kw)
 return f
@shot(85)
def s85():
 cam(1.02,1.12,(0,20));party();p=e(-.1,.6);lucia(1330,400,.84,.5,-.2+.0,2,yaw=.1,gaze=(.6,.0));w=3*sin(G.s*7)*(1-e(.5,.7))
 JX=lerp(520,800,p);jo=F('joshBow',JX,340+abs(w)*2,.90,1.6,.15,2+.4*w,brow=-.35,yaw=.55,lean=2.5*(1-e(.5,.7))+.5*w,gaze=(.6,.12),hide='L');q_=(JX+20,800+abs(w)*2,'wrap',-34);k_=dict(free=1,grab=(104,0),el=(.2,1.2,.2));A(jo,'L',*q_,**k_)
 with L1():vial(JX+24,786+abs(w)*2,.62,10)
 O(jo,'L',*q_,**k_)
 F('hansBow',110,500,1.25,1.0,only='back',d=1.3,legs=False)
@shot(86)
def s86():
 # closer and darker: what falls has to be seen
 cam(1.02,1.10,(0,10),(0,-10));party();dark(.30,'08061C');a=e(.02,.30)-e(.78,.98);T=G.T
 with L1():
  glow(1080,520,620,'8E9AE8',.18);glass(1080,650,2.55,powder=sat((G.t-.40)/.4)*1.1 if G.t>.40 else 0);rot=lerp(24,116,a);vx,vy=lerp(730,858,a),lerp(140,226,a);kw=dict(grab=(104,0),fl=1)
  h=('joshBow',-420,760,vx-20*cos(rot*pi/180)*0,vy,'wrap',1.55,lerp(-34,-2,a));reach(*h,**kw)
  with at(vx,vy,1.4,rot):vial(0,-34,1,0,1-.92*e(.32,.72),0)
  reach(*h,part='fing',**kw)
  if .32<G.t<.78:
   mx,my=vx+140*1.4*sin(rot*pi/180),vy-140*1.4*cos(rot*pi/180)
   for k in range(9):
    q=(G.s*1.5+k/9)%1;y_=my+q*q*(622-my);oval(mx+8+10*q+5*sin(k*4),y_,6.5,11,'F2F4FF',.95);oval(mx+6+10*q+5*sin(k*4),y_-3,2.2,4,'FFFFFF',1)
def pfloor():still('pfloor',.8,lambda:(shade(-200,700,2320,560,'5E3A5A','1E1030'),[line([(960+(k-10)*80,700),(960+(k-10)*300,1260)],'3A2044',4,.6) for k in range(21)]))
@shot(87)
def s87():
 # falls spinning, hits with its edge, jumps twice, rolls out and rocks
 cam(1,1.06,(0,20));party('fl');pfloor();T=G.s;t1,t2,t3=.34,.70,.90
 if T<t1:x,y,r=lerp(700,830,T/t1),lerp(-160,880,(T/t1)**2),lerp(40,200,T/t1)
 elif T<t2:u=(T-t1)/(t2-t1);x,y,r=lerp(830,960,u),880-4*150*u*(1-u),lerp(200,420,u)
 elif T<t3:u=(T-t2)/(t3-t2);x,y,r=lerp(960,1010,u),888-4*36*u*(1-u),lerp(420,456,u)
 else:u=ease((T-t3)/.5);x,y,r=lerp(1010,1078,u),892,450+7*math.exp(-(T-t3)*4)*cos((T-t3)*16)
 with L1():
  hgt=sat((890-y)/500);shadow(x,962,lerp(150,60,hgt),18,.55*(1-hgt*.8));vial(x,y,1.35,r,.08,0);[oval(830+130*0+d*(40+200*q),950-60*q,18*(1-q),10*(1-q),'C8B0D8',.4*(1-q),4) for q in(sat((T-t1)/.35),) if 0<q<1 for d in(-1,1)];glow(1050,900,260,'BFC8FF',.35*e(.5,1))
def cloth(x,y,s,rot,t=0,f=0):
 # the napkin around the bottle. f=1: only the part in front
 with at(x,y,s,rot):
  if not f:
   p=sm([(-84,-34),(-40,-66),(20,-60),(66,-44),(88,0),(70,60),(98,118),(40,100),(16,142),(-22,98),(-74,122),(-66,58),(-96,16)]);shadow(8,40,96,90,.35,14);vol(p,'E4DCCB',14,10)
  else:
   p=sm([(-88,-10),(-52,-30),(-6,-16),(44,-34),(86,-6),(72,60),(96,122),(38,104),(14,146),(-24,100),(-76,126),(-66,58)]);vol(p,'F6F0E4',16,11);folds([[(-60,8),(-34,54),(-52,104)],[(0,2),(8,60),(-4,110)],[(56,0),(44,54),(64,100)]],'F6F0E4',.5,6)
def grab_(g):
 # fingers from loose (0) to closed (1) -> pose 'grab88'
 a_,b_=POSE['relax'],POSE['wrap'];POSE['grab88']=([lerp(p,q,g) for p,q in zip(a_[0],b_[0])],[lerp(p,q,g) for p,q in zip(a_[1],b_[1])],*[lerp(p,q,g) for p,q in zip(a_[2:],b_[2:])])
@shot(88)
def s88():
 # the hand comes from above with the napkin under its palm, the fingers close round the bottle, all three lift as one
 cam(1.06,1.0,(20,0));party('fl');pfloor();T=G.s;d=ease((T-.10)/.62);g=ease((T-.70)/.34);u=ease((T-1.14)/.95);X,Y=1078,892
 vx,vy=lerp(X,1010,u),lerp(Y,150,u);hx,hy=(lerp(1300,X,d),lerp(330,Y,d)) if u<=0 else (vx,vy);tl=-12*u+7*(1-d);sw=6*sin((T-1.2)*7)*u*(1-u)*2
 grab_(g)
 with L1():
  shadow(lerp(X,vx,u),962,150*(1-.35*u),18,.55*(1-.8*u));vial(vx,vy,1.35,450+(tl if u>0 else 0),.08,0)
  if u<=0:shadow(hx,962,120*d,16,.25*d*(1-g))
  cloth(hx,hy+4,1.3,tl+sw);cloth(hx,hy+10,1.3,tl+sw,f=1);reach('hansBow',hx+500,hy-1110,hx,hy-10,'grab88',1.5,112+tl,fl=-1,grab=(96,0))
def pocket(fn_in,lower=0):
 # jacket close: what fn_in draws goes behind the pocket edge
 party();mood((-.7,-.7),'FFC98A','0E0C28',.5)
 def fn():
  p=sm([(180,-200,0),(1800,-200,0),(1760,400),(1840,1300,0),(140,1300,0),(240,500)]);vol(p,'23254A',60,44)
  if not lower:
   vol(pl([(560,-200),(1000,-200),(700,900),(620,980)]),'32345E',18,12);fill(pl([(180,-200),(600,-200),(640,940)]),'F0EADC',.95)
   for k in range(4):oval(420+k*40,60+k*250,11,11,'14142E')
  else:
   # the other side pocket: jacket front edge with its button on the right
   line(sm([(1580,-200),(1572,500),(1500,1300)],False),'101028',9);vol(ov(1500,240,34,34),'14142E',9,7);[oval(1500+a*9,240+b*9,3.5,3.5,'4A4C7A') for a in(-1,1) for b in(-1,1)]
  folds([[(1640,100),(1590,420),(1620,700)],[(760,300),(810,480),(790,760)]] if not lower else [[(420,40),(480,300),(440,520)],[(1380,420),(1300,560),(1340,900)]],'23254A',.5,22);x=880 if not lower else 560;vol(rr(x,560,620,60,10),'0C0B22',4,3)
 still('jacket%d'%lower,1,fn)
 with L1():fn_in()
 def front():
  x=880 if not lower else 560;box(x,612,620,480,'23254A');vol(rr(x-20,590,660,92,14),'2E3058',12,9);line([(x,664),(x+620,664)],'151534',5,.8)
 still('jacketf%d'%lower,1,front)
@shot(89)
def s89():
 cam(1,1.08);T=G.s
 def fn():
  # same grip as in 88: down into the pocket, let go in there, the empty hand comes out again
  y=lerp(250,800,act(.05,.85,.04,.0));r=ease((T-.95)/.5);hy=lerp(y,130,r);tl=-12;grab_(1-ease((T-.80)/.2));h=('hansBow',1190+500,hy-1110,1190,hy-10,'grab88',1.5,112+tl)
  yy=y if r<=0 else 800;vial(1190,yy,1.35,450+tl,.08,0);cloth(1190,yy+4,1.3,tl);cloth(1190,yy+10,1.3,tl,f=1);reach(*h,fl=-1,grab=(96,0))
 pocket(fn)
@shot(93)
def s93():
 cam(1,1.12,(0,-20),(0,-10));T=G.s
 def fn():
  k=act(.0,.55,0,.02);f=.5+.5*sin(T*6);u=act(1.25,2.25,.06,.02);y=lerp(760+14*sin(T*7)*(T<1.2),392,u);x=880;kw=dict(grab=(62,30),fl=1);h=('hansBow',1560,y-1120,lerp(1180,x,k),lerp(300,y,k),'pinch',1.5,150)
  reach(*h,**kw)
  if u>0 or 1:nut(x,y+0,1.35,-10);reach(*h,part='thumb',**kw)
  glow(x,y,420,gold,.4*u)
 pocket(fn,1)
@shot(90)
def s90():
 cam(1.0,1.08);party('oath');T=G.T
 for k,(w,x,y,s,a) in enumerate((('club1',190,300,.55,1.1),('club4',1740,300,.55,-1.1),('club2',1450,268,.53,-.9),('joshBow',520,262,.54,.9))):
  n=max(0,sin(pi*sat((G.s-1.3-.35*k)/.7)));F(w,x,y+5*n,s,a,.05+.25*(w=='joshBow'),2*sin(T*.7+k),d=.8,yaw=a*.3,nod=.5*n,L=(x-20,y+640,'relax',30),R=(x+24,y+632,'relax',150))
 dark(.18);p=act(.1,.95,0,.02);f=F('hansBow',960,420,.94,lerp(.2,0,p),-.35,0,talk=.7 if G.t<.85 else 0,brow=-.35,hide='R',shrug=.12*p,gaze=(0,-.15));A(f,'R',lerp(1210,1120,p),lerp(1010,862,p),'flat',lerp(120,197,p),free=1,grab=(60,0),el=(.8,1,.1));[glow(x,980,320,'FFC870',.5) for x in(120,1800)]
@shot(91)
def s91():
 cam(1.02,1.10,(20,40));party();gy=1-.55*e(.5,.9);lucia(1330,430,.82,-.5,.9,5+2*sin(G.T),gy=gy,yaw=.2,gaze=(.5,.75),eyes=.72,nod=.35,shrug=.2);F('hansBow',560,340,.90,None,-.15,0,see=(1330,560),yaw=.45,brow=.15,lean=1)
@shot(92)
def s92():
 # he comes too close: only the distance, his shadow over her and her face tell it
 cam(1.1,1.22,(0,30));party();p=e(.05,.85);sh_=G.s;f=F('lucia',1300,430,.88,lerp(.3,1.4,e(.35,.75)),-.75,lerp(4,10,p),eyes=lerp(.6,.35,p),gaze=(.5,.7),nod=.35,yaw=.25,shrug=.55*p,lean=2.5*p,L=(1240,872,'drape',20,dict(free=1)),R=(1395,850,'drape',200,dict(free=1)))
 with L1():
  fill(sm([(900+110*p,-60,0),(1180+230*p,120),(1220+260*p,420),(1330+250*p,700),(1360+240*p,1250,0),(880,1250,0)]),'0B0618',.40*p,75)
 F('hansBow',lerp(480,760,p),330,1.0,1.7,-.4,lerp(0,5,p),brow=-.4,yaw=.6,lean=3*p,L=(lerp(440,700,p),1010,'relax',80));dark(.28*p,'14061E')
@shot(94)
def s94():
 # an open palm waits, the nut is laid into it, his fingers close, Billy's hand goes back
 cam(1.0,1.09,(0,20),(0,10));ring();ropes();T=G.s;p=act(.35,1.25,0,.02);r=ease((T-2.05)/.7);c=ease((T-2.35)/.45);X,Y=985,770
 h=F('hansBox',1390,330,.80,None,.45+.3*c,0,hide='L',see=(X,Y) if T<2.7 else (640,340),yaw=-.42,lean=-1.5);b=F('billy',590,360,.82,None,1.1,3,hide='R',talk=.8 if T<3 else 0,see=(X,Y) if T<2.2 else (1390,330),yaw=.42,lean=2*p*(1-r));box(-100,-100,2200,1300,'FFD9A0',0,.10)
 hh=(lerp(1110,X+30,act(.0,.8)),lerp(880,Y+44-26*c,act(.0,.8)),'open' if c<.5 else 'hold',lerp(172,176,c));hk=dict(free=1,grab=(80,0),el=(.3,1.25,0),flip=-1) if 0 else dict(free=1,grab=(84,0),el=(.3,1.25,0));A(h,'L',*hh,**hk)
 nx,ny=(lerp(905,X+18,p),lerp(880,Y+4,p)-70*sin(pi*p)) if T<2.05 else (X+18,Y+8)
 bx,by=(nx-6,ny-10) if T<2.05 else (lerp(X+12,800,r),lerp(Y-6,940,r)-40*sin(pi*r))
 bw=(bx,by,'pinch' if r<.25 else 'relax',lerp(28,70,r));bk=dict(free=1,grab=(120,8),el=(-.7,1.1,0));A(b,'R',*bw,**bk)
 with L1():
  if c<.6:nut(nx,ny,.50)
 if r<.25:O(b,'R',*bw,part='thumb',**bk)
 if c>=.5:O(h,'L',*hh,part='thumb',**hk)
@shot(95)
def s95():
 # he holds on to the nut, looks at his fist, steps back
 cam(1.14,1.02,(0,-20));party();p=act(.9,2.5,.04,.02);g=e(.1,.4);x=lerp(790,440,p);w=3*sin(G.s*6)*sin(pi*p);F('lucia',1390,430,.84,.6,-.6,7,eyes=.55,gaze=(.4,.6),nod=.3,yaw=.2,shrug=.35*(1-p),L=(1330,900,'relax',30),R=(1440,890,'relax',150))
 y=340+abs(w)*2;hx,hy=x+185,y+lerp(520,400,g);f=F('hansBow',x,y,.94,lerp(1.2,.5,e(.05,.3)) if G.t<.6 else lerp(.5,-1.0,e(.6,.85)),-.7,-4*p+w*.4,brow=-.6+.5*g,nod=.55*g*(1-e(.6,.8)),gaze=(lerp(.5,-.4,e(.6,.8)),.9*g*(1-e(.6,.8))),lean=-3*p,hide='R',yaw=.15)
 k=dict(free=1,grab=(70,10),el=(.7,1,.1));A(f,'R',hx,hy,'fist',-140,**k);glow(hx,hy-10,200,gold,.35*g*(1-e(.7,1)))
@shot(96)
def s96():
 cam(1.0,1.06,(0,10));party();p=e(-.05,.9);w=sin(G.s*6.5);F('lucia',1420,440,.76,.5,-.7,8,eyes=.5,gaze=(.3,.7),nod=.35,yaw=.15,shrug=.3,L=(1360,860,'relax',30),R=(1468,850,'relax',150))
 F('joshBow',lerp(520,890,p),330+5*abs(w),.86,1.6,.1,1+w,brow=-.5,yaw=.6,lean=2.5+.6*w,L=(lerp(520,890,p)-90+46*w,900,'relax',84,dict(free=1)));F('hansBow',190,430,1.12,.95,only='back',d=1.2,legs=False,tilt=3*e(.3,.8))
@shot(97)
def s97():
 # two people behind him, not touching; he looks over his shoulder, then into nowhere
 cam(1.0,1.12,(0,20));party();u=e(.12,.28)-e(.58,.76);p=e(0,1);F('joshBow',330,356,.56,1.4,-.1,d=.6,yaw=.4,lean=2);F('lucia',lerp(690,700,p),410,.52,.9,-.7,8,d=.6,eyes=.5,yaw=.25,nod=.3,L=(660,700,'relax',30),R=(728,694,'relax',150));dark(.25)
 F('hansBow',1230,430,1.08,lerp(.5,-1.9,u),-.6,-2-3*u,brow=-.5-.3*e(.7,.9),yaw=.25,gaze=(lerp(.15,-.8,u),lerp(.35,.05,u)),eyes=1-.25*e(.8,1))
@shot(98)
def s98():
 cam(1,1.14,(0,30));party('exit')
 with L1(.7):
  box(1230,170,360,760,'150C26',6);shade(1252,192,316,738,'FFE8A8','F2A85A');w=lerp(250,190,G.t);vol(rr(1252,192,w,738,3),'6A4668',14,10);oval(1252+w-24,570,10,12,'E8B85A');glow(1500,560,700,'FFD890',.5);vol(rr(1310,84,200,76,10),'1E5A46',8,6);txt('EXIT',1410,142,52,'B8FFDC','sansb')
  beam([(1500,900),(1568,900),(1500,1250),(700,1250)],'FFD890',.3,30)
 u=e(.25,.5);v=e(.72,.9);F('hansBow',620,420,1.02,lerp(-.2,1.9,u)-.7*v,-.5,2*u,yaw=.35,gaze=(lerp(0,.8,u)-.9*v,.15*v),brow=-.3-.3*v,lean=1.5*u)
@shot(99)
def s99():
 cam(1,1.16,(0,10));party();q=e(.35,.55);u=e(.62,.85);F('hansBow',930,460,1.2,lerp(0,-1.5,u),-.5-.3*q,lerp(5,0,q),brow=-.2-.9*q,eyes=1-.92*(e(.20,.26)-e(.36,.46)),yaw=lerp(.15,-.35,u),lean=-1.8*u,gaze=(lerp(.1,-.7,u),lerp(.5,0,q)),nod=.35*(1-q));dark(.12)
@shot(100)
def s100():
 # palms on the chest first, then shoulder, hips and a step back
 cam(1.05,1.1);party();T=G.s;c=act(.05,.34,.05,0);k=act(.34,1.0,0,.03);z=ease((T-.95)/.3);sh=6*sin(T*80)*(math.exp(-abs(T-.36)*14))
 with at(sh,0):
  jx,jy=lerp(700,370,ease((T-.42)/.62)),344+30*sin(pi*sat((T-.36)/.5));an=lerp(0,-13,k)*(1-.55*z);bx,by=bow(jx,jy,.88,an,'joshBow')
  j=F('joshBow',bx,by,.88,1.5,-.8,-3-10*k*(1-z*.6),yaw=.5,lean=an,hide='LR',brow=.6*k,eyes=1+.1*k);A(j,'L',lerp(560,bx-250,k),lerp(960,690,k),'open' if k>.2 else 'relax',None,free=1,thumb=1)
  h=F('hansBow',1310-110*c-40*k,334,.92,-1.6,-.7,-2,hide='LR',yaw=-.55,lean=-3-6*c+3*z,brow=-1)
  px,py=j.wp(790,905);far=min(1,k*1.25);ex,ey=lerp(px,790,sat(far*1.6-.7)),lerp(py,690,sat(far*1.6-.7));X=lerp(1040,ex,c);Y=lerp(900,ey,c)
  A(h,'R',X+66,Y+52,'flat',196,free=1,grab=(110,0),el=(.2,1.2,.3));A(j,'R',lerp(870,bx+230,k),lerp(960,640,k),'open' if k>.2 else 'relax',lerp(96,-50,k),free=1,thumb=-1);A(h,'L',X,Y-10,'flat',190,free=1,grab=(110,0),el=(.2,1.2,.3))
@shot(101)
def s101():
 # three quarters from behind, into the light: her head on his shoulder, one arm under her back, one under her knees
 cam(1.0,1.12,(0,0),(0,-10));party('exit')
 with L1(.7):box(700,60,600,960,'150C26',6);shade(730,90,540,930,'FFF0C0','F6B468');glow(1000,520,1000,'FFE2A0',.6)
 mood((.3,-1),'FFE2A0','1A0F3A',.6);ph=G.s*4.2;st=abs(sin(ph));z=lerp(.60,.52,G.t);x=960+7*sin(ph);y=lerp(250,268,G.t)+7*st;u=z/.6
 with L1():
  shadow(x+40,y+1010*u+70,300*u,26,.5);DR='E2A233';SK='C98863';HR='22162E'
  f=Fig('hansBow',x,y,z,.9,None,2);f.yaw=.55;f.arm('R',x+262*u,y+382*u,'none',-14,free=1,el=(.6,1.1,-.1));f.arm('L',x-214*u,y+318*u,'none',200,free=1,el=(.8,1,-.1))
  with at(x,y,u,1.5*sin(ph)):
   for q in(0,1):
    p=limb([(214,352+q*16),(318+q*8,276+q*14),(372+q*12,262+q*14),(400+q*14,372+q*8),(408+q*16+5*sin(ph),482+q*6)],[56,50,42,31,20]);vol(p,SK,17,12);vol(sm([(388+q*16+5*sin(ph),470+q*6),(428+q*16+5*sin(ph),472+q*6),(446+q*16+5*sin(ph),520+q*6),(424+q*16+5*sin(ph),532+q*6),(390+q*16+5*sin(ph),500+q*6)]),'8A5A2A',8,6)
   d=sm([(40,262),(170,270),(262,250),(344,238),(388,262),(372,318),(300,372),(200,414),(60,408)]);vol(d,DR,24,17);folds([[(150,300),(240,320),(330,280)],[(120,360),(210,372),(290,342)]],DR,.5,9)
   # her shoulder and head lie on his left arm
   vol(sm([(-90,250),(-170,236),(-214,282),(-200,352),(-90,372)]),DR,18,13);vol(ov(-196,268,40,34),SK,12,9)
   vol(sm([(-150,176),(-196,120),(-262,112),(-312,158),(-318,232),(-282,284),(-296,380+4*sin(ph)),(-276,470+7*sin(ph)),(-244,430+6*sin(ph)),(-228,320),(-184,262)]),HR,24,17)
   for k in range(4):line(sm([(-190-k*24,150+k*4),(-250-k*14,230),(-262-k*6,400+6*sin(ph))],False),'46345A',4,.55)
  fig('hansBow',x,y,z,.95,only='back',legs=True,walk=ph,hide='LR',lean=2-1.2*sin(ph))
  with at(x,y,u,1.5*sin(ph)):
   a=limb([(-158,226),(-74,176),(24,158)],[34,29,22]);vol(a,SK,13,9);vol(ov(38,154,27,19),SK,8,6);[line([(30+q*9,142),(48+q*6,146)],dk(SK,.75),3,.6) for q in range(3)]
@shot(102)
def s102():
 # the flatmate's door: a real frame, a room behind it, Lucia safe on the sofa
 cam(1.02,1.08,(0,20));club('dorm')
 def room():
  shade(640,60,760,1200,'F4D2A0','B07A5A');shade(640,820,760,420,'8A5A48','5E3A34');window(700,190,190,300,('26306E','5A6AB4'));vol(rr(1150,250,150,110,4),'C89A5A',9,7);box(1164,264,122,82,'7A8AB0');vol(rr(676,590,420,270,40),'7E9AA8',20,15);vol(rr(660,690,450,170,34),'8FACBA',20,15)
  vol(sm([(720,716),(790,690),(980,694),(1080,716),(1090,770),(980,790),(760,788)]),'D8B4C8',18,13);vol(ov(752,690,56,40),'F2ECE0',12,9);vol(sm([(706,672),(740,640),(784,652),(790,690),(770,716),(720,720),(700,700)]),'22162E',12,9);vol(ov(766,690,24,28),'C98863',8,6)
 with L1(.8):
  vol(rr(600,20,800,1260,6),'5E3428',14,10);vol(rr(622,42,756,1240,4),'8A5640',12,9)
  with clip(rr(660,80,680,1180,0)):still('dormroom',.7,room,2.5) if 0 else room();glow(980,400,600,'FFD890',.35)
  shade(660,80,40,1180,'2A1A2C','2A1A2C',.35);vol(pl([(1340,80),(1500,20),(1500,1290),(1340,1262)]),'7A4634',14,10);line(pl([(1366,130),(1476,92),(1476,560),(1366,556)]),'5E3428',6,.7);oval(1366,690,11,14,'E8B85A')
 q=e(.45,.7);F('student',1130,410,.80,lerp(-.7,-.4,q),-.4+.3*q,3,talk=.8,brow=-.2,see=None,gaze=(-.6,.1),yaw=-.25,lean=-1,L=(lerp(1060,1000,sin(pi*sat(G.t*1.6))),lerp(900,790,sin(pi*sat(G.t*1.6))),'open',lerp(120,200,sin(pi*sat(G.t*1.6))),dict(free=1,el=(-.8,1.1,0))))
 F('hansBow',350,440,1.12,.8,only='back',d=1.22,legs=False,lean=1,tilt=2*sin(pi*sat((G.s-2.2)/.7)))
@shot(103)
def s103():
 cam(1,1.12,(0,-20),(0,20));office();table(620);T=G.s;p=act(.0,.55,0,.0);r=ease((T-.95)/.7);y=lerp(500,796,p);kw=dict(grab=(104,0),fl=1);hx=lerp(960,1560,r);h=('hans',hx+1040,1130,hx,y+20+70*r-50*sin(pi*r),'wrap' if r<.12 else 'relax',1.4,192)
 with L1():
  lamp(300,520,1.2)
  with at(1400,985,1,0,.62):sheetp(0,0,480,260,-6);lb(-200,-84,400,6,34);end()
  refl(960,905,420);shadow(960,935,110,16,.5*p);reach(*h,**kw);vial(960,y,1.7,0,.08,0);r<.12 and reach(*h,part='fing',**kw);lampglow(300,540,820)
