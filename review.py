# python review.py film.mp4 outdir [scene scene ..] -> eight full pictures per scene (scene-0 is its first, scene-7 its last frame; 16 for the
# long scenes 136 and 137) and contact sheets with four scenes each
import cv2,sys,numpy as np,render as r
from pathlib import Path
v=cv2.VideoCapture(sys.argv[1]);O=Path(sys.argv[2]);O.mkdir(parents=True,exist_ok=True);want={};only=[int(x) for x in sys.argv[3:]] or range(138)
for i in only:
 a,b=r.bounds(i);n=16 if i>135 else 8
 for k in range(n):want.setdefault(a+round((b-a-1)*k/(n-1)),[]).append((i,k,n))
S={};g=0
while g<=max(want):
 if not v.grab():break
 if g in want:
  im=v.retrieve()[1]
  for i,k,n in want[g]:
   cv2.imwrite(str(O/f'{i}-{k}.jpg'),im,[1,86]);s=S.setdefault(i,np.zeros((270*(n//4),1920,3),np.uint8));c=cv2.resize(im,(480,270),interpolation=cv2.INTER_AREA);cv2.putText(c,f'{i}-{k}',(8,24),0,.7,(60,240,255),2);y,x=k//4*270,k%4*480;s[y:y+270,x:x+480]=c
 g+=1
q=sorted(S);R=[]
for i in q+[None]:
 if R and (i is None or len(R)==4 or i>135):cv2.imwrite(str(O/f'sheet-{R[0]:03}.jpg'),np.vstack([S[j] for j in R]),[1,88]);R=[]
 if i is not None:R.append(i)
print(len(want),'pictures',len(S),'scenes')
