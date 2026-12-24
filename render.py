# python render.py stills            -> check/s*.jpg contact sheets of every shot (light, one process)
# python render.py bake 0 45          -> runs shots 0..45 at eight moments (crash test) and stores the text outlines in out/text_0.bin
# python render.py join               -> joins them into text.bin (so machines without the fonts can draw the text)
# python render.py part 3 16          -> renders part 3 (0..15) of 16 of the whole film into out/ (for the render machines)
import sys,json,subprocess as sp,os
if os.name=='nt':
 # this PC cuts out under load: only the 4 small cores, low priority
 import ctypes;k=ctypes.windll.kernel32;k.GetCurrentProcess.restype=ctypes.c_void_p;h=ctypes.c_void_p(k.GetCurrentProcess());k.SetProcessAffinityMask(h,ctypes.c_size_t(0xF0000));k.SetPriorityClass(h,0x4000)
from engine import *
import engine
from scenes import S
import importlib
for m in('a1','a2','a3','a4','a5'):
 if (HERE/f'{m}.py').exists():importlib.import_module(m)
CUTS=json.loads((HERE/'cuts.json').read_text('utf8'))
def bounds(i):return (0,330) if i==0 else (14790,15510) if i==137 else tuple(round(x*30)+330 for x in CUTS[i-1][1:3])
def frame(i,j,scale=1.,wob=True):
 a,b=bounds(i);N=b-a;su=sk.Surface(int(W*scale),int(H*scale));G.C=su.getCanvas();G.C.clear(0xff000000);G.C.scale(scale,scale)
 if G.shot!=i:engine._img.clear()
 G.shot=i;G.T=(a+j)/30;G.s=j/30;G.t=j/max(1,N-1);G.d=N/30;S[i]();im=su.toarray(colorType=sk.ColorType.kBGRA_8888_ColorType)[:,:,:3].copy()
 return finish(im,a+j,wob) if scale==1 else im
def stills(ids,ps=(.2,.75),name='s'):
 cells=[]
 for i in ids:
  a,b=bounds(i);row=[]
  for p in ps:
   try:im=frame(i,int((b-a)*p),.35)
   except Exception as x:
    import traceback;print('SHOT',i,repr(x),traceback.format_exc().strip().split('\n')[-3:]);im=np.zeros((378,672,3),np.uint8)
   im=cv.resize(im,(480,270),interpolation=cv.INTER_AREA);cv.putText(im,str(i),(6,24),0,.7,(60,240,255),2);row.append(im)
  cells.append(np.hstack(row))
 while len(cells)%2:cells.append(np.zeros_like(cells[0]))
 cv.imwrite(str(HERE/f'check/{name}.jpg'),np.vstack([np.hstack(cells[k:k+2]) for k in range(0,len(cells),2)]))
if __name__=='__main__':
 ids=[]
 if sys.argv[1]=='stills':
  ids=list(range(int(sys.argv[2]),int(sys.argv[3])+1))
 elif sys.argv[1]=='pick':
  ids=[int(x) for x in sys.argv[3].split(',')];stills(ids,tuple(float(x) for x in sys.argv[4].split(',')) if len(sys.argv)>4 else (.2,.75),name=sys.argv[2]);ids=[]
 if ids:
  for k in range(0,len(ids),12):stills(ids[k:k+12],name=f's{ids[k]:03}')

 if sys.argv[1]=='bake':
  bad=0
  for i in range(int(sys.argv[2]),int(sys.argv[3])+1):
   a,b=bounds(i)
   for p in(0,.1,.25,.4,.55,.7,.85,1):
    try:frame(i,int((b-a-1)*p),.12)
    except Exception as x:bad+=1;print('SHOT',i,p,repr(x))
  (HERE/'out').mkdir(exist_ok=True);(HERE/f'out/text_{sys.argv[2]}.bin').write_bytes(engine.pickle.dumps(engine.USED));print('ok',sys.argv[2:],'errors',bad,'texts',len(engine.USED))
 if sys.argv[1]=='join':
  d={}
  for f in (HERE/'out').glob('text_*.bin'):d.update(engine.pickle.loads(f.read_bytes()))
  (HERE/'text.bin').write_bytes(engine.pickle.dumps(d));print(len(d),'texts')
 if sys.argv[1]=='part':
  k,n=int(sys.argv[2]),int(sys.argv[3]);E=bounds(137)[1];lo,hi=E*k//n,E*(k+1)//n;(HERE/'out').mkdir(exist_ok=True)
  p=sp.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','30','-i','-','-an','-c:v','libx264','-preset','medium','-crf','17','-g','60','-pix_fmt','yuv420p','-threads','2','-video_track_timescale','15360',str(HERE/f'out/part_{k:03}.mp4')],stdin=sp.PIPE)
  for i in range(138):
   a,b=bounds(i)
   for q in range(max(a,lo),min(b,hi)):p.stdin.write(frame(i,q-a).tobytes())
  p.stdin.close();assert p.wait()==0;print('part',k,lo,hi)
