# Separa el antebrazo de la linterna del cuerpo y reconstruye el abrigo que queda debajo.  (después de cuerpo.py)
import cv2,numpy as np,os,shutil
T='site/tex/';S='/tmp/yo_src/'
os.makedirs(S,exist_ok=True)
for f in('yo_c.jpg','yo_n.jpg','yo_m.png'):
    if not os.path.exists(S+f):shutil.copy(T+f,S+f)
c=cv2.imread(S+'yo_c.jpg');n=cv2.imread(S+'yo_n.jpg');m=cv2.imread(S+'yo_m.png');H,W=c.shape[:2]
P=lambda q:np.array([[int(u*W*16),int(v*H*16)] for u,v in q],np.int32)
def fill(q,g=1.):
    k=np.zeros((H,W),np.uint8);cv2.fillPoly(k,[P(q)],255,cv2.LINE_AA,4);return cv2.GaussianBlur(k,(0,0),g).astype(np.float32)/255
arm=fill([(.257,.246),(.23,.2535),(.19,.263),(.14,.2755),(.12,.30),(.10,.345),(.093,.36),(.10,.3655),(.15,.3655),(.205,.354),(.235,.343),(.25,.335),(.29,.305),(.30,.2985),(.335,.2978),(.35,.287),(.352,.278),(.368,.2745),(.385,.265),(.397,.259),(.40,.25),(.405,.241),(.42,.233),(.424,.2245),(.412,.2205),(.40,.213),(.39,.209),(.374,.2065),(.37,.2025),(.357,.2025),(.35,.2075),(.34,.211),(.33,.2155),(.315,.2155),(.30,.2205),(.28,.23),(.262,.236),(.262,.245)],1.2)
hueco=fill([(.185,.375),(.2,.33),(.224,.295),(.236,.32),(.232,.35),(.231,.375)],1.5)
# abrigo reconstruido con el lado sano, en espejo
reg=np.zeros((H,W),np.uint8);cv2.fillPoly(reg,[P([(.225,.262),(.25,.232),(.30,.205),(.35,.195),(.39,.196),(.44,.215),(.44,.25),(.41,.285),(.37,.31),(.33,.345),(.27,.37),(.245,.365),(.24,.31)])],255,8,4)
def mir(i):return i[:,np.clip((.985*W-np.arange(W)).astype(int),0,W-1)]
ys,xs=np.where(reg>0);ce=(int((xs.min()+xs.max())//2),int((ys.min()+ys.max())//2))
src=mir(c).copy();src=np.clip(src*.8,0,255).astype(np.uint8)
g=cv2.GaussianBlur(reg,(0,0),7).astype(np.float32)[...,None]/255
hole=cv2.dilate((reg>0).astype(np.uint8),np.ones((9,9)));b=c.copy()
lo=cv2.inpaint(cv2.resize(c,(W//4,H//4),interpolation=3),cv2.resize(hole,(W//4,H//4),interpolation=0),9,cv2.INPAINT_TELEA);lo=cv2.GaussianBlur(cv2.resize(lo,(W,H)),(0,0),16).astype(np.float32)
hi=src.astype(np.float32)-cv2.GaussianBlur(src.astype(np.float32),(0,0),22)
tone=cv2.GaussianBlur(src.astype(np.float32),(0,0),22)
b=np.clip(c*(1-g)+(lo*.25+tone*.6+hi*.95)*g,0,255)
mn=mir(n).astype(np.float32);mn[...,2]=255-mn[...,2];nb=n*(1-g)+mn*g
a=m[...,2].astype(np.float32)*(1-hueco);rel=m[...,0].astype(np.float32);mb=np.dstack([rel,m[...,1],a])
cv2.imwrite(T+'yo_c.jpg',b,[1,88]);cv2.imwrite(T+'yo_n.jpg',nb,[1,86]);cv2.imwrite(T+'yo_m.png',mb.astype(np.uint8))
u0,u1,v0,v1=.08,.44,.19,.38;R=(slice(int(v0*H),int(v1*H)),slice(int(u0*W),int(u1*W)));sz=(448,768)
def cr(i,k=3):return cv2.resize(i[R],sz,interpolation=k)
# color sangrado para bordes limpios
core=(arm>.97).astype(np.uint8);col=c.astype(np.float32);acc=col*core[...,None];k=core.astype(np.float32)
for s in(2,6,18):
    q=cv2.GaussianBlur(core.astype(np.float32),(0,0),s);f=(k<.5)&(q>.004);acc[f]=cv2.GaussianBlur(col*core[...,None],(0,0),s)[f]/q[f][:,None];k[f]=1
bx=cv2.distanceTransform((arm>.5).astype(np.uint8),cv2.DIST_L2,5);rl=np.sqrt(np.clip(1-(1-np.clip(bx/38,0,1))**2,0,1));rl=cv2.GaussianBlur(rl,(0,0),3)
cv2.imwrite(T+'ya_c.jpg',cr(acc),[1,90]);cv2.imwrite(T+'ya_n.jpg',cr(n),[1,86]);cv2.imwrite(T+'ya_m.png',np.dstack([cr(rl)*255,cr(arm)*0,np.clip(cr(arm),0,1)*255]).clip(0,255).astype(np.uint8))
al=a[...,None]/255;o=np.clip(b*al*2.2+70*(1-al),0,255)[int(.14*H):int(.5*H)];aa=cr(arm)[...,None].clip(0,1);o2=np.clip(cr(acc)*aa*2.2+70*(1-aa),0,255)
cv2.imwrite('/tmp/g.jpg',np.hstack([cv2.resize(o.astype(np.uint8),(820,1040)),cv2.resize(o2.astype(np.uint8),(606,1040))]))
