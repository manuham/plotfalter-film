# python flow.py K  -> check/flow_K.jpg and a jump test: reads part K (small pictures), 1 picture every 2 s, and lists sudden jumps inside a shot
import subprocess as sp,numpy as np,cv2,sys,glob,render as r
from pathlib import Path
k=int(sys.argv[1]);f=f'out/part_{k:03}.mp4';w,h=192,108;lo=15510*k//20
q=sp.run(['ffmpeg','-v','error','-threads','2','-i',f,'-vf',f'scale={w}:{h}:flags=area','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True);a=np.frombuffer(q.stdout,np.uint8).reshape(-1,h,w,3)
n=len(a);cuts={r.bounds(i)[0]:i for i in range(138)};d=np.abs(a[1:].astype(np.int16)-a[:-1]).mean((1,2,3));J=[]
for t in range(1,n):
    g=lo+t
    if g in cuts:continue
    m=np.median(d[max(0,t-8):t+7])
    if d[t-1]>max(2.2,m*3.5):i=[c for s,c in cuts.items() if s<=g][-1] if 0 else max(c for s,c in cuts.items() if s<=g);J.append((i,g-r.bounds(i)[0],round(float(d[t-1]),1)))
print('part',k,n,'frames, jumps (shot, frame, size):',J,'black:',int((a.mean((1,2,3))<3).sum()),q.stderr.decode()[:200])
