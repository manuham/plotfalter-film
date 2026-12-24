# Plotfalter V8 drawing engine (Claude Opus 5.6, 2026-12-24). Everything is drawn in code with skia, no After Effects.
# New in V8: heads turn smoothly between the five drawn angles, bodies turn (yaw), arms start at the right shoulder (the far arm
# comes from behind the body), eyes look, blinks are irregular, hands have real grips, legs walk with planted feet.
# Parts: paint helpers, painted volume (vol), camera with depth layers, figure rig (faces from cast.json, new bodies), finish.
import skia as sk,numpy as np,cv2 as cv,json,math,os
from math import sin,cos,pi,hypot,atan2,degrees
from functools import lru_cache
from contextlib import contextmanager
from pathlib import Path
cv.setNumThreads(1)
HERE=Path(__file__).parent
W,H,FPS=1920,1080,30
D=json.loads((HERE/'cast.json').read_text('utf8'))
D['student']=json.loads(json.dumps(D['charlotte']).replace('8A4A3A','352338').replace('7A3F32','2A1C2E').replace('A8604A','55405C'))
class G: C=None;T=0.;t=0.;s=0.;d=1.;light=(-1,-.7);key='FFE3B0';amb='1A1B45';sh=.5;z=1;cx=0;cy=0;shot=0
ink='101431';navy='1C2453';gold='FFC16A';red='E0475C';aqua='4AD4C7';teal='1B8A90';skin='F2B08C';paper='FFF1D4';white='FFFDF4';wine='74384B'

# ---------- numbers and colours ----------
def sat(x):return max(0.,min(1.,x))
def ease(x):x=sat(x);return x*x*(3-2*x)
def e(a=0,b=1):return ease((G.t-a)/(b-a))          # progress inside the shot, 0..1
def sec(a,b):return ease((G.s-a)/(b-a))            # progress in seconds since the shot began
def lerp(a,b,p):return a+(b-a)*p
def back(p,k=1.6):p=sat(p);return 1+(k+1)*(p-1)**3+k*(p-1)**2
def act(t0,t1,ant=.10,over=.05):
 # a move in seconds with a small wind-up before and a small overshoot after it
 x=sat((G.s-t0)/(t1-t0));k=ease(x);return k-ant*sin(pi*sat(x/.28))*(1-sat(x/.28))*1.6+over*sin(pi*sat((x-.72)/.28))
def spring(t0,f=1.9,z=.30):
 # settles after a hit or a stop: 0 before t0, swings around 1 and comes to rest
 t=G.s-t0
 return 0. if t<=0 else 1-math.exp(-z*2*pi*f*t)*cos(2*pi*f*t*(1-z*z)**.5)
def hit(t0,up=.10,down=.35):t=G.s-t0;return sat(1+t/up)**2 if t<0 else (1-sat(t/down))**1.6
def noise(sd,f=1.):T=G.T*f;return .5*sin(T*1.31+sd*2.1)+.32*sin(T*2.17+sd*5.3)+.18*sin(T*3.71+sd*1.7)
def rgb(c):return int(c[:2],16),int(c[2:4],16),int(c[4:],16)
@lru_cache(4096)
def mixc(a,b,p):return ''.join(f'{int(round(x+(y-x)*p)):02X}' for x,y in zip(rgb(a),rgb(b)))
def dk(c,f=.75):return ''.join(f'{max(0,min(255,int(v*f))):02X}' for v in rgb(c))
@lru_cache(4096)
def col(c):return int(c,16)|0xff000000
def paint(c,a=1.,w=0,blur=0,mode=None,cap=True):
 p=sk.Paint(Color=col(c),AntiAlias=True);p.setAlphaf(sat(a))
 if w:
  p.setStyle(sk.Paint.kStroke_Style);p.setStrokeWidth(w)
  if cap:p.setStrokeCap(sk.Paint.kRound_Cap);p.setStrokeJoin(sk.Paint.kRound_Join)
 if blur:p.setMaskFilter(sk.MaskFilter.MakeBlur(sk.BlurStyle.kNormal_BlurStyle,blur))
 if mode:p.setBlendMode(mode)
 return p
SCREEN=sk.BlendMode.kScreen;MULT=sk.BlendMode.kMultiply;PLUS=sk.BlendMode.kPlus

# ---------- paths ----------
def rr(x,y,w,h,k=0):return sk.Path().addRoundRect(sk.Rect.MakeXYWH(x,y,w,h),k,k)
def ov(x,y,a,b=None):b=a if b is None else b;return sk.Path().addOval(sk.Rect.MakeXYWH(x-a,y-b,2*a,2*b))
def pl(pts,close=True):return sk.Path().addPoly([(float(a),float(b)) for a,b in pts],close)
def sm(pts,close=True,k=1.):
 # smooth curve through points; a third value 0 makes a corner
 n=len(pts);p=sk.Path();p.moveTo(*pts[0][:2])
 def tan(i):
  if len(pts[i])>2 and not pts[i][2]:return 0,0
  a=pts[(i-1)%n] if close else pts[max(0,i-1)];b=pts[(i+1)%n] if close else pts[min(n-1,i+1)]
  return (b[0]-a[0])*k/6,(b[1]-a[1])*k/6
 for i in range(n if close else n-1):
  j=(i+1)%n;u=tan(i);v=tan(j);a=pts[i];b=pts[j]
  p.cubicTo(a[0]+u[0],a[1]+u[1],b[0]-v[0],b[1]-v[1],b[0],b[1])
 if close:p.close()
 return p
def union(q,p):
 # skia sometimes fails on rare shapes: move one of them by a hair and try again
 for n in range(8):
  try:
   t=sk.Path(p);n and t.offset(.07*n,-.05*n);z=sk.Op(q,t,sk.PathOp.kUnion_PathOp)
   if z is not None:return z
  except RuntimeError:pass
 z=sk.Path(q);z.addPath(p);z.setFillType(sk.PathFillType.kWinding);return z
def join(*ps):
 q=ps[0]
 for p in ps[1:]:
  q=union(q,p)
 return q
def limb(pts,rad):
 # tapered tube through points
 parts=[]
 for (a,b),ra,rb in zip(zip(pts,pts[1:]),rad,rad[1:]):
  dx,dy=b[0]-a[0],b[1]-a[1];L=hypot(dx,dy) or 1;nx,ny=-dy/L,dx/L
  parts.append(pl([(a[0]+nx*ra,a[1]+ny*ra),(b[0]+nx*rb,b[1]+ny*rb),(b[0]-nx*rb,b[1]-ny*rb),(a[0]-nx*ra,a[1]-ny*ra)]))
 for p,r in zip(pts,rad):parts.append(ov(*p,r))
 return join(*parts)

# ---------- painting ----------
def fill(p,c,a=1.,blur=0,mode=None):G.C.drawPath(p,paint(c,a,0,blur,mode))
def line(p,c,w,a=1.,blur=0):
 if not isinstance(p,sk.Path):p=pl(p,False)
 G.C.drawPath(p,paint(c,a,w,blur))
def box(x,y,w,h,c,k=0,a=1.):G.C.drawRoundRect(sk.Rect.MakeXYWH(x,y,w,h),k,k,paint(c,a))
def oval(x,y,a,b,c,al=1.,blur=0):G.C.drawOval(sk.Rect.MakeXYWH(x-a,y-b,2*a,2*b),paint(c,al,0,blur))
@contextmanager
def clip(p):
 G.C.save();G.C.clipPath(p,doAntiAlias=True)
 try:yield
 finally:G.C.restore()
@contextmanager
def at(x=0,y=0,s=1.,rot=0.,sy=None):
 G.C.save();G.C.translate(x,y);G.C.rotate(rot);G.C.scale(s,s if sy is None else sy)
 try:yield
 finally:G.C.restore()
@contextmanager
def alpha(a):
 G.C.saveLayerAlpha(None,int(255*sat(a)))
 try:yield
 finally:G.C.restore()
def vol(p,c,d=22,b=16,sh=None,rim=.4,rd=7,grad=0.):
 # painted volume: base colour, soft shadow on the side away from the light, thin warm light on the other side
 sh=G.sh if sh is None else sh
 fill(p,c);r=p.getBounds();m=d+b*3+20
 big=sk.Rect.MakeLTRB(r.left()-m,r.top()-m,r.right()+m,r.bottom()+m)
 lx,ly=G.light;n=hypot(lx,ly) or 1;lx/=n;ly/=n
 with clip(p):
  if grad:shade(r.left(),r.top(),r.width(),r.height(),c,dk(c,1-grad))
  if sh:
   q=sk.Path(p);q.offset(lx*d,ly*d);q.addRect(big);q.setFillType(sk.PathFillType.kEvenOdd)
   fill(q,mixc(dk(c,.5),G.amb,.35),sh,b)
  if rim:
   q=sk.Path(p);q.offset(-lx*rd,-ly*rd);q.addRect(big);q.setFillType(sk.PathFillType.kEvenOdd)
   fill(q,mixc(c,G.key,.75),rim,max(1.5,rd*.5))
def shade(x,y,w,h,c1,c2,a=1.,mid=None,side=False):
 p=sk.Paint();cs=[col(c1),col(c2)] if mid is None else [col(c1),col(mid),col(c2)]
 p.setShader(sk.GradientShader.MakeLinear([(x,y),(x+w,y) if side else (x,y+h)],cs));p.setAlphaf(a);p.setDither(True)
 G.C.drawRect(sk.Rect.MakeXYWH(x,y,w,h),p)
def glow(x,y,r,c=gold,a=.3,mode=SCREEN):
 p=sk.Paint();p.setShader(sk.GradientShader.MakeRadial((x,y),r,[col(c),(col(c)&0xffffff)|0x55000000,col(c)&0xffffff],[0,.42,1]));p.setAlphaf(sat(a));p.setBlendMode(mode)
 G.C.drawCircle(x,y,r,p)
def beam(pts,c='FFE3B0',a=.14,b=26):fill(pl(pts),c,a,b,SCREEN)
def shadow(x,y,a,b,al=.4,bl=14):oval(x,y,a,b,'05061A',al,bl)
def sprk(n,c='FFE9C0',a=.5,sp=12,seed=3,r=2.6,y0=0,y1=1080):
 # floating dust in the light
 for k in range(n):
  h=(k*7919+seed*131)%9973/9973;g=(k*5407+seed*977)%9967/9967
  x=(h*2100+G.T*sp*(.4+g)+30*sin(G.T*.7+k))%2100-90;y=y0+((g*(y1-y0)-G.T*sp*.5*(.3+h))%(y1-y0))
  oval(x,y,r*(.5+h),r*(.5+h),c,a*(.4+.6*abs(sin(G.T*.9+k))),1.2)
FONTS={'serif':'georgiab','serifi':'georgiai','sans':'segoeui','sansb':'segoeuib','hand':'segoeprb','script':'segoescb'}
def outline(p):
 # path as plain numbers: move 0, line 1, quad 2, cubic 4, close 5
 r=[]
 for v,q in p:
  n=int(getattr(v,'value',v));q=[(float(z.x()),float(z.y())) for z in q]
  if n==6:break
  assert n!=3
  r.append((n,[] if n==5 else [c for z in (q[-1:] if n in(0,1) else q[1:]) for c in z]))
 return r
@lru_cache(None)
def glyphs(s,f,size):
 # text as an outline; baked outlines (text.bin) are used where the fonts are missing (render machines)
 k=f'{s}|{f}|{size}'
 if k in BAKED:
  w,b=BAKED[k];p=sk.Path()
  for v,q in b:[p.moveTo,p.lineTo,p.quadTo,p.conicTo,p.cubicTo,p.close][v](*q)
  return w,p
 h=sk.Font(sk.Typeface.MakeFromFile('C:/Windows/Fonts/'+FONTS[f]+'.ttf'),size);p=sk.Path();x=0.
 for g,ad in zip(h.textToGlyphs(s),h.getWidths(h.textToGlyphs(s))):
  q=h.getPath(g)
  if q is not None:q=sk.Path(q);q.offset(x,0);p.addPath(q)
  x+=ad
 USED[k]=(x,outline(p));return x,p
import pickle
BAKED=pickle.loads((HERE/'text.bin').read_bytes()) if (HERE/'text.bin').exists() else {}
USED={}
def txt(s,x,y,size,c=paper,f='serif',a=1.,left=False,sh=0):
 w,p=glyphs(s,f,size);q=sk.Path(p);q.offset(x if left else x-w/2,y)
 if sh:
  z=sk.Path(q);z.offset(0,4);fill(z,'000000',a*sh,8)
 fill(q,c,a);return w

# ---------- camera with depth ----------
def cam(z0=1.,z1=1.05,x=(0,0),y=(0,0)):
 p=.5-.5*cos(pi*sat(G.t));p=.35*G.t+.65*p
 G.z=lerp(z0,z1,p);G.cx=lerp(*x,p)+3*sin(G.T*.61);G.cy=lerp(*y,p)+2.4*sin(G.T*.83+1)
@contextmanager
def layer(d=1.):
 G.C.save();G.C.translate(960,540);z=1+(G.z-1)*d;G.C.scale(z,z);G.C.translate(-960-G.cx*d,-540-G.cy*d)
 try:yield
 finally:G.C.restore()
_img={}
M=170
def still(name,d,fn,blur=0,a=1.):
 # paints a set layer once per shot, then only moves it
 k=(name,blur)
 if k not in _img:
  if len(_img)>10:_img.pop(next(iter(_img)))
  s=sk.Surface(W+2*M,H+2*M);old=G.C;G.C=s.getCanvas();G.C.clear(0);G.C.translate(M,M);fn();G.C=old;im=s.makeImageSnapshot()
  if blur:
   ar=cv.GaussianBlur(s.toarray(colorType=sk.ColorType.kBGRA_8888_ColorType),(0,0),blur);im=sk.Image.fromarray(np.ascontiguousarray(ar),colorType=sk.ColorType.kBGRA_8888_ColorType)
  _img[k]=im
 p=sk.Paint();p.setAlphaf(sat(a))
 with layer(d):G.C.drawImage(_img[k],-M,-M,sk.SamplingOptions(sk.FilterMode.kLinear),p)

# ---------- faces ----------
def vec(pts,opened):
 n=len(pts);p=sk.Path();p.moveTo(*pts[0][:2])
 def tangent(i):
  if len(pts[i])<3:return 0,0
  b=pts[min(i+1,n-1) if opened else (i+1)%n];a=pts[max(0,i-1) if opened else i-1]
  return (b[0]-a[0])*pts[i][2]/6,(b[1]-a[1])*pts[i][2]/6
 for i in range(n-int(opened)):
  j=(i+1)%n;x,y=pts[i][:2];u,v=pts[j][:2];dx,dy=tangent(i);du,dv=tangent(j);p.cubicTo(x+dx,y+dy,u-du,v-dv,u,v)
 if not opened:p.close()
 return p
def ipath(j):
 if 'e' in j:x,y,w,h=j['e'];return ov(x,y,w/2,h/2)
 if 'r' in j:return rr(*j['r'])
 return vec(j['p'] if 'p' in j else j['k'][0][1],j.get('open',False))
@lru_cache(4000)
def headat(who,q):
 # head shapes at any angle: q = angle*12, -24..24, between the five drawn angles
 a=max(-2.,min(2.,q/12));i=min(3,int(math.floor(a+2)));u=a+2-i;A=D[who][i];B=D[who][i+1]
 if u<1e-6:return A
 if u>1-1e-6:return B
 def mix(x,y):
  if isinstance(x,dict):return {k:(mix(v,y[k]) if k in('p','k','e','r') else v) for k,v in x.items()}
  if isinstance(x,list):return [mix(v,w) for v,w in zip(x,y)]
  return x+(y-x)*u
 return [{**l,'items':[mix(x,y) for x,y in zip(l['items'],m['items'])]} for l,m in zip(A,B)]
def side_of(p,lo,hi):
 # outer left and right edge of a shape for every 6 px of height
 sf=sk.Surface(440,440);c=sf.getCanvas();c.clear(0);c.scale(.5,.5);c.translate(-260,-120);c.drawPath(p,paint('FFFFFF'));m=sf.toarray()[:,:,3]>90;r=[]
 for y in range(lo,hi,6):
  k=np.flatnonzero(m[max(0,min(439,(y-120)//2))])
  if len(k):r.append((y,k[0]*2+260,k[-1]*2+260))
 return r
SHORT_HAIR=lambda who:who not in('alex','charlotte','student','lucia')
@lru_cache(900)
def rig(who,q,part,lk):
 # q = angle*12. Part 'Gap' closes the space between hair and head on the far side, 'Side' is the ear and the hair behind it
 LL=headat(who,q);ang=q/12;get=lambda n:next(L for L in LL if L['name']==n);old=G.C;rec=sk.PictureRecorder();G.C=rec.beginRecording(sk.Rect.MakeWH(1400,1500));hc=get('Hair')['items'][0]['c']
 ex_=sat((abs(ang)-.4)/.8) if SHORT_HAIR(who) else 0
 if ex_ and part in('Gap','Hair'):   # no loose hair tip on the far side
  d_=1 if ang>0 else -1;y_=lerp(520,362 if who in('angus','angusYoung') else 394,ex_);G.C.clipPath(pl([(700+d_*148,y_+8),(700+d_*230,y_-40),(700+d_*230,y_+200),(700+d_*148,y_+200)]),sk.ClipOp.kDifference,True)
 if part=='Gap':
  hp=ipath(get('Hair')['items'][0]);R=side_of(hp,int(hp.getBounds().top())+30,int(hp.getBounds().bottom())-8);n=len(R)
  for k in(1,2):
   E=[(r[k],r[0]) for r in R]
   if E:fill(pl([(700,E[0][1])]+E+[(700,E[-1][1])]),dk(hc,.80))
 elif part=='Side':
  g=sat((abs(ang)-.95)/1.05);d=-1 if ang>0 else 1
  if g>0:
   sk_=get('Head')['items'][0]['c'];m=lambda P:[(700+d*(700-x) if d>0 else x,y) for x,y in P]
   def edge(o,i):return m([(lerp(a[0],b[0],g),lerp(a[1],b[1],g)) for a,b in zip(o,i)])
   if SHORT_HAIR(who):
    out=[(535,392),(531,470),(545,536),(572,584)];inn=[(600,574),(590,536),(592,500),(566,440),(540,392)];o2=[(590,580),(566,540),(552,500),(540,440),(534,392)]
    p=sm(edge([(530,392),(552,470),(568,536),(592,584)],out)+edge(o2,inn));G.C.save();G.C.clipRect(sk.Rect.MakeLTRB(0,0,1400,lerp(420,640,sat((g-.3)/.4))));vol(p,hc,16,12,.45,0,5);G.C.restore()
    with clip(p),clip(rr(0,0,1400,lerp(420,640,sat((g-.3)/.4)),0)):
     for k in range(5):line(sm(m([(560+k*12,392),(552+k*12,470),(566+k*10,560)]),False),dk(hc,1.35 if k%2 else .7),4,.25,2)
    if 1:
     ex=lerp(550,604,g);ex=1400-ex if d>0 else ex;w=lerp(14,20,g)
     z=sm([(ex-d*-w*.55,466),(ex+d*w*.7,462),(ex+d*w*1.15,486),(ex+d*w*.7,520),(ex-d*w*.1,538),(ex-d*w*.7,520),(ex-d*w*.6,490)]);vol(z,sk_,9,7,.4,.5,3)
     with clip(z):line(sm([(ex-d*w*.1,476),(ex+d*w*.65,482),(ex+d*w*.45,508),(ex-d*w*.05,520)],False),dk(sk_,.72),4,.6,1.2)
   else:
    lo=590 if who=='alex' else 700
    out=[(524,392),(510,480),(502,(560+lo)/2),(516,lo)];inn=[(548,lo+34),(584,lo-30),(592,560),(582,490),(566,430),(540,392)];o2=[(556,lo+20),(560,lo-30),(558,560),(550,490),(540,430),(534,392)]
    p=sm(edge([(530,392),(536,480),(540,(560+lo)/2),(548,lo)],out)+edge(o2,inn));vol(p,hc,18,14,.5,0,5)
    with clip(p):
     for k in range(6):line(sm(m([(532+k*14,390),(522+k*14,500),(526+k*12,lo)]),False),dk(hc,1.35 if k%2 else .7),4.5,.25,2)
 else:
  for L in LL:
   if L['name']!=part or (part=='Ear L' and ang>.95 and SHORT_HAIR(who)) or (part=='Ear R' and ang<-.95 and SHORT_HAIR(who)):continue   # the near ear is drawn in 'Side'
   op=L.get('op',100)/100;main=None
   for n,j in enumerate(L['items']):
    if part=='Eyes':break
    p=ipath(j);a=j.get('o',100)*.01*op
    if n==0 and part in('Head','Hair','Hair back','Ear L','Ear R') and 'c' in j and a>.5:
     big=part in('Head','Hair back');vol(p,j['c'],34 if big else 20,24 if big else 13,.42 if part=='Head' else .5,.5,6);main=p
     if part=='Head':
      with clip(p):oval(700,668,150,46,mixc(dk(j['c'],.62),G.amb,.2),.35,22)
     if part=='Hair':
      with clip(p):
       b=p.getBounds()
       for k in range(9):
        X=b.left()+b.width()*(k+.6)/9.4;line(sm([(X+40,b.top()-10),(X+8,b.top()+70),(X-26-k,b.top()+190)],False),dk(j['c'],1.35 if k%2 else .7),5+k%3*2,.22,2.5)
     continue
    if part=='Hair' and main is not None:   # the shine stays on the hair and has its colour
     with clip(main):fill(p,mixc(hc,'FFFFFF',.17 if who!='student' else .10),.85*a,3)
     continue
    if part=='Cheeks':fill(p,j['c'],a*.8,9);continue
    if 'c' in j:G.C.drawPath(p,paint(j['c'],a))
    if 'sc' in j:G.C.drawPath(p,paint(j['sc'],a,j['sw']))
 pic=rec.finishRecordingAsPicture();G.C=old;return pic
def eyes_(head,q,open_,gx,gy):
 # eyes with moving pupils: gx,gy -1..1 (right, down); looking down lowers the upper lid
 it=next(L for L in headat(head,q) if L['name']=='Eyes')['items'];sh=None;lid=.62*max(0,gy);cx=700.;w=20.
 for j in it:
  n=j.get('n','');p=ipath(j);b=p.getBounds();a=j.get('o',100)*.01
  if n.startswith('white'):
   sh=p;cx=(b.left()+b.right())/2;w=b.width()/2
   G.C.save();G.C.translate(cx,492);G.C.scale(1,open_*(1-.35*lid));G.C.translate(-cx,-492);G.C.drawPath(p,paint(j['c'],a));continue
  if n[:4] in('iris','pupi','catc') and sh is not None:
   z=sk.Path(p);z.offset(gx*w*.42*(1 if n[:4]!='catc' else .8),gy*(8.5 if gy>0 else 5.5))
   with clip(sh):G.C.drawPath(z,paint(j['c'],a))
   continue
  if n.startswith('lid') and sh is not None:
   with clip(sh):oval(cx,476,w*1.1,7+10*lid,'6A4038',.22,3)
   G.C.drawPath(p,paint(j.get('sc','2A1A2E'),a,j.get('sw',6)));G.C.restore();sh=None;continue
  if 'c' in j:G.C.drawPath(p,paint(j['c'],a))
  if 'sc' in j:G.C.drawPath(p,paint(j['sc'],a,j['sw']))
 if sh is not None:G.C.restore()
def eyeshut(head,q,c='3A2238'):
 for j in next(L for L in headat(head,q) if L['name']=='Eyes')['items']:
  n=j.get('n','')
  if n.startswith('white'):
   b=ipath(j).getBounds();x=(b.left()+b.right())/2;w=b.width()/2+2;line(sm([(x-w,489),(x-w*.4,496),(x+w*.4,496),(x+w,489)],False),c,6)
  elif not n[:4] in('iris','pupi','catc') and not n.startswith('lid'):
   p=ipath(j)
   if 'sc' in j:G.C.drawPath(p,paint(j['sc'],j.get('o',100)*.01,j['sw']))
@contextmanager
def photo():
 # people in a printed picture stand still and do not blink
 T,p=G.T,getattr(G,'photo',0);G.T=.9;G.photo=1
 try:yield
 finally:G.T=T;G.photo=p
def blink(who):
 if getattr(G,'photo',0):return 1.
 # irregular blinks: every person has an own rhythm, sometimes a double blink
 sd=sum(map(ord,who))*13+G.shot*7;o=1.
 for k in range(int(G.T/3.3)-1,int(G.T/3.3)+2):
  h=((k*7919+sd*104729)%9973)/9973
  if h<.16:continue
  t=k*3.3+2.6*h;ts=(t,t+.30) if h>.86 else (t,)
  for z in ts:o=min(o,sat(abs(G.T-z)/.10)**1.4)
 return o
def lkey():return (round(G.light[0],1),round(G.light[1],1),G.key,G.amb,G.sh)
def skinof(who):
 for L in D[who][2]:
  if L['name']=='Head':return L['items'][0]['c']

# ---------- bodies (new) ----------
# head model, kind of clothes, main colour, second colour, shoulder half width, body scale
CAST={
 'boy':('hansChild','tee','D63F50','B52F44',205,.80),'hans':('hans','blazer','26306E','E9EDF8',268,1.),
 'hansBox':('hansBoxer','singlet','27377E','F3F0E6',276,1.),'hansClub':('hans','tuxtie','1B1C36','F6F2E8',270,1.),
 'hansOpen':('hans','tuxopen','1B1C36','F6F2E8',270,1.),'hansBow':('hans','tux','1B1C36','F6F2E8',270,1.),'billy':('billy','track','128FA6','EAF6F4',276,1.),
 'josh':('josh','shirt','DCE5F2','B9C8DE',272,1.),'joshBow':('joshBow','tux','1B1C36','F6F2E8',272,1.),
 'alex':('alex','coat','6A3555','2B1C36',232,.98),'charlotte':('charlotte','vneck','2AAFAA','1C8289',222,.96),
 'charlotteK':('charlotte','vneck','2AAFAA','1C8289',190,.72),
 'student':('student','vneck','8E78B8','6C5A95',220,.96),'angus':('angus','tweed','7A583F','F3E8D4',284,1.02),
 'billyClub':('billy','tux','1B1C36','F6F2E8',270,1.),'fatherClub':('father','tux','1B1C36','F6F2E8',270,1.),'police':('josh','shirt','2A3A66','3A4C80',272,1.),
 'gerald':('gerald','cleric','25243F','F7F4EC',276,1.),'lucia':('lucia','dress','E2A233','B87718',216,.95),
 'father':('father','jacket','4C5B7A','D9CDB8',284,1.02),'mother':('student','vneck','C9705A','A5503F',222,.96),
 'rival':('clubman2','singlet','C93C4C','F3F0E6',286,1.),'angusYoung':('angusYoung','singlet','27377E','F3F0E6',276,1.),
 'angusClub':('angusClub','tux','2B2333','F6F2E8',272,1.),
 'club1':('clubman1','tux','1B1C36','F6F2E8',272,1.),'club2':('clubman2','tux','1B1C36','F6F2E8',278,1.),
 'club3':('clubman3','tux','1B1C36','F6F2E8',270,1.),'club4':('clubman4','tux','1B1C36','F6F2E8',274,1.)}
FEM={'alex','charlotte','charlotteK','student','lucia','mother'}
BARE={'singlet','dress'};SHORT={'tee'}
def geo(who,ang):
 sw=CAST[who][4];return 700,sw,sw
def torso(who,ang):
 cx,l,r=geo(who,ang);f=who in FEM;wa=.70 if f else .80;hi=.88 if f else .82
 pts=[(cx-58,700),(cx-l*.52,762),(cx-l*.86,794),(cx-l*.99,858),(cx-l*.90,980),(cx-l*(wa+.06),1130),(cx-l*wa,1290),(cx-l*hi,1500),(cx-l*hi*.98,1580,0),
      (cx+r*hi*.98,1580,0),(cx+r*hi,1500),(cx+r*wa,1290),(cx+r*(wa+.06),1130),(cx+r*.90,980),(cx+r*.99,858),(cx+r*.86,794),(cx+r*.52,762),(cx+58,700)]
 return sm(pts)
def folds(ps,c,a=.35,w=9):
 for p in ps:line(sm(p,False),dk(c,.55),w,a,5);line(sm([(x-7,y-6) for x,y in p],False),mixc(c,G.key,.4),w*.5,a*.5,4)
def neckline(who,cx,sk_,deep,wide):
 v=sm([(cx-wide,690,0),(cx-wide*.86,742),(cx-wide*.42,deep-40),(cx,deep),(cx+wide*.42,deep-40),(cx+wide*.86,742),(cx+wide,690,0)]);fill(v,sk_)
 with clip(v):
  oval(cx+20,700,105,62,mixc(dk(sk_,.6),G.amb,.25),.55,20)
  line(sm([(cx-96,772),(cx-46,784),(cx-14,800)],False),dk(sk_,.72),5,.5,3);line(sm([(cx+96,772),(cx+46,784),(cx+14,800)],False),dk(sk_,.72),5,.5,3)
def dress_torso(who,ang,kind):
 head,_,c,c2,sw,_=CAST[who];sk_=skinof(head);cx,l,r=geo(who,ang);T=torso(who,ang)
 if kind in BARE:
  # skin first, then the garment
  vol(T,sk_,34,26)
  if kind=='singlet':
   g=sm([(cx-l*.60,776,0),(cx-l*.40,768,0),(cx-l*.30,880),(cx,948),(cx+r*.30,880),(cx+r*.40,768,0),(cx+r*.60,776,0),(cx+r*.66,900),(cx+r*.92,1010),(cx+r*.86,1300),(cx+r*.9,1580,0),(cx-l*.9,1580,0),(cx-l*.86,1300),(cx-l*.92,1010),(cx-l*.66,900)])
   with clip(T):
    for d,q in((-1,l),(1,r)):line(sm([(cx+d*30,800),(cx+d*q*.45,792),(cx+d*q*.7,806)],False),dk(sk_,.7),6,.5,4)
    vol(g,c,30,22,rim=.3);line(sm([(cx-l*.39,770),(cx-l*.29,882),(cx,950),(cx+r*.29,882),(cx+r*.39,770)],False),c2,10)
    line([(cx-l*.95,1130),(cx+r*.95,1130)],c2,30,.95);folds([[(cx-l*.6,1010),(cx-l*.3,1080),(cx-20,1090)],[(cx+r*.62,1190),(cx+r*.3,1250),(cx,1262)]],c)
  else:
   g=sm([(cx-l*.72,900,0),(cx-l*.42,884),(cx-l*.18,900),(cx,950),(cx+r*.18,900),(cx+r*.42,884),(cx+r*.72,900,0),(cx+r*.82,1080),(cx+r*.70,1290),(cx+r*.95,1580,0),(cx-l*.95,1580,0),(cx-l*.70,1290),(cx-l*.82,1080)])
   with clip(T):
    line(sm([(cx-88,776),(cx-40,790),(cx-10,806)],False),dk(sk_,.72),5,.5,3);line(sm([(cx+88,776),(cx+40,790),(cx+10,806)],False),dk(sk_,.72),5,.5,3)
    oval(cx+20,700,105,64,mixc(dk(sk_,.6),G.amb,.25),.5,20)
    line(sm([(cx-l*.5,772),(cx-l*.5,840),(cx-l*.44,892)],False),c,13);line(sm([(cx+r*.5,772),(cx+r*.5,840),(cx+r*.44,892)],False),c,13)
    vol(g,c,30,20,rim=.6)
    folds([[(cx-l*.5,1000),(cx-l*.1,1110),(cx+r*.4,1140)],[(cx-l*.5,1160),(cx,1220),(cx+r*.5,1210)],[(cx-l*.3,1330),(cx-l*.45,1580)],[(cx+r*.1,1330),(cx+r*.12,1580)]],c,.4,11)
  return
 vol(T,c,36,28)
 with clip(T):
  if kind=='tee':
   j='2F5C8C';box(cx-l*1.2,1330,(l+r)*1.2,300,j);shade(cx-l*1.2,1330,(l+r)*1.2,60,'0C1A3A','0C1A3A',.35);vol(rr(cx-l*1.1,1200,(l+r)*1.1,140,6),c,16,12,rim=0);line([(cx-l*1.1,1326),(cx+r*1.1,1326)],c2,9);line([(cx,1350),(cx,1580)],dk(j,.6),5);neckline(who,cx,sk_,782,104);line(sm([(cx-104,722),(cx-62,776),(cx,794),(cx+62,776),(cx+104,722)],False),c2,17)
   folds([[(cx+r*.8,1090),(cx+r*.5,1140),(cx+r*.2,1140)],[(cx-l*.7,1230),(cx-l*.2,1290),(cx+r*.3,1280)]],c)
  elif kind=='vneck':
   neckline(who,cx,sk_,880,128);line(sm([(cx-128,706),(cx-108,756),(cx-52,842),(cx,888),(cx+52,842),(cx+108,756),(cx+128,706)],False),c2,12)
   folds([[(cx-l*.84,980),(cx-l*.46,1036),(cx-l*.16,1040)],[(cx+r*.84,980),(cx+r*.46,1044),(cx+r*.1,1060)],[(cx-l*.7,1200),(cx-l*.5,1250),(cx-l*.3,1262)]],c)
  elif kind=='shirt':
   neckline(who,cx,sk_,830,92);line([(cx,830),(cx+2,1580)],c2,4);line([(cx+19,846),(cx+21,1580)],c2,3,.7)
   for y in range(890,1560,118):oval(cx+9,y,6,6,'FFFFFF');oval(cx+9,y,6,6,c2,.5)
   for d in(-1,1):vol(pl([(cx+d*4,838),(cx+d*94,742),(cx+d*112,704),(cx+d*150,752),(cx+d*92,872)]),mixc(c,'FFFFFF',.5),9,7)
   folds([[(cx-l*.82,960),(cx-l*.4,1030),(cx-40,1030)],[(cx+r*.84,1010),(cx+r*.5,1110),(cx+60,1130)],[(cx-l*.7,1240),(cx-l*.3,1300),(cx-30,1300)]],c,.3)
   line([(cx+r*.3,1000),(cx+r*.62,1000),(cx+r*.62,1110),(cx+r*.46,1132),(cx+r*.3,1110),(cx+r*.3,1000)],c2,4)
  elif kind=='track':
   for d,q in((-1,l),(1,r)):
    for k in(0,1):line(sm([(cx+d*q*.42,772+k*26),(cx+d*q*.8,812+k*24),(cx+d*q*1.05,900+k*24)],False),c2,9)
   vol(sm([(cx-108,690,0),(cx-112,770),(cx-30,800),(cx+30,800),(cx+112,770),(cx+108,690,0)]),dk(c,.85),14,10)
   line([(cx,760),(cx,1580)],c2,8);oval(cx,846,9,14,c2);folds([[(cx-l*.8,1000),(cx-l*.4,1060),(cx-40,1060)],[(cx+r*.8,960),(cx+r*.42,1050),(cx+50,1070)],[(cx-l*.7,1250),(cx-l*.2,1310),(cx-20,1310)]],c)
  elif kind=='cleric':
   vol(sm([(cx-86,690,0),(cx-92,764),(cx,792),(cx+92,764),(cx+86,690,0)]),dk(c,1.15),10,9);box(cx-32,732,64,48,c2,5)
   line([(cx,792),(cx,1580)],dk(c,.6),5)
   for y in range(850,1560,92):oval(cx,y,8,8,dk(c,1.6))
   folds([[(cx-l*.8,980),(cx-l*.4,1050),(cx-40,1050)],[(cx+r*.82,1000),(cx+r*.44,1080),(cx+40,1090)],[(cx-l*.6,1260),(cx-l*.2,1310),(cx,1300)]],c)
  else:
   # jacket family: shirt or knit inside, lapels, buttons, pocket
   if kind=='tweed':
    for q in range(26):line([(cx-l+q*(l+r)/25,740),(cx-l+q*(l+r)/25-18,1580)],dk(c,.8 if q%2 else 1.18),2.5,.35)
    for q in range(22):line([(cx-l,760+q*38),(cx+r,772+q*38)],dk(c,1.2 if q%2 else .8),2.5,.28)
   inner=c2;fill(pl([(cx-108,690),(cx+108,690),(cx+96,830),(cx+6,1180),(cx-6,1180),(cx-96,830)]),inner)
   with clip(pl([(cx-108,690),(cx+108,690),(cx+96,830),(cx+6,1180),(cx-6,1180),(cx-96,830)])):
    oval(cx+34,840,70,230,mixc(dk(inner,.6),G.amb,.3),.28,24)
   if kind=='coat':
    vol(sm([(cx-76,640,0),(cx-84,752),(cx,792),(cx+84,752),(cx+76,640,0)]),dk(inner,1.25),12,9);[line(sm([(cx-80,q),(cx,q+24),(cx+80,q)],False),dk(inner,.7),4,.6) for q in(706,730)]
   else:
    if kind!='jacket' or 1:
     fill(sm([(cx-66,690,0),(cx-60,742),(cx,820,0),(cx+60,742),(cx+66,690,0)]),sk_);oval(cx+16,702,74,42,dk(sk_,.6),.5,14)
     for d in(-1,1):vol(pl([(cx+d*3,826),(cx+d*66,738),(cx+d*84,700),(cx+d*112,752),(cx+d*64,858)]),mixc(inner,'FFFFFF',.35),8,6)
    if kind=='tux':
     for y in(920,980,1040):oval(cx,y,6,6,ink)
     for d in(-1,1):vol(sm([(cx,812,0),(cx+d*34,782),(cx+d*76,772),(cx+d*80,812),(cx+d*76,852),(cx+d*34,842)]),'23203A',8,6,rim=.5)
     vol(rr(cx-17,790,34,44,9),'2D2947',5,4)
    if kind in('tuxtie','tweed'):
     tc='2A5296' if kind=='tuxtie' else '7E2F3C';tie=pl([(cx-22,846),(cx+22,846),(cx+38,1120),(cx,1172),(cx-38,1120)])
     vol(tie,tc,9,7)
     if kind=='tuxtie':
      with clip(tie):
       for q in range(6):line([(cx-50,900+q*62),(cx+50,850+q*62)],gold,13)
     vol(pl([(cx-26,812),(cx+26,812),(cx+18,856),(cx-18,856)]),dk(tc,.9),6,5)
   lap='2B2B50' if kind in('tux','tuxtie','tuxopen') else dk(c,1.2)
   for d,q in((-1,l),(1,r)):
    if kind in('tux','tuxtie','tuxopen'):lp=sm([(cx+d*92,700,0),(cx+d*150,768),(cx+d*158,900),(cx+d*98,1060),(cx+d*4,1190,0),(cx+d*60,980),(cx+d*92,840)])
    else:lp=pl([(cx+d*88,696),(cx+d*142,760),(cx+d*176,858),(cx+d*138,880),(cx+d*164,916),(cx+d*4,1190),(cx+d*82,850)])
    s2=sk.Path(lp);s2.offset(d*3+6,12);fill(s2,dk(c,.45),.5,9);vol(lp,lap,10,8,rim=.45 if kind in('tux','tuxtie','tuxopen') else .3)
   line(sm([(cx+3,1188),(cx+4,1330),(cx-26,1580)],False),dk(c,.5),6,.8)
   for y in(1224,1330):oval(cx+22,y,10,10,dk(c,.55));oval(cx+20,y-3,5,4,dk(c,1.5),.8)
   line([(cx+r*.42,1010),(cx+r*.76,988)],dk(c,.55),6,.7)
   if kind in('tux','tuxtie','tuxopen'):fill(pl([(cx+r*.46,1006),(cx+r*.52,968),(cx+r*.60,990),(cx+r*.66,962),(cx+r*.72,990)]),c2)
   folds([[(cx-l*.86,980),(cx-l*.60,1060),(cx-l*.5,1160)],[(cx+r*.86,1040),(cx+r*.62,1110),(cx+r*.5,1200)],[(cx-l*.66,1300),(cx-l*.3,1250),(cx-20,1226)]],c,.35)
YAW=42*pi/180
@lru_cache(12)
def bodyraw(who,kind,lk):
 s=sk.Surface(1000,1150);old=G.C;G.C=s.getCanvas();G.C.clear(0);G.C.scale(1.1,1.1);G.C.translate(-246,-600);dress_torso(who,0,kind);G.C=old;return s.toarray(colorType=sk.ColorType.kBGRA_8888_ColorType)
@lru_cache(40)
def bodypic(who,yq,kind,lk):
 # yq = yaw*24. The front picture is wrapped around an oval body and turned, so tie, lapels and folds move with it
 im=bodyraw(who,kind,lk);y=yq/24*YAW
 if yq:
  c=(700-246)*1.1;m=im[:,:,3]>120;w=np.where(m.any(1),np.maximum(c-m.argmax(1),(1000-m[:,::-1].argmax(1))-c),1).astype(np.float32);w=np.maximum(w,40)
  b=np.minimum(w*.58,150);A=w*cos(y);B=b*sin(y);R=np.sqrt(A*A+B*B)[:,None];dl=np.arctan2(B,A)[:,None]
  x=np.arange(1000,dtype=np.float32)[None,:]-c;q=x/R;ph=np.arcsin(np.clip(q,-1,1))-dl
  ww=w[:,None];sx=np.sin(ph)*(ww-15);sx=np.where(np.abs(ph)>pi/2,np.sign(ph)*(ww-15-14*(np.abs(ph)-pi/2)),sx)
  k_=np.clip((np.abs(q)-.93)/.07,0,1);vis=np.sign(ph)*np.sign(q)>0;sx=np.where(vis,sx*(1-k_)+np.sign(q)*(ww-15)*k_,sx);sx=np.where(np.abs(q)>1,np.sign(q)*(ww+(np.abs(q)-1)*R+1),sx)
  im=cv.remap(im,(sx+c).astype(np.float32),np.repeat(np.arange(1150,dtype=np.float32)[:,None],1000,1),cv.INTER_LINEAR,borderMode=cv.BORDER_CONSTANT)
  # soft light change: the side that turns away gets darker
  g=1-np.clip(q*np.sign(y)*-1,0,1)**2*.13*abs(sin(y));im=np.concatenate([(im[:,:,:3]*g[:,:,None]),im[:,:,3:]],2).clip(0,255).astype(np.uint8)
 return sk.Image.fromarray(np.ascontiguousarray(im),colorType=sk.ColorType.kBGRA_8888_ColorType,copy=True)
POSE={ # finger angles (index..little), length per finger, bend per joint, thumb angle, thumb length
 'rest':([-1,1,4,8],[.93,.95,.92,.88],7,-30,.92),'open':([-13,-3,7,19],[1,1,1,1],1,-50,1.),'flat':([-3,0,3,8],[1,1,1,.98],2,-30,.96),
 'point':([-1,8,12,16],[1.04,.40,.38,.36],2,10,.72),'hold':([-2,1,4,8],[.60,.62,.60,.56],15,-12,.92),'fist':([0,2,4,6],[.38,.39,.38,.36],10,20,.78),
 'pinch':([10,17,22,27],[.86,.70,.66,.60],15,8,1.02),
 'wrap':([-5,-1,3,8],[.80,.83,.80,.74],27,-38,.95),'drape':([-6,-1,4,10],[.86,.88,.86,.82],15,-44,.8),'relax':([3,6,10,15],[.90,.90,.88,.84],14,-12,.95),
 'pen':([10,20,30,38],[.82,.62,.50,.45],17,14,1.05),'sheet':([-5,0,5,11],[.96,.98,.96,.90],4,-14,1.04),'none':None}
def hand(pose,c,f=1,cut=None):
 # one hand, wrist at 0,0, fingers to +x, thumb on the -y side (f=-1 mirrors). One shape, fingers parted by creases, nails, knuckles.
 if pose=='none':return
 an,le,bend,ta,tl=POSE[pose];d=mixc(dk(c,.55),'7A2E2A',.35);hi=mixc(c,'FFFFFF',.42);G.C.save();G.C.scale(*((.78,1.04*f) if pose=='fist' else (1,f)));lx,ly=G.light;G.light=(lx,ly*f)
 R=[13.6,14.2,13.4,11.4];FL=[92,101,94,72];BY=[-27,-8.5,10,27.5];BX=[88,93,89,79];F=[];P=[]
 for j in range(4):
  x,y=BX[j],BY[j];L=FL[j]*le[j];t=an[j]*pi/180;pts=[(x-24,y*.92),(x,y)]
  for q in(.46,.30,.24):x+=cos(t)*L*q;y+=sin(t)*L*q;pts.append((x,y));t+=bend*pi/180
  r=R[j];P.append(pts);F.append(limb(pts,[r,r*1.04,r*.97,r*.90,r*.74]))
 bw=cut=='bare';palm=sm(([(-18,-19),(8,-29)] if bw else [(-34,-27),(6,-31)])+[(46,-40),(84,-41),(101,-26),(104,-6),(100,14),(88,34),(66,41),(28,37)]+([(2,28),(-18,19)] if bw else [(-4,30),(-34,27)]))
 a=ta*pi/180;tx,ty=34+30*cos(a)*tl,-30+30*sin(a)*tl;b=a+(.42 if ta<0 else .2);T=[(2,-10),(30,-24),(tx,ty),(tx+34*cos(b)*tl,ty+34*sin(b)*tl),(tx+56*cos(b+.12)*tl,ty+56*sin(b+.12)*tl)]
 th=limb(T,[20,20,15.4,14,10]);curl=le[1]<.75;over=pose in('fist','point','hold','pinch','pen','sheet')
 S=join(palm,*F) if over else join(palm,th,*F)
 if cut=='fing':S=sk.Op(join(*F),sk.Path().addRect(sk.Rect.MakeLTRB(74,-200,400,200)),sk.PathOp.kIntersect_PathOp)
 if cut=='thumb':
  sh=sk.Path(th);sh.offset(3,7)
  fill(sh,'1A1030',.25,6);line(th,d,3,.5);vol(th,c,9,8,.34,.35,3);u,v=T[3],T[4]
  with clip(th),at(*v,1,degrees(atan2(v[1]-u[1],v[0]-u[0]))):vol(rr(-8,-7.5,16,11,5),mixc(c,'FFDCD2',.42),2,2,.25,.3,1.5)
  G.light=(lx,ly);G.C.restore();return
 if cut=='fing':
  q=sk.Path(S);q.offset(-2,8);fill(q,'120C2A',.30,6)
  with clip(sk.Path().addRect(sk.Rect.MakeLTRB(80,-200,400,200))):line(S,d,3,.55)
 else:line(S,d,3,.55)
 vol(S,c,15,13,.40,.35,4)
 with clip(S):
  for j in range(4):   # each finger is a little round
   for g in(2,9,17,26):
    with clip(F[j]),clip(sk.Path().addRect(sk.Rect.MakeLTRB(BX[j]+g,-300,400,300))):
     q=sk.Path(F[j]);q.offset(-2,-7);q.addRect(sk.Rect.MakeLTRB(-300,-300,400,300));q.setFillType(sk.PathFillType.kEvenOdd);fill(q,d,.085,6)
  for j in range(3):   # crease between two fingers
   A=P[j+1];r=R[j+1];o=[]
   for k in range(1,5):
    u=A[k-1];v=A[k];n=atan2(v[1]-u[1],v[0]-u[0]);rr_=r*(1.0,1.,.96,.88,.7)[k];k>1 and o.append((v[0]+sin(n)*rr_,v[1]-cos(n)*rr_))
   line(sm([(BX[j+1]+1,(BY[j]+BY[j+1])/2+2)]+o,False),d,2.6,.62,.6)
  if pose=='open':     # palm side
   oval(24,-18,34,20,hi,.22,8);oval(30,24,36,15,hi,.16,8);oval(56,2,22,16,d,.12,8)
   line(sm([(66,-34),(48,-14),(32,4),(22,26)],False),d,2.4,.42,.7);line(sm([(88,-20),(66,-6),(44,14)],False),d,2,.32,.7);line(sm([(82,14),(66,10),(54,-4),(62,-20)],False),d,2,.26,.7)
   for j in range(4):
    for k in(2,3):x,y=P[j][k];line([(x,y-R[j]*.6),(x,y+R[j]*.6)],d,1.6,.30,.5)
  else:                # back of the hand
   for j in range(4):
    x,y=BX[j]-3,BY[j];oval(x-5,y-2,9,7,hi,.26,5);line(sm([(x+4,y-6),(x+7,y),(x+4,y+6)],False),d,1.8,.16,1.4);line([(20,y*.55),(x-20,y*.92)],d,3,.08,4)
    for k in((2,3) if not curl else (2,)):
     u=P[j][k];n=atan2(P[j][k][1]-P[j][k-1][1],P[j][k][0]-P[j][k-1][0])
     with at(*u,1,degrees(n)):[line(sm([(g,-R[j]*.5),(g+1.6,0),(g,R[j]*.5)],False),d,1.6,.34,.4) for g in(-2.5,2.5)]
    if le[j]>.8:       # nail
     u,v=P[j][3],P[j][4];n=degrees(atan2(v[1]-u[1],v[0]-u[0]));w=R[j]*.52
     with at(*v,1,n):vol(rr(-9,-w,16,2*w,5.5),mixc(c,'FFDCD2',.42),2,2,.25,.3,1.5);line(rr(-9,-w,16,2*w,5.5),d,1.2,.30)
 if cut=='fing':G.light=(lx,ly);G.C.restore();return
 if over:
  sh=sk.Path(th);sh.offset(3,6)
  with clip(join(S,th)):fill(sh,d,.30,6)
  line(th,d,3,.45);vol(th,c,9,8,.34,.35,3);fill(ov(6,-10,30,20),c,1,7)
 else:
  with clip(S):line(sm([(T[1][0]+12,T[1][1]+16),(T[2][0]+10,T[2][1]+15)],False),d,2.4,.32,1)
 u,v=T[3],T[4];n=degrees(atan2(v[1]-u[1],v[0]-u[0]))
 with clip(th):
  with at(*T[3],1,n):[line(sm([(g,-7),(g+1.4,0),(g,7)],False),d,1.6,.32,.4) for g in(-2,2)]
  if pose!='open':
   with at(*v,1,n):vol(rr(-8,-7.5,16,11,5),mixc(c,'FFDCD2',.42),2,2,.25,.3,1.5)
 G.light=(lx,ly);G.C.restore()
NK=52
TRACE=None   # arms.py collects elbows and hands here
class Fig:
 # one person; the arms can be drawn later (for hands that lie on a table)
 def __init__(f,who,x,y,s,ang,kind,lean):
  f.who,f.x,f.y,f.s,f.ang,f.lean=who,x,y,s,ang,lean;f.kind=kind or CAST[who][1];f.bs=CAST[who][5];f.yaw=0.;f.shrug=0.;f.h={}
 @contextmanager
 def space(f,body=True):
  G.C.save();G.C.translate(f.x,f.y);G.C.scale(f.s,f.s);G.C.translate(-700,-470)
  if body:G.C.translate(700,690-NK);G.C.rotate(f.lean);G.C.scale(f.bs,f.bs);G.C.translate(-700,-690)
  try:yield
  finally:G.C.restore()
 def wp(f,x,y):
  # body point to world point
  x=(x-700)*f.bs;y=(y-690)*f.bs;a=f.lean*pi/180;x,y=x*cos(a)-y*sin(a),x*sin(a)+y*cos(a);return x*f.s+f.x,(y+220-NK)*f.s+f.y
 def hp(f,side,px=0,py=0):
  # where a point of the drawn hand is in the picture (px along the fingers, py away from the thumb)
  ox,oy,an,k,fl=f.h[side];a=an*pi/180;return f.wp(ox+k*(px*cos(a)-py*fl*sin(a)),oy+k*(px*sin(a)+py*fl*cos(a)))
 @contextmanager
 def inhand(f,side):
  ox,oy,an,k,fl=f.h[side]
  with f.space(),at(ox,oy,k,an):yield
 def loc(f,X,Y):
  # world point to body point
  x=(X-f.x)/f.s;y=(Y-f.y)/f.s-220+NK;a=-f.lean*pi/180;x,y=x*cos(a)-y*sin(a),x*sin(a)+y*cos(a);return x/f.bs+700,y/f.bs+690
 def arm(f,side,X=None,Y=None,pose='relax',rot=None,up=0,item=None,thumb=None,flip=0,part=None,grab=None,z=None,el=None,mode='top',free=0,mix=1.):
  # mix: 0 = the arm hangs, 1 = at X,Y; in between it is on the way
  # X,Y = wrist, or with grab=(px,py) the point of the hand that has to be exactly there. The elbow is solved with depth, so it
  # bends down and out like a real one (el=(out,down,front) changes that). mode: 'top' item over the hand, 'sheet' thumb over it, 'wrap' fingers over it
  who=f.who;d=1 if side=='R' else -1;fem=who in FEM;q=CAST[who][4]
  head,_,c,c2,_,_=CAST[who];sk_=skinof(head);kind=f.kind;yw=f.yaw*YAW
  sx,sy=700+d*(q-(45 if fem else 55))*cos(yw),874-24*f.shrug;A0,B0=(296,282)
  hang=X is None;sw_=3*sin(G.T*1.4+len(who)+d)
  tx,ty=f.loc(X,Y) if not hang else (sx+d*(16+10*abs(sin(yw)))+sw_,1424)
  if mix<=0 and not hang:hang=1;grab=rot=None;pose='relax';tx,ty=sx+d*(16+10*abs(sin(yw)))+sw_,1424
  elif mix<1:
   tx=lerp(sx+d*(16+10*abs(sin(yw)))+sw_,tx,mix);ty=lerp(1424+(26+grab[0] if grab else 0),ty,mix)
   if rot is not None:rot=90+((rot-90+180)%360-180)*mix
   if mix<.35:pose='relax'
  if not hang and ty<sy-40:sy-=min(34,(sy-40-ty)*.10)
  g=el or ((.36,1.,-.75) if not up else (.9,-.6,0));g=tuple(lerp(v,w,sat(mix)) for v,w in zip((.36,1.,-.75),g));g=(g[0]*d,g[1],g[2]);hs=1. if not fem else .84
  if rot is not None and pose in('flat','rest','relax') and Y and Y>=920 and not free:   # on a table both hands turn inwards
   if cos(rot*pi/180)*d>0:rot=180-rot
  wx,wy=tx,ty
  for it in range(6 if grab else 1):
   dx,dy=wx-sx,wy-sy;L=hypot(dx,dy) or 1;A,B=A0,B0;mx=(A+B)*.985
   if L>mx:k=L/mx;A*=k;B*=k;mx=L
   zz=z if z is not None else (40 if hang else lerp(40,60+130*sat(1.15-abs(wx-700)/q),sat(mix)));L3=hypot(L,zz)
   if L3>mx:zz=max(0,mx*mx-L*L)**.5
   elif L3<235:zz=(235**2-min(L,234)**2)**.5
   L3=hypot(L,zz) or 1;u=(dx/L3,dy/L3,zz/L3);a=(A*A-B*B+L3*L3)/(2*L3);h=max(0,A*A-a*a)**.5
   gu=g[0]*u[0]+g[1]*u[1]+g[2]*u[2];n=[g[i]-gu*u[i] for i in range(3)];nl=sum(v*v for v in n)**.5 or 1
   ex,ey=sx+u[0]*a+h*n[0]/nl,sy+u[1]*a+h*n[1]/nl
   th=atan2(wy-ey,wx-ex);ang=degrees(th) if rot is None else rot
   if pose!='none' and rot is not None and not free:m_=42 if pose in('flat','rest','relax') else 62;df=(ang-degrees(th)+180)%360-180;ang=degrees(th)+max(-m_,min(m_,df))
   ca_=cos(ang*pi/180);fl=thumb or ((1 if ca_>=0 else -1) if abs(ca_)>.30 else -d)
   ox,oy=wx+cos(th)*26,wy+sin(th)*26
   if grab:
    r_=ang*pi/180;px,py=grab;py*=fl;wx+=tx-(ox+hs*(px*cos(r_)-py*sin(r_)));wy+=ty-(oy+hs*(px*sin(r_)+py*cos(r_)))
  f.h[side]=(ox,oy,ang,hs,fl)
  if TRACE is not None and part is None:TRACE.append((who,side,ex,ey,ox,oy,ang,fl))
  k=.84 if fem else 1.;R0,R1,R2=57*k,47*k,33*k
  if f.bs<.9:R0,R1,R2=56,44,35
  bare=kind in BARE
  if bare:R0,R1,R2=(58,42,29) if not fem else (44,35,25)
  cs=sk_ if bare else c
  with f.space():
   mx,my=(sx+ex)/2+d*6,(sy+ey)/2;fx,fy=ex+(wx-ex)*.4,ey+(wy-ey)*.4
   P=limb([(sx,sy),(mx,my),(ex,ey),(fx,fy),(wx,wy)],[R0,R0*.92,R1,R1*.94 if not bare else R1*1.04,R2])
   if part in('thumb','fing','hand'):
    with at(ox,oy,hs,ang):hand(pose,sk_,fl,None if part=='hand' else part)
    return
   s2=sk.Path(P);s2.offset(9,16);fill(s2,'070822',.32,13)
   def its():
    if item:
     with at(ox,oy,hs,ang):
      item()
      if mode!='top':hand(pose,sk_,fl,{'sheet':'thumb','wrap':'fing'}[mode])
   def hnd():
    with at(ox,oy,hs,ang):hand(pose,sk_,fl,'bare' if bare or kind in SHORT else None)
    if not(bare or kind in SHORT):its()
   if not bare and kind not in SHORT:hnd()
   if kind in SHORT:
    vol(P,sk_,16,12);hnd();its();cut=limb([(sx,sy),(lerp(sx,ex,.62),lerp(sy,ey,.62))],[R0+5,R0+4]);vol(cut,c,18,13,rim=.26);oval(sx-d*16,sy-46,R0*1.1,40,c,.95,12);oval(sx-d*R0*.72,sy-22,18,40,c,.8,10);return
   vol(P,cs,20,15,rim=.26)
   with clip(P):oval(sx-d*16,sy-46,R0*1.25,46,cs,.95,13)
   oval(sx-d*R0*.72,sy-24,20,44,cs,.8,11)
   if bare:
    hnd()
    with clip(join(P,ov(wx+cos(th)*20,wy+sin(th)*20,R2+3,R2+3))):oval(wx+cos(th)*4,wy+sin(th)*4,R2*1.1,R2*.95,sk_,.95,6)
    its();return
   with clip(P):
    nx,ny=cos(th),sin(th)
    folds([[(ex-d*R1,ey-34),(ex,ey-14),(ex+d*R1*.7,ey-26)],[(ex-d*R1*.9,ey+6),(ex,ey+12),(ex+d*R1*.6,ey+2)],[(sx-d*R0,sy+84),(sx,sy+110),(sx+d*24,sy+104)],[(fx-20*ny-10,fy+18*nx),(fx+22*ny,fy-14*nx)]],c,.42,8)
    if kind=='tweed':
     for g in range(9):line([(sx-90,sy+g*70-40),(sx+190,sy+g*70+20)],dk(c,1.2),2.5,.25)
    if kind=='track':
     for g in(-9,9):line([(sx+d*24+g,sy-40),(ex+d*18+g,ey),(wx+g*.6,wy)],c2,7)
   # cuff
   with at(wx,wy,1,degrees(th)):
    cf=c2 if kind in('blazer','tux','tuxtie','tuxopen','tweed','jacket') else dk(c,.82)
    vol(rr(6,-R2-1,24,2*R2+2,7),cf,8,6)
    if kind in('blazer','tux','tuxtie','tuxopen','tweed','jacket','coat','cleric'):
     vol(rr(-20,-R2-5,38,2*R2+10,8),c,10,8)
 def legs(f,walk=None,feet=None,bend=0.,wide=1.,lift=(0,0)):
  # walk = phase of the step (use gait()), feet = ((x,y),(x,y)) world points of both feet, bend = soft knees 0..1
  who=f.who;kind=f.kind;q=CAST[who][4]*f.bs;c={'tux':'1B1C36','tuxtie':'1B1C36','tuxopen':'1B1C36','tweed':'4A3A34','singlet':CAST[who][2],'tee':'2F5C8C','cleric':'25243F','dress':CAST[who][2],'track':'0F6F84','coat':'262D58','vneck':'33406B','shirt':'39466E','jacket':'39405A'}.get(kind,'232B5C')
  cy=cos(f.yaw*YAW);sg=1 if f.yaw>=0 else -1;a0=f.lean*pi/180;B=f.bs
  G.C.save();G.C.translate(f.x,f.y);G.C.scale(f.s,f.s);G.C.translate(0,220-NK)      # 0,0 = root of the neck, not leaned
  def rt(x,y):return x*cos(a0)-y*sin(a0),x*sin(a0)+y*cos(a0)
  floor=1750*B*(1-.05*bend)
  if kind=='dress':
   h1,h2=rt(-q*.80*cy,800*B),rt(q*.80*cy,800*B);sw=14*sin(G.T*1.5)
   p=sm([(*h1,0),(-q*1.10,1300*B),(-q*1.25+sw,1745*B,0),(q*1.25+sw,1745*B,0),(q*1.10,1300*B),(*h2,0)]);vol(p,c,40,30);folds([[(-60,860*B),(-120+sw,1745*B)],[(50,860*B),(110+sw,1745*B)]],c);G.C.restore();return
  order=((1,0),(-1,1)) if sg>0 else ((-1,0),(1,1))
  for d,front in order:   # far leg first
   hx,hy=rt(d*q*.40*cy,830*B);Lu,Ll=470*B,455*B
   if feet:X,Y=feet[0 if d<0 else 1];fx=(X-f.x)/f.s;fy=(Y-f.y)/f.s-(220-NK)
   elif walk is not None:
    ph=(walk+(0 if d<0 else pi))%(2*pi);STR=STRIDE*B
    if ph<pi:fx=sg*lerp(STR/2,-STR/2,ph/pi);fy=floor
    else:u=(ph-pi)/pi;fx=sg*lerp(-STR/2,STR/2,ease(u));fy=floor-110*B*sin(pi*u)**1.1
    fx=fx*max(.25,abs(sin(f.yaw*YAW))*1.45)+d*q*.34*cy
   else:fx=d*q*.46*cy*wide;fy=floor-lift[0 if d<0 else 1]*B
   dx,dy=fx-hx,fy-hy;L=hypot(dx,dy);mx=(Lu+Ll)*.998
   if L>mx:k=L/mx;Lu*=k;Ll*=k
   a=(Lu*Lu-Ll*Ll+L*L)/(2*L);h=max(0,Lu*Lu-a*a)**.5;ux,uy=dx/L,dy/L;kd=sg if abs(f.yaw)>.15 or walk is not None else d;kn=1 if -uy*kd*-1>0 else -1
   kx,ky=hx+ux*a+uy*h*kd*(1 if uy>0 else -1),hy+uy*a-ux*h*kd
   toe=sg if abs(f.yaw)>.15 else 0;tl=96*B*abs(toe);sc='1A1420' if kind!='tee' else 'E9E4DA'
   up=0
   if walk is not None and not feet:up=-24*toe*max(0,sin(((walk+(0 if d<0 else pi))%(2*pi))-pi)) if ph>pi else 0
   with at(fx,fy,1,-up):
    r=50*B;pts=[(-r,-6,0),(r,-6,0),(r+(tl if toe>0 else 6),r*.9),(r+(tl if toe>0 else 6),r*1.55,0),(-r-(tl if toe<0 else 6),r*1.55,0),(-r-(tl if toe<0 else 6),r*.9)];vol(sm(pts),sc,12,9)
   HR=min(108*B,q*.50*cy+12);P=[(hx,hy),((hx+kx)/2+toe*8,(hy+ky)/2),(kx,ky),((kx+fx)/2-toe*10,(ky+fy)/2),(fx,fy)];cc=c if front or abs(f.yaw)<.15 else dk(c,.82)
   if kind=='singlet':
    k_=skinof(CAST[who][0]);vol(limb(P,[92*B,82*B,58*B,60*B,42*B]),k_ if front else dk(k_,.88),24,18);vol(limb([(lerp(kx,fx,.55),lerp(ky,fy,.55)),(fx,fy)],[56*B,50*B]),'F0EADF',12,9);vol(limb([(hx,hy),(lerp(hx,kx,.66),lerp(hy,ky,.66))],[114*B,104*B]),cc,26,20);continue
   p=limb(P,[HR,min(92*B,HR*.95),74*B,66*B,54*B]);vol(p,cc,30,22)
   with clip(p):line(sm([(hx,hy+80),(kx,ky),(fx,fy)],False),dk(c,.7),6,.4,4);folds([[(kx-70*B,ky-30),(kx,ky+4),(kx+60*B,ky-16)],[(fx-60*B,fy-70),(fx,fy-44),(fx+50*B,fy-60)]],c,.35,8)
  h1,h2=rt(-q*.60*cy,790*B),rt(q*.60*cy,790*B);h3,h4=rt(q*.56*cy,930*B),rt(-q*.56*cy,930*B);vol(sm([h1,h2,h3,h4]),c,20,16)
  G.C.restore()
STRIDE=520
def gait(x,who,s,ph=0.):
 # step phase for a walk so that the standing foot stays on its place: x = how far the body has moved in the picture
 return ph+abs(x)/(STRIDE*CAST[who][5]*s*max(.25,1.45*sin(.8*YAW)))*pi
def bob(ph,k=1.):return -abs(sin(ph))*0+k*(7*cos(2*ph))
def f_back(f,head,ang,tilt,lk,scarf,hide='',L=None,R=None,front=False):
 # seen from behind. Arms that do something (L, R) are drawn once: before the body (they reach away from us) or after it (front=True)
 c=CAST[f.who][2];hair=next(L_ for L_ in D[head][2] if L_['name']=='Hair')['items'][0]['c'];sk_=skinof(head)
 def arms(on):
  for q,tg in(('L',L),('R',R)):
   if q in hide:continue
   if (tg is None)==on or (tg and front and on):
    if tg:f.arm(q,*tg[:4],**(tg[4] if len(tg)>4 else {}))
    else:f.arm(q)
 if not front:arms(False)
 with f.space():
  vol(sm([(632,600,0),(628,716),(560,776),(600,850,0),(800,850,0),(840,776),(772,716),(768,600,0)]),sk_,16,12)
  T=torso(f.who,0);vol(T,c,36,28)
  with clip(T):line(sm([(700,790),(702+ang*16,1180),(702,1580)],False),dk(c,.6),6,.7);folds([[(470,1000),(560,1060),(640,1066)],[(930,1000),(850,1070),(770,1080)],[(520,1260),(640,1310),(690,1310)]],c)
  vol(sm([(600,742),(700,716),(800,742),(792,790),(700,772),(608,790)]),dk(c,1.15),10,8)
 arms(True)
 if scarf:
  with f.space():vol(sm([(570,700),(700,664),(830,700),(836,770),(700,812),(564,770)]),'D93F55',18,13)
 with f.space(False):
  G.C.translate(700,665);G.C.rotate(tilt);G.C.translate(-700,-665)
  if ang:   # a bit of the cheek is visible when the head turns away to one side
   d=1 if ang>0 else -1;k=min(1,abs(ang)/2);vol(sm([(700+d*110,400),(700+d*(148+18*k),450),(700+d*(146+20*k),520),(700+d*(118+16*k),590),(700+d*60,630),(700+d*40,500)]),sk_,16,12)
  for d in(-1,1):
   if f.who not in FEM and (not ang or d*ang<0 or abs(ang)<1):vol(ov(700+d*150-ang*22,498,18,34),sk_,8,6)
  x=-ang*14
  if f.who in FEM:   # long hair from behind: one bell that falls from the crown to the shoulders and ends in soft tips
   sw_=3*sin(G.T*1.3+1);p=sm([(700+x,272),(790+x,290),(852+x*.9,362),(872+x*.8,470),(884+x*.5,590),(892+sw_,700),(886+sw_,800),(846+sw_,836),(800+sw_,816),(752+sw_,846),(700+sw_,824),(648+sw_,846),(600+sw_,816),(554+sw_,836),(514+sw_,800),(508+sw_,700),(516+x*.5,590),(528+x*.8,470),(548+x*.9,362),(610+x,290)])
   vol(p,hair,38,26)
   with clip(p):
    fill(sm([(520,640),(880,640),(900,860),(500,860)]),dk(hair,.62),.35,40);oval(690+x,356,118,26,'FFFFFF',.11,18)
    for q in range(15):t=(q-7)/7;line(sm([(700+x+t*14,300),(700+x*.9+t*116,430),(700+x*.5+t*158,610),(700+sw_+t*182,850)],False),dk(hair,1.4 if q%2 else .7),6,.26,2.5)
  else:
   p=sm([(700+x,280),(800+x,300),(858+x,380),(858+x,480),(826+x,566),(770+x,622),(700+x,634),(630+x,622),(574+x,566),(542+x*.4,480),(542+x*.4,380),(600+x,300)]);vol(p,hair,34,24)
   with clip(p):
    for q in range(11):line(sm([(700+x,330),(560+q*28+x,430),(556+q*29+x,640)],False),dk(hair,1.4 if q%2 else .7),6,.22,2.5)
 return f
def turn(t0,a,b,dur=.42):
 # head direction a before moment t0 (0..1 of the shot), then a smooth turn to b; the next figure blinks and dips a little while it turns
 u=sat((G.s-t0*G.d+.08)/dur);G.trn=sin(pi*u)*min(1,abs(b-a)/2);return a+(b-a)*(ease(u)+.05*sin(pi*sat((u-.7)/.3)))
def fig(who,x,y,s=.62,ang=0,mood=0.,tilt=0.,L=None,R=None,kind=None,hide='',lean=0.,scarf=False,legs=None,walk=None,eyes=1.,only='',brow=0.,talk=0.,look=0.,
        yaw=None,gaze=None,see=None,nod=0.,far=None,shrug=0.,feet=None,bend=0.,wide=1.,lift=(0,0),front=False,armsfirst=False):
 # x,y = middle of the head. L/R = (x,y[,pose[,rot[,{extra}]]]) for the hand on the left/right side of the picture
 # ang -2..2 = head, yaw -1..1 = chest (follows the head a bit when not given), see=(X,Y) = the point the person looks at, nod = chin down
 q_=getattr(G,'trn',0);G.trn=0;eyes*=1-.75*q_;y+=9*s*q_
 T=G.T;ph=len(who)*1.7+x*.0004;sd=sum(map(ord,who))
 if see:
  dx,dy=(see[0]-x)/s,(see[1]-y)/s
  if ang is None:ang=max(-2,min(2,2.1*atan2(dx,620)/(pi/3)))
  if gaze is None:gaze=(max(-1,min(1,2.4*atan2(dx,620)/(pi/3)-ang*.72)),max(-.9,min(1,dy/520)))
  if not nod:nod=max(-.5,min(.8,dy/900))
 ang=max(-2.,min(2.,ang or 0.))
 if gaze is None:   # eyes rest on something and jump now and then
  k=int((T+sd*.37)/1.9);r=((k*7919+sd*31)%97)/97-.5;gaze=(ang*.22+r*.22,.05+.12*(((k*31+sd)%13)/13-.5))
 yaw=max(-1,min(1,ang*.30)) if yaw is None else max(-1.,min(1.,yaw))
 lean+=.32*noise(sd%7+x*.001,.8)
 f=Fig(who,x,y,s,ang,kind,lean);f.yaw=yaw;f.shrug=shrug;head=CAST[who][0];lk=lkey();aq=int(round(ang*12))
 br=1+.006*sin(T*1.7+ph);bob=2.2*sin(T*1.7+ph+.6)
 if legs is None:legs=y+(1580-470-NK)*s*f.bs<1130
 if legs:f.legs(walk,feet,bend,wide,lift)
 if only=='back':return f_back(f,head,ang,tilt,lk,scarf,hide,L,R,front)
 def pic(n):G.C.drawPicture(rig(head,aq,n,lk))
 sm_=sk.SamplingOptions(sk.FilterMode.kLinear,sk.MipmapMode.kLinear)
 sk_=skinof(head)
 @contextmanager
 def headspace():
  with f.space(False):
   G.C.translate(700,665+bob);G.C.rotate(tilt+f.lean*.4+.8*noise(sd%11,.9));G.C.translate(-700,-665);yield
 def one(side,tg):
  if tg:f.arm(side,*tg[:4],**(tg[4] if len(tg)>4 else {}))
  else:f.arm(side)
 if only!='body':
  with headspace():pic('Hair back')
 if only!='head':
  arms={'L':L,'R':R};fs='R' if yaw>0 else 'L';behind=[]
  if fs not in hide:   # the far arm comes from behind the chest unless its hand is in front of it
   tg=arms[fs];w=CAST[who][4]*f.bs*.62;inn=tg and tg[0] is not None and abs((tg[0]-x)/s)<w
   if far=='back' or (far!='front' and abs(yaw)>=.28 and not inn):behind=[fs]
  if armsfirst:behind=[q for q in'LR' if q not in hide]
  for q in behind:one(q,arms[q])
  with f.space():
   # neck with throat shadow, runs into the shoulders
   n=.84 if who in FEM else 1.;cx=700+38*yaw;hx=700+10*ang;fl=128*n if f.kind in('vneck','tee','singlet','dress') else 84
   c1=700+14*yaw;fL=fl*(1-.42*max(0,-yaw));fR=fl*(1-.42*max(0,yaw));nL,nR=(n*(76-14*max(0,-yaw)),n*(76-14*max(0,yaw)));nk=sm([(hx-70*n,600,0),(hx-68*n,660),(c1-nL,716),(cx-fL,770),(cx-min(fL,100),850,0),(cx+min(fR,100),850,0),(cx+fR,770),(c1+nR,716),(hx+68*n,660),(hx+70*n,600,0)])
   vol(nk,sk_,18,14)
   with clip(nk):oval(700+8,692,120,52,mixc(dk(sk_,.52),G.amb,.25),.72,17)
   G.C.save();G.C.translate(700,1580);G.C.scale(1,br);G.C.translate(-700,-1580-10*shrug)
   G.C.drawImageRect(bodypic(who,int(round(yaw*24)),f.kind,lk),sk.Rect.MakeXYWH(246,600,1000/1.1,1150/1.1),sm_);G.C.restore()
  for side in('L','R'):
   if side in hide or side in behind:continue
   one(side,arms[side])
  if scarf:
   with f.space():
    c='D93F55';cx=700+44*yaw;sw=10*sin(T*1.6)
    vol(sm([(cx+40,760,0),(cx+112,764,0),(cx+128+sw,960),(cx+116+sw*1.6,1170,0),(cx+38+sw*1.6,1176,0),(cx+44+sw*.7,960)]),c,16,12)
    for q in range(5):line([(cx+46+q*16+sw*1.6,1172),(cx+44+q*16+sw*2,1206)],dk(c,.85),7)
    cx=700+18*yaw;vol(sm([(cx-120,690),(cx-60,666),(cx+60,666),(cx+120,690),(cx+140,748),(cx+90,806),(cx,824),(cx-90,806),(cx-140,748)]),c,20,14)
    folds([[(cx-124,720),(cx,770),(cx+128,716)],[(cx-108,776),(cx,806),(cx+108,772)]],c,.5,10)
 if only!='body':
  with headspace():
   dn=17*nod
   with at(0,5*nod):
    for n in('Ear L','Ear R','Gap','Head'):pic(n)
   with at(0,dn):
    for n in('Cheeks','Nose'):pic(n)
    mo=next(q for q in headat(head,aq) if q['name']=='Mouth')['items'][-1]['k'][0][1];mxx=mo[len(mo)//2][0];my=mo[0][1]-4*max(0,nod);w=24*(1-.16*abs(ang)/2)
    op=talk*(.5+.5*sin(T*13+ph))*(.5+.5*sin(T*7.3))
    if op>.05:
     p=sm([(mxx-w,my-mood*6,0),(mxx,my-2),(mxx+w,my-mood*6,0),(mxx+w*.5,my+6+20*op),(mxx-w*.5,my+6+20*op)]);fill(p,'5E2434');oval(mxx,my+4+16*op,9,5*op,'D9707A',.8)
    else:line(sm([(mxx-w,my-mood*7),(mxx-w*.38,my+3+mood*8),(mxx+w*.38,my+3+mood*8),(mxx+w,my-mood*7)],False),'83414C',5.4)
    line([(mxx-9,my+22+mood*4),(mxx+9,my+22+mood*4)],dk(sk_,.75),5,.5,2)
    b=min(eyes,blink(who))
    if b<.25:eyeshut(head,aq)
    else:eyes_(head,aq,b,gaze[0],gaze[1])
    with at(0,-mood*3-brow*8):pic('Brows')
   with at(0,9*nod):pic('Side');pic('Hair')
 return f

def reach(who,x0,y0,x1,y1,pose='flat',s=1.4,rot=None,fl=None,part=None,grab=None,item=None,mode='top'):
 # a forearm that comes in from outside the picture: x0,y0 outside, x1,y1 = wrist
 head,kind,c,c2,_,_=CAST[who];sk_=skinof(head);k=(.84 if who in FEM else 1.)*s
 if grab:
  X,Y=x1,y1
  for it in range(6):
   a=atan2(y1-y0,x1-x0);r_=a if rot is None else rot*pi/180;f_=fl or (1 if cos(a)>=0 else -1);px,py=grab;py*=f_
   x1+=X-(x1+cos(a)*24*k+k*(px*cos(r_)-py*sin(r_)));y1+=Y-(y1+sin(a)*24*k+k*(px*sin(r_)+py*cos(r_)))
 a=atan2(y1-y0,x1-x0);L=hypot(x1-x0,y1-y0);nx,ny=-sin(a),cos(a);ra=degrees(a) if rot is None else rot
 if ny<0:nx,ny=-nx,-ny
 fl=fl or (1 if cos(a)>=0 else -1);o=(x1+cos(a)*24*k,y1+sin(a)*24*k,k,ra)
 if part:
  with at(*o):hand(pose,sk_,fl,part)
  return o
 P=limb([(x0,y0),(lerp(x0,x1,.5)+nx*L*.035,lerp(y0,y1,.5)+ny*L*.035),(x1,y1)],[64*k,51*k,33*k]);q=sk.Path(P);q.offset(14,24);fill(q,'070822',.34,18)
 with at(*o):
  hand(pose,sk_,fl)
  if item:
   item()
   if mode!='top':hand(pose,sk_,fl,{'sheet':'thumb','wrap':'fing'}[mode])
 vol(P,c,24*k,18*k,rim=.3)
 with clip(P):
  for u,w in((.30,58),(.52,54),(.70,44),(.84,38)):
   X,Y=lerp(x0,x1,u)+nx*L*.03,lerp(y0,y1,u)+ny*L*.03;folds([[(X-nx*w*k,Y-ny*w*k),(X+cos(a)*18*k,Y+sin(a)*18*k),(X+nx*w*k*.5,Y+ny*w*k*.5)]],c,.4,9*s)
  if kind=='tweed':
   for g in range(-3,4):line([(x0+nx*g*18*k,y0+ny*g*18*k),(x1+nx*g*11*k,y1+ny*g*11*k)],dk(c,1.2 if g%2 else .8),2.5,.35)
  if kind=='track':
   for g in(-9,9):line([(x0+nx*g*k,y0+ny*g*k),(lerp(x0,x1,.5)+nx*(L*.035+g*k),lerp(y0,y1,.5)+ny*(L*.035+g*k)),(x1+nx*g*k,y1+ny*g*k)],c2,7*k)
 with at(x1,y1,k,degrees(a)):
  vol(rr(6,-34,24,68,7),c2 if kind in('blazer','tux','tuxtie','tuxopen','tweed','jacket') else dk(c,.82),8,6);vol(rr(-20,-38,38,76,8),c,10,8)
 return o

# ---------- finish: hand painted edges, canvas, grain, vignette ----------
@lru_cache(4)
def wob(k):
 r=np.random.default_rng(40+k);h,w=H,W
 def n(s,a):return cv.resize(cv.GaussianBlur(r.standard_normal((h//s+4,w//s+4)).astype(np.float32),(0,0),1.1),(w,h),interpolation=cv.INTER_CUBIC)*a
 gx,gy=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32))
 return cv.convertMaps(gx+n(14,2.4)+n(5,.9),gy+n(14,2.4)+n(5,.9),cv.CV_16SC2)
@lru_cache(2)
def canvas():
 r=np.random.default_rng(5);a=r.standard_normal((H,W)).astype(np.float32)
 st=cv.GaussianBlur(a,(0,0),sigmaX=11,sigmaY=1.1);st/=st.std();s2=cv.GaussianBlur(r.standard_normal((H,W)).astype(np.float32),(0,0),sigmaX=1.4,sigmaY=9);s2/=s2.std()
 bl=cv.resize(r.standard_normal((14,24)).astype(np.float32),(W,H),interpolation=cv.INTER_CUBIC)
 yy,xx=np.mgrid[0:H,0:W].astype(np.float32);v=((xx-960)/1250)**2+((yy-540)/800)**2
 m=(1+.0065*st+.005*s2+.026*bl)*(1-.30*np.clip(v,0,1.4)**1.5)
 return np.clip(m*128,0,255).astype(np.uint8)
@lru_cache(6)
def grain(k):
 r=np.random.default_rng(90+k);return np.repeat((r.standard_normal((H,W))*3.0+128).clip(0,255).astype(np.uint8)[:,:,None],3,2)
@lru_cache(2)
def canv3():return cv.cvtColor(canvas(),cv.COLOR_GRAY2BGR)
def finish(im,j,wobble=True):
 # im: HxWx3 uint8 BGR at full size
 if wobble:m1,m2=wob((j//5)%4);im=cv.remap(im,m1,m2,cv.INTER_LINEAR,borderMode=cv.BORDER_REPLICATE)
 im=cv.multiply(im,canv3(),scale=1/128)
 small=cv.resize(im,(240,135),interpolation=cv.INTER_AREA);g=cv.cvtColor(small,cv.COLOR_BGR2GRAY);small=cv.multiply(small,cv.cvtColor(cv.subtract(g,196),cv.COLOR_GRAY2BGR),scale=1/420);small=cv.GaussianBlur(small,(0,0),7);im=cv.add(im,cv.resize(small,(W,H),interpolation=cv.INTER_LINEAR))
 return cv.addWeighted(im,1,grain(j%6),1,-128)
