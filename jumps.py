# python jumps.py preview.mp4 -> small sudden jumps in one area of the picture (elbow flips, head flips), biggest per shot
import cv2,numpy as np,sys,render as r
cv2.setNumThreads(3);v=cv2.VideoCapture(sys.argv[1]);B=[r.bounds(i) for i in range(138)];p=None;D=np.zeros((15510,9,16),np.float32)
for g in range(15510):
    ok,im=v.read()
    if not ok:break
    im=cv2.resize(cv2.cvtColor(im,6),(128,72),interpolation=3).astype(np.float32)
    if p is not None:D[g]=np.abs(im-p).reshape(9,8,16,8).mean((1,3))
    p=im
for i,(a,b) in enumerate(B):
    best=(0,0)
    for g in range(a+1,b):
        w=np.r_[D[max(a+1,g-5):g],D[g+1:min(b,g+6)]];x=D[g]-2.2*(w.max(0) if len(w) else 0);m=float(x.max())
        if m>best[0]:best=(m,g-a)
    if best[0]>5:print(f'shot {i} frame {best[1]}/{b-a} size {best[0]:.0f}')
