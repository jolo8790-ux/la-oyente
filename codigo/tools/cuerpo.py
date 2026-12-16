# Foto del jugador -> textura + relieve + máscara de la capucha.  uso: cuerpo.py original.png|captura.jpg
import sys,cv2,numpy as np
im=cv2.imread(sys.argv[1],cv2.IMREAD_UNCHANGED)
if im.shape[2]==4: a=im[...,3].astype(np.float32)/255; rgb=im[...,:3]
else:
    rgb=im[24:866,2:474]; bg=np.median(rgb[5:40,5:60].reshape(-1,3),0).astype(np.float32)
    d=np.abs(rgb.astype(np.float32)-bg).max(2); m=(d>26).astype(np.uint8)
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)); n,l,s,_=cv2.connectedComponentsWithStats(m); m=(l==1+np.argmax(s[1:,4])).astype(np.uint8)
    S=3; rgb=cv2.resize(rgb,None,fx=S,fy=S,interpolation=cv2.INTER_LANCZOS4); a=cv2.resize(m.astype(np.float32),None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC); a=np.clip((cv2.GaussianBlur(a,(0,0),2.6)-.55)/.3,0,1)
ys,xs=np.where(a>.5); y0,y1,x0,x1=ys.min(),ys.max(),xs.min(),xs.max(); print('caja',x0,x1,y0,y1,rgb.shape)
p=int((y1-y0)*.01); rgb=rgb[y0-p if y0>p else 0:y1+p,x0-p:x1+p]; a=a[y0-p if y0>p else 0:y1+p,x0-p:x1+p]
H=1536; W=768; h,w=a.shape; s=H/h; nw=int(w*s); print('ancho/alto',w/h,nw)
rgb=cv2.resize(rgb,(W,H),interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC); a=cv2.resize(a,(W,H)).astype(np.float32)
# redondear la punta de la capucha
X,Yy=np.meshgrid(np.arange(W)/W,np.arange(H)/H); cx=np.where(a[int(H*.03)]>.5)[0].mean()/W; top=.008+.052*np.clip(np.abs(X-cx)/.17,0,3)**2.2; a=a*np.clip((Yy-top)*H/4,0,1)
# sangrar color hacia afuera para que no haya borde claro
core=(a>.93).astype(np.uint8); core=cv2.erode(core,np.ones((5,5),np.uint8)); acc=rgb.astype(np.float32)*core[...,None]; k=core.astype(np.float32)
for g in(3,9,27):
    c=cv2.GaussianBlur(rgb.astype(np.float32)*core[...,None],(0,0),g); q=cv2.GaussianBlur(core.astype(np.float32),(0,0),g); f=(k<.5)&(q>.004); acc[f]=c[f]/q[f][:,None]; k[f]=1
rgb=np.clip(acc,0,255)
# interior oscuro de la capucha
lum=cv2.GaussianBlur(rgb.astype(np.float32).mean(2),(0,0),2); z=np.zeros((H,W),np.uint8); z[int(H*.05):int(H*.17)]=1
hd=((lum<13)&(z>0)&(a>.9)).astype(np.uint8); hd=cv2.morphologyEx(hd,cv2.MORPH_OPEN,np.ones((9,9),np.uint8)); hd=cv2.morphologyEx(hd,cv2.MORPH_CLOSE,np.ones((25,25),np.uint8)); n,l,s_,_=cv2.connectedComponentsWithStats(hd); hd=(l==1+np.argmax(s_[1:,4])).astype(np.uint8); yy,xx=np.where(hd); print('capucha u',xx.min()/W,xx.max()/W,'v',yy.min()/H,yy.max()/H)
hood=cv2.GaussianBlur(hd.astype(np.float32),(0,0),5)
# relieve: silueta inflada + brazo adelantado
asp=w/h; bx=cv2.resize((a>.5).astype(np.uint8),(int(H*asp),H)); dt=cv2.distanceTransform(bx,cv2.DIST_L2,5); dt=cv2.resize(dt,(W,H)); R=H*.085
ht=np.sqrt(np.clip(1-(1-np.clip(dt/R,0,1))**2,0,1)); ht=cv2.GaussianBlur(ht,(0,0),7)
det=cv2.GaussianBlur(lum,(0,0),3)-cv2.GaussianBlur(lum,(0,0),16)
hh=ht*.10*H/1.8+det*.35*(1-hood)
hh=cv2.GaussianBlur(hh,(0,0),1.5); gx=cv2.Sobel(hh,cv2.CV_32F,1,0,ksize=3)/8*(W/(H*asp)); gy=cv2.Sobel(hh,cv2.CV_32F,0,1,ksize=3)/8; N=np.dstack([-gx,gy,np.ones_like(gx)]); N/=np.linalg.norm(N,axis=2,keepdims=True)
cv2.imwrite('site/tex/yo_c.jpg',rgb,[1,88]); cv2.imwrite('site/tex/yo_n.jpg',((N*.5+.5)*255)[...,::-1],[1,86]); cv2.imwrite('site/tex/yo_m.png',np.dstack([ht*255,hood*255,a*255]).astype(np.uint8)) # R=alfa G=capucha B=relieve
cv2.imwrite('/tmp/yo.jpg',np.hstack([rgb*a[...,None]+90*(1-a[...,None]),((N*.5+.5)*255)[...,::-1],np.dstack([ht*255,hood*255,a*255])]))
