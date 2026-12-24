# Der Club V8, shots 27-47
from a1 import *
PT=(172,-18)        # tip of the pointing finger
def tilt_sheet(x,y,w,h,rot,title,n=3,sy=.66,c='FBF4E2',size=46,dx=0):
 # a sheet that lies on a table (seen flat from the front)
 with at(x,y,1,0,sy):
  sheetp(0,0,w,h,rot,c);txt(title,dx,-h*.12,size,ink);lb(-w*.36+dx*1.4,h*.08,w*.72-dx*1.4,n,24);end()
@shot(27)
def s27():
 cam(1.10,1.02,(50,-10));office();k=act(.7,1.7,0,.02);r=e(.72,.95);x,y=bow(800,300,.74,5*k*(1-r),'alex')
 a=F('alex',x,y,.74,None,.35+.3*e(.4,.7),3*sin(G.T*1.3),see=(1640,330),hide='LR',talk=.9,yaw=.55,lean=5*k*(1-r));table(820)
 lx=lerp(930,1075,k)
 with L1():lamp(250,690,1.05);lampglow(250,710,700);tilt_sheet(lx+185,945,400,190,-3,'Cambridge',2,size=44,dx=52)
 A(a,'L',650,968,'relax',14,free=1);A(a,'R',lerp(lx-30,lx-190,r),lerp(940,962,r),'flat',-4,free=1)
 with L1(1.25):fig('hans',1690,330+4*sin(G.T*1.2),.92,-.9,only='back',legs=False,lean=-1.5*e(.3,.6),tilt=-3*e(.3,.6))
def openbook(x,y,s=1):
 with at(x,y,s,0,s*.62):
  shadow(10,20,250,120,.45,16);vol(rr(-252,-128,504,256,8),'7A3440',12,9)
  for d in(-1,1):
   vol(sm([(0,-112,0),(d*120,-128),(d*240,-112,0),(d*240,116,0),(d*120,100),(0,118,0)]),'FBF4E2',18,12)
  shade(-206,-84,150,130,'B9874E','6E4A34');oval(-131,-30,34,42,'F0CFA8');fill(sm([(-190,46,0),(-170,14),(-131,6),(-92,14),(-72,46,0)]),'46324E');lb(-206,66,150,2,20);lb(44,-78,160,8,22);line([(0,-108),(0,114)],'C9B79C',5,.7,2)
@shot(28)
def s28():
 cam(1.02,1.08,(-20,10));office();g=.5+.5*sin(G.s*3.1);a=F('alex',610,330,.74,None,.4,2+2*sin(G.T*1.5),see=(1340,350),talk=1,hide='LR',yaw=.45,lean=2)
 h=F('hans',1350,350,.72,None,-.05,-2,see=(610,330),hide='LR',yaw=-.4,lean=2,nod=.12*sin(G.T*2.2));table(820)
 with L1():lamp(230,690,1.0);lampglow(230,710,640);openbook(960,946,.92)
 A(a,'L',560,962,'relax',16,free=1);A(a,'R',918+14*g,820-46*g,'open',-28-10*g,free=1,el=(.3,1,.2))
 A(h,'R',1330,968,'relax',186,free=1);A(h,'L',1292,944,'rest',6,free=1)
@shot(29)
def s29():
 cam(1.02,1.09,(-10,40));office();k=lerp(e(.08,.5),act(.3,1.85,0,.01),.5);r=ease((G.s-2.15)/.6);sx=lerp(860,1090,k);x,y=bow(610,330,.74,5*k*(1-r),'alex')
 a=F('alex',x,y,.74,None,.45,2,see=(1340,350),talk=.8,hide='LR',yaw=.5,lean=5*k*(1-r))
 u=e(.55,.72);h=F('hans',1370,350,.72,None,-.05+.5*u,2-4*u,see=(lerp(sx,610,u),lerp(950,330,u)),hide='LR',yaw=-.4,nod=.5*(1-u),brow=.6*u,lean=1.5);table(820)
 with L1():lamp(230,690,1.0);lampglow(230,710,640)
 A(a,'L',560,964,'relax',16,free=1);A(h,'R',1500,950,'relax',190,free=1);A(h,'L',lerp(1380,1326,ease((G.s-2.5)/.5)),lerp(966,950,ease((G.s-2.5)/.5)),'rest',176)
 with L1():tilt_sheet(sx+30,952,420,200,-2,'Stipendium',2,size=46,dx=44)
 A(a,'R',lerp(sx-222,730,r),lerp(944,960,r),'flat',lerp(2,14,r),free=1)
@shot(30)
def s30():
 cam(1.0,1.08);desk('4E3240',400,200)
 with L1():
  sheetp(640,530,800,560,-5,'F6ECD6')
  with clip(pl([(-370,-250),(370,-250),(370,250),(-370,250)])):
   shade(-370,-250,740,500,'8FB2CC','E9D3B0');shade(-290,-60,580,270,'EFE2C8','B29C88');fill(pl([(-320,-60),(0,-196),(320,-60)]),'E6D6BA');fill(pl([(-236,-76),(0,-172),(236,-76)]),'C8B498');[vol(rr(-250+k*139,-50,48,250,4),'FBF1DC',8,6) for k in range(4)];box(-50,60,68,150,'4A2C34');box(-330,200,660,50,'9C8A80')
   txt('PITT CLUB',0,-94,44,'5A3A3A','serif')
  end()
  P_=((1240,390,-7),(1500,520,5),(1290,730,-3))
  for k,w in enumerate(('club1','club2','josh')):
   t0=.9+k*1.15;a=ease((G.s-t0)/.75);r=ease((G.s-t0-.85)/.4)
   if a>0:
    X,Y,R=P_[k];y=lerp(1480,Y,a);x=lerp(X+90,X,a);h=(x+66,y+178+r*760,'sheet',-92+R);G_=('alex',x+260,y+900+r*760)
    if r<1:reach(*G_,*h[:3],1.25,h[3],grab=(70,-10))
    sheetp(x,y,270,330,R)
    with clip(pl([(-118,-148),(118,-148),(118,92),(-118,92)])):
     shade(-118,-148,236,240,'6C7CA4','2E3860')
     with photo():fig(w,0,-32,.44,[.5,-.4,.3][k],[-.1,.1,.5][k],legs=False)
    lb(-76,118,152,1,20);end()
    if r<1:reach(*G_,*h[:3],1.25,h[3],grab=(70,-10),part='thumb')
@shot(31)
def s31():
 cam(1,1.1,(0,-20),(0,10));mood((-.4,-.8),'BFC8FF','0C1034',.55);still('c_sky',.1,nightsky);still('spire',.3,lambda:spires(-100,420,2100,860,0))
 B=[(.0,1650,250),(.85,1120,470),(1.55,1010,360),(2.2,860,560),(2.9,760,470),(3.5,820,600)];s=G.s;x,y=B[-1][1:]
 for (a,x0,y0),(b,x1,y1) in zip(B,B[1:]):
  if a<=s<b:u=(s-a)/(b-a);u=u*u*(1.6-.6*u) if B.index((b,x1,y1))%2 else ease(u);x,y=lerp(x0,x1,u),lerp(y0,y1,u)-40*sin(pi*u)
 tap=max((sat(1-abs(s-t)/.16) for t in(.85,2.2,3.5)),default=0);near=1-min(1,min(abs(s-t) for t in(.85,2.2,3.5))/.6)
 with L1():
  with alpha(.30):moth(x+70-46*near,y+26,1.0,14*sin(G.T*3))
  tap>0 and [line(ov(x,y,(60+60*k)*(1.5-tap),(60+60*k)*(1.5-tap)),'E9EEFF',4,.22*tap,2) for k in(1,2)]
  fill(pl([(660,-100),(820,-100),(420,1200),(240,1200)]),'DCE6FF',.05,4);fill(pl([(1500,-100),(1600,-100),(1240,1200),(1130,1200)]),'DCE6FF',.05,4)
  for X in(620,1300):vol(rr(X-14,-200,28,1450,4),'3A2638',8,6)
  vol(rr(-200,300,2320,24,4),'3A2638',7,5);vol(rr(-200,860,2320,54,6),'5A3846',14,10);curtain(-160,-100,330,1100,'6B3448');curtain(1750,-100,330,1100,'6B3448')
 moth(x,y,1.15,14*sin(G.T*3)+12*tap);glow(x,y,420,gold,.25)
@shot(32)
def s32():
 cam(1,1.12,(0,20));office();t=e(.62,.76);f=F('alex',850,440,1.06,lerp(-.35,1.25,t),-.4,-3*e(.2,.5)+2*t,eyes=1-.95*(e(.36,.44)-e(.56,.64)),brow=-.3,gaze=(lerp(-.2,.7,t),lerp(.45,0,t)),nod=.3*(e(.05,.3)-t),yaw=.1+.2*t)
 with L1():lamp(260,770,1.25);lampglow(260,790,900)
# ---------- 33-36 the car ----------
@shot(33)
def s33():
 cam(1,1.06,(-40,30));hills();ph=G.T*4.4;p=G.t;x=lerp(700,860,p);y=352+7*cos(2*ph);u=e(.45,.6)
 f=F('hans',x,y,.72,lerp(.9,1.7,u),-.15+.35*u,2*sin(ph),scarf=True,hide='R',yaw=.15,lean=1.2*sin(ph)+1,gaze=(.7*u,-.1-.1*u),nod=.2*(1-u))
 a=(x+232,y+440+5*sin(ph),'wrap',-34+3*sin(ph));A(f,'R',*a,grab=(104,0),free=1,el=(-1,1,0))
 sc=lambda:(vol(rr(-150,-27,300,54,26),'FBF1DA',12,9),line(ov(146,0,9,24),'CDBB98',4,.8),box(-17,-29,34,58,red),box(-17,-29,34,58,'FFFFFF',0,.08))
 with L1(),at(a[0],a[1],1,56+3*sin(ph)):sc()
 O(f,'R',*a,grab=(104,0),free=1,el=(-1,1,0));sprk(24)
def widepath():
 def fn():
  p=sm([(1030,742,0),(1080,742,0),(1200,800),(1310,880),(1500,1000),(1840,1260,0),(300,1260,0),(560,1000),(800,880),(960,800)]);q=sk.Path(p);line(p,'8FB878',22,.55,8);fill(p,'E8D6B0',1,1.5)
  with clip(p):[line(sm([(1055,744),(1075+d*34,810),(1050+d*110,890),(1030+d*240,1010),(1060+d*430,1260)],False),'C9B088',18,.55,5) for d in(-1,1)];dabs(90,400,760,1200,480,['D6C094','F6E8C8','BFA67C'],(8,30),(3,6),.5,8)
 still('wpath',.6,fn)
@shot(34)
def s34():
 cam(1,1.06);hills();widepath();p=e(0,.86);stop=1-sat(abs(G.t-.88)/.07);sc=lerp(.20,1.12,p**1.35);by=lerp(784,1006,p**1.35);x=lerp(1090,1062,p)+18*sin(p*3.1);y=by-150*sc+(2+3*(1-p))*sin(G.T*23)*(G.t<.85)
 with L1(.8),at(x,y,sc):
  shadow(0,150,340,30,.5);[vol(rr(d*220-46,40,92,116,20),'15162E',14,10) for d in(-1,1)];r_=sm([(-230,-60,0),(-186,-200),(0,-222),(186,-200),(230,-60,0)]);vol(r_,'C93C4C',20,14);w_=sm([(-190,-64,0),(-158,-176),(0,-192),(158,-176),(190,-64,0)]);fill(w_,'9CC4DC')
  with clip(w_):
   box(20,-150,110,120,'5A3A4C',30);fig('alex',74,-104,.27,lerp(0,-1.2,e(.8,.95)),.2+.9*e(.72,.92),legs=False);line(ov(74,-34,54,30),'1A1428',9);[oval(74+d*46,-46,11,10,'F0C0A0') for d in(-1,1)];fill(pl([(-150,-60),(-70,-200),(-20,-200),(-100,-60)]),'FFFFFF',.20,2)
  vol(sm([(-290,96,0),(-300,0),(-250,-62),(0,-76),(250,-62),(300,0),(290,96,0)]),'D6424F',24,18);line(sm([(-240,-40),(0,-54),(240,-40)],False),'F28A8A',6,.5,2);box(-150,-4,300,40,'5E1F30',12);[line([(-136,6+k*12),(136,6+k*12)],'D8A0A4',3,.6) for k in range(3)];box(-104,50,208,42,'F6EEDC',6);txt('CB·74',0,83,34,ink,'sansb');[(vol(ov(d*226,4,40,36),'FFF6DA',8,6),line(ov(d*226,4,42,38),'C9CCD8',6)) for d in(-1,1)];vol(rr(-306,96,612,30,14),'B8BFD0',8,6)
 with L1(1.2):fig('hans',300,350,.92,.9,only='back',scarf=True,legs=False,tilt=2*e(.3,.7),lean=1)
 sprk(20)
@shot(35)
def s35():
 k=act(.35,.62,0,.02)-act(.62,.92,0,.02)+.8*act(1.0,1.2,0,.02)-.8*act(1.2,1.5,0,.02);cam(1.04,1.08);hills()
 F('hans',900,440+20*k,1.06,1.25,lerp(-.1,.95,e(.1,.55)),1,scarf=True,nod=1.05*k,gaze=(.75,-.25-.35*k),yaw=.35,lean=1.5*k,brow=.3)
@shot(36)
def s36():
 cam(1.0,1.06,(20,-10));mood((.7,-.7),'FFF0C4','2A2A52',.5)
 with at(-((G.T*260)%1)*0,0):
  still('hfar',.12,lambda:None);shade(-200,-200,2320,1000,'8CC4DE','FFEFC8')
  for c,b,v,sd in(('A4C6C4',420,30,1),('7DB296',520,90,2.6)):fill(sm([(-300,b+60,0)]+[(-300+k*115,b+50*sin((k*115+G.T*v)*.0055+sd)) for k in range(24)]+[(2400,900,0),(-300,900,0)]),c,1,2)
  for k in range(9):bush((k*300-G.T*330)%2700-300,640+10*sin(k*3),120,80,['3C8A66','2F7A60'][k%2],k)
 j=2.2*sin(G.T*17)+1.4*sin(G.T*11);W=sm([(300,650,0),(450,170),(600,90),(1530,90),(1640,170),(1690,650,0)])
 with L1(),at(0,j):
  with clip(W):
   fill(rr(260,60,1480,640),'3A3A5E',.20);vol(rr(560,300,250,460,60),'4A2E40',20,14);vol(sm([(1330,700,0),(1360,600),(1500,560),(1720,570,0),(1720,700,0)]),'4A2838',16,12)
   u=e(.50,.62)-e(.86,.96)*.6;f=fig('alex',850,330,.74,1.55-.35*u,.1+1.0*e(.5,.75),2*sin(G.T*1.2),hide='LR',legs=False,yaw=.6,gaze=(.55-.3*u,.05))
   st=5*sin(G.T*2.3);cx,cy=1230,560
   with at(cx,cy,1,10):
    pass
   P0=lambda a:(cx+58*cos(a)-20*sin(a),cy+150*sin(a)+10*cos(a))
   ar,al=P0(-.62+st*.01),P0(2.75+st*.01)
   A2=dict(grab=(104,0),free=1);f.arm('R',*ar,'wrap',-14,**A2)
   line([(cx+10,cy+10),(cx+170,cy+130)],'1A1428',30)
   ring_=[P0(a) for a in np.arange(0,6.28,.35)];line(sm(ring_),'1A1428',27);line(sm([(x-4,y-3) for x,y in ring_]),'4A4058',7,.8,2);line([P0(2.9),P0(-.24)],'2A2238',18);oval(cx,cy,22,34,'2A2238')
   f.arm('R',*ar,'wrap',-14,part='fing',**A2);f.arm('L',*al,'wrap',-8,**A2)
   fill(pl([(700,60),(860,60),(560,700),(380,700)]),'FFFFFF',.10,4)
 def body():
  o=sk.Path().addRect(sk.Rect.MakeXYWH(-200,-200,2320,1450));o.addPath(W);o.setFillType(sk.PathFillType.kEvenOdd);fill(o,'D6424F');shade(-200,660,2320,600,'DA4754','7E2338');line(W,'2A1828',26);line([(-200,770),(2120,770)],'F28A8A',8,.6);vol(rr(480,810,160,36,14),'E9E4EC',8,6);line(sm([(1700,660),(1712,900),(1690,1250)],False),'8A2A3A',7,.8);line(sm([(380,660),(390,900),(400,1250)],False),'8A2A3A',7,.8)
  vol(sm([(1640,560,0),(1790,540),(1830,610),(1790,680),(1640,660,0)]),'C93C4C',14,10)
 with at(0,j):still('redcar2',1,body)
# ---------- 37-47 billy, club night, hospital ----------
@shot(37)
def s37():
 cam(1,1.08);desk('3E3A54',500,200)
 with L1():
  idcard(960,560,1.05,-5+2*G.t,0);lb(-140,-120,420,1,30);txt('Hans Stichler',190,20,92,ink,'serif',e(.12,.34));line([(-130,52),(500,52)],'8FA2AE',3);lb(-130,110,560,3,40);idend()
  k=e(.12,.34);u=e(.40,.62);reach('hans',2150,1420,lerp(1010,1560,k)+640*u,lerp(620,565,k)+560*u,'point' if u<.01 else 'relax',1.25,None,grab=PT) if .02<G.t<.95 else None
def boxg(f,side,x,y,rot=None,**k):
 A(f,side,x,y,'fist',rot if rot is not None else (-60 if side=='L' else -120),item=(lambda:glove(66,0,.86,90)) if 0 else None,**k)
@shot(38)
def s38():
 cam(1.02,1.07,(0,-15));ring();ropes();mat();b=8*sin(G.T*3.2);k=act(.45,1.2);n=act(1.6,1.85,0,.05)-act(1.85,2.2,0,.02)
 bx,by=lerp(1400,1310,k),322
 h=F('hansBox',690,350+b*.5,.76,None,.1+.75*e(.35,.6),-1,see=(bx,by),hide='LR',yaw=.4,lean=1);box_arm(h,'L',570,800+b);box_arm(h,'R',838,812+b)
 f=F('billy',bx,by,.78,None,.9,-3-2*k,see=(690,350),hide='L',talk=.8,yaw=-.45,lean=-4*k)
 A(f,'L',lerp(1010,874,k),lerp(820,606-16*n,k),'drape',lerp(200,164,k),free=1,grab=(70,0))
@shot(39)
def s39():
 cam(1,1.08,(-10,20));club();t=G.T
 with L1(.75):
  fig('club4',1230,232,.40,.4,only='back',legs=True)
  fig('club1',215,262,.46,1.5,.5,2*sin(t*1.7),yaw=.7,talk=.9,legs=True,L=(262,470,'open',-30));fig('club3',455,250,.46,-1.5,.7,-2*sin(t*1.3),yaw=-.7,legs=True,R=(420,520,'relax',120))
 u=e(.35,.6);bx,hx=lerp(640,800,G.t),lerp(1000,1150,G.t);ph=t*3.6
 with L1(.88):fig('club2',1610,268,.60,None,-.5-.4*u,-3*u,see=(bx,330),yaw=-.6,brow=-1,lean=-2*u,legs=True)
 F('hans',hx,338+5*cos(2*ph+1),.72,lerp(-1.1,1.4,e(.45,.62)),lerp(.35,-.25,e(.5,.7)),0,yaw=.3,lean=1*sin(ph+1),gaze=(lerp(-.5,.8,e(.42,.56)),0))
 F('billy',bx,356+6*cos(2*ph),.74,lerp(1.3,.6,e(.6,.8)),.8-.3*e(.7,.9),2*sin(ph),yaw=.35,lean=1.3*sin(ph),talk=.8*(G.t<.5),R=(bx+110,826,'open',-46,dict(free=1,el=(-.7,1.2,0),thumb=-1,mix=1-e(.50,.62))))
HITS=(.42,1.02,1.92,2.72)
def struck(s):
 # how far Billy is thrown (swings back a little) and how much stays, plus the two fists
 h=0;w=0;F_=[0,0]
 for k,t in enumerate(HITS):
  d=s-t
  if d>0:h+=math.exp(-d*5.2)*cos(d*9);w+=.25*ease(d/.35)
  F_[k%2]=max(F_[k%2],ease(sat((d+.17)/.15)) if d<0 else 1-ease(d/.36));F_[k%2]-=.22*ease(sat((d+.42)/.22))*(d<-.17) if -.42<d<-.17 else 0
 return h,w,F_
@shot(40)
def s40():
 # four hits, on the four sounds; only the push and the look away are shown
 cam(1.04,1.12,(-10,30));club();h,w,fs=struck(G.s);sh=7*sin(G.T*70)*sat(h-.5)*2
 with at(sh,sh*.5):
  an=-7*h-13*w;bx,by=bow(800-40*w,350,.84,an,'billy',150*w)
  F('billy',bx,by,.84,lerp(1.4,.5,w)-1.1*max(0,h),-.5-.4*w,-9*h-10*w,lean=an,eyes=1-.95*sat(h*1.3)-.25*w,yaw=.45-.25*max(0,h),nod=.55*w,brow=.4,shrug=.5*w,
    L=(bx-40+30*h,by+lerp(560,500,w),'open' if w<.6 else 'relax',lerp(-30,-5,w),dict(free=1)),R=(bx+lerp(292,300,w)+20*h,by+lerp(372,318,w)-10*h,'open',lerp(-70,-96,w),dict(free=1,el=(.1,1.3,.5),thumb=1)))
  ax=1420-60*max(fs)-50*w;f=F('club2',ax,280+10*max(fs),.92,-1.6,-.9,-2,lean=-4-6*max(fs),brow=-1,hide='LR',yaw=-.55+.35*(fs[0]-fs[1]))
  for k,sd in((1,'R'),(0,'L')):
   p=fs[k];gx,gy=(ax-210,520) if sd=='L' else (ax-70,650);A(f,sd,lerp(gx,bx+240,p),lerp(gy,by+330,p),'fist',lerp(236,180,sat(p)),free=1,el=(.15,1.3,.1),thumb=-1)
 glow(bx+190,by+320,360,'FFF2D8',.55*sat(h*1.6-.8));dark(e(.78,1)*.45)
@shot(41)
def s41():
 cam(1.03,1.09,(-10,20));club();p=act(0,.55,0,.03);q=act(.35,.8);b=F
 f=F('club2',1590+50*q,300,.88,-1.6,-.8,1*q,brow=-.9,yaw=-.5,lean=3*q,see=(980,330),L=(lerp(1300,1352,q),lerp(660,965,q),'fist',lerp(230,100,q),dict(free=1,thumb=-1)))
 hx=lerp(760,950,p);an=-16;bx,by=bow(585,430,.80,an,'billy',60);k=e(-.25,.12)
 h=F('hans',hx,320,.86,None,-.45,0,see=(1600,300),hide='LR',brow=-.8,yaw=.35,lean=3*(1-p)+1.5);ha=(lerp(560,276,k),by+lerp(330,262,k),'drape',lerp(150,116,k));kw=dict(free=1,z=-60,grab=(60,0));A(h,'L',*ha,**kw)
 F('billy',bx,by,.80,.6,-.8,-9,lean=an,eyes=.55,nod=.6,yaw=.25,shrug=.4,R=(bx+130,by+500,'relax',160),L=(bx+20,by+560,'relax',20))
 OH(h,'L',*ha,**kw)
 A(h,'R',lerp(1130,1262,q),lerp(700,560,q),'open',-72,free=1,el=(.5,1,0))
@shot(42)
def s42():
 cam(1,1.1,(-30,30));hospital();ph=G.T*5;hx=lerp(980,1060,G.t);hy=330+6*cos(2*ph);an=9;bx,by=bow(hx-430,hy+165,.74,an,'billy');bx+=20
 pb=P('billy',bx,by,.74,.3,an);ba=(hx+150,hy+232,'drape',60);kb=dict(free=1,z=-50,grab=(60,0))
 with L1():pb.arm('R',*ba,**kb)
 f=F('hans',hx,hy,.78,None,-.35,-1,see=(bx,by),hide='L',yaw=.15,lean=2+1.2*sin(ph),brow=.4)
 OH(pb,'R',*ba,**kb)
 A(f,'L',bx+40,by+560,'none',180,free=1,z=-60)
 F('billy',bx,by,.74,1.0,-.75,12+2*sin(ph),lean=an+1.5*sin(ph),eyes=.5,hide='R',nod=.55,yaw=.3,shrug=.5,L=(bx+70,by+520,'relax',12))
@shot(43)
def s43():
 cam(1,1.12,(0,-40),(0,-10));counter()
 with L1():
  vol(rr(350,90,720,900,18),'8A6248',20,14);sheetp(710,560,640,800,0,'FAFBF8');txt('Aufnahme',0,-296,64,'2A5870')
  for k,a in enumerate(('Name:','Ausweis:','Adresse:','Datum:')):txt(a,-272,-176+k*124,42,'4A6070','sansb',left=True);line([(-272,-142+k*124),(272,-142+k*124)],'A9BCC4',3)
  txt('Billy',-20,-178,56,'2B3366','hand' if 0 else 'serifi',left=False);end();vol(rr(610,66,200,76,14),'C9CED6',10,8)
  k=e(.02,.32);tap=8*max(0,sin((G.s-1.0)*9))*(1<G.s<1.75);fill(rr(620,452,370,66,8),'F4C64A',.42*e(.25,.4));txt('?',900,506,66,'D23C4C','sansb',e(.42,.55))
  reach('billy',2250,1300,lerp(1500,1012,k)-tap,lerp(980,536,k)-tap*.6,'point',1.45,None,grab=PT)
@shot(44)
def s44():
 cam(1.02,1.07);counter();p=ease(sat(G.s/1.15));p=lerp(p,sat(G.s/1.15),.15);r=ease((G.s-1.45)/.6);x=lerp(2150,930,p);R=-4;ex,ey=x+512,560+(-18);n=(ex+860*r,ey+330*r);h=('hans',ex+720+860*r,ey+520+330*r,*n,'sheet' if r<.25 else 'relax',1.45,196);kw=dict(grab=(70,-10),fl=1)
 with L1():
  r<.25 and reach(*h,**kw)
  idcard(x,540,.92,R);txt('Hans',130,0,96,ink,'serif');lb(-130,60,560,3,44);idend()
  reach(*h,part='thumb' if r<.25 else None,**kw)
@shot(45)
def s45():
 cam(1,1.12,(0,20));hospital();u=turn(.52,-.35,1.15);k=e(.52,.62);F('hans',860,500,1.4,u,-.3-.15*k,1-2*k,eyes=lerp(.66,1.1,e(.44,.52)),brow=lerp(-.2,.7,e(.18,.26))-.3*k,gaze=(lerp(-.25,.8,k),lerp(.95,.05,k)),nod=lerp(.75,0,k),yaw=.25*k)
@shot(46)
def s46():
 cam(1,1.08,(0,-20));counter();j=3*sin(G.T*1.4)
 with L1():
  hr=('billy',2250,1330,1408,640+j,'sheet',1.45,192);kw=dict(grab=(70,-10),fl=1);reach(*hr,**kw)
  idcard(880,510+j,1.0,-6+2*G.t);k=e(.25,.6);fill(rr(10,-86,290*k,116,8),gold,.55);txt('Hans',150,4,104,ink,'serif');lb(-130,60,560,3,44);idend()
  reach(*hr,part='thumb',**kw)
@shot(47)
def s47():
 cam(1,1.1,(0,20));hospital();u=e(.38,.52);F('billy',880,450,1.08,lerp(-.4,1.2,u),-.15+.75*e(.55,.85),-3*e(.5,.8),brow=.35*u,eyes=lerp(.66,1,u),gaze=(lerp(-.2,.7,u),lerp(.95,0,u)),nod=.75*(1-u)+.35*(act(2.2,2.5)-act(2.5,2.9)),yaw=.25*u)
