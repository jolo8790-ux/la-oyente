# Texturas propias, repetibles, calculadas (color, relieve, rugosidad)
import numpy as np, cv2
from scipy.spatial import cKDTree
rng=np.random.default_rng(11)
def noise(S,lo,hi,ax=1.,ay=1.,p=1.):
    f=np.fft.fftfreq(S)*S;X,Y=np.meshgrid(f*ax,f*ay);r=np.hypot(X,Y);A=np.where((r>=lo)&(r<=hi),1/np.maximum(r,1)**p,0)
    n=np.fft.ifft2(np.fft.fft2(rng.standard_normal((S,S)))*A).real;return ((n-n.mean())/n.std()).astype(np.float32)
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def vor(S,n,jit=None):
    p=rng.random((n,2))*S;q=np.concatenate([p+np.array([i,j])*S for i in(-1,0,1)for j in(-1,0,1)]);g=np.stack(np.meshgrid(np.arange(S),np.arange(S)),-1).reshape(-1,2).astype(np.float32)
    if jit is not None:g=g+jit.reshape(-1,2)
    d,i=cKDTree(q).query(g,k=2);return (d[:,1]-d[:,0]).reshape(S,S).astype(np.float32),(i[:,0]%n).reshape(S,S)
def col(*c):return np.array(c,np.float32)/255
def mixc(a,b,t):return a+(b-a)*t[...,None]
def save(n,C,H,Rg,ns=2.,q=86,nq=88,small=0):
    S=H.shape[0];dx=(np.roll(H,-1,1)-np.roll(H,1,1))*ns*S/256;dy=(np.roll(H,-1,0)-np.roll(H,1,0))*ns*S/256;l=1/np.sqrt(dx*dx+dy*dy+1)
    N=np.stack([-dx*l,dy*l,l],-1)*.5+.5
    def w(f,a,q,s=0):
        a=(np.clip(a,0,1)*255).astype(np.uint8);a=a[...,::-1] if a.ndim==3 else a
        if s:a=cv2.resize(a,(s,s),interpolation=cv2.INTER_AREA)
        cv2.imwrite(f'site/tex/{f}.jpg',a,[cv2.IMWRITE_JPEG_QUALITY,q])
    w(n+'_c',C,q);w(n+'_n',N,nq,small);w(n+'_r',Rg,80,512 if S>512 else 0)
S=1024;u,v=np.meshgrid(np.arange(S)/S,np.arange(S)/S)
def grain(S,yy,xx,seed,w1,w2,st):
    # anillos de un corte de tronco: r crece desde un centro lejano, con vetas en V
    r=np.random.default_rng(seed);c=r.uniform(-.3,1.3);k=r.uniform(.10,.3);x0=r.uniform(-.5,1.5)
    R=np.sqrt((yy-c)**2+(k*(xx-x0))**2+.004)*r.uniform(9,16)+.16*w1+.05*w2
    t=R%1;late=ss(.35,.93,t)*(1-ss(.93,1.,t));return late
# --- madera de muebles
w1,w2=noise(S,1,6,1.4,5),noise(S,6,40,.25,3);fib=noise(S,12,400,14,1,.35);por=noise(S,30,500,22,1,.1)
late=sum((lambda g:g)(grain(S,(v*4)%1,u,40+i,w1,w2,0))*((v*4).astype(int)==i) for i in range(4))
late=cv2.GaussianBlur(np.tile(late,(1,1)).astype(np.float32),(0,0),2.2);big=noise(S,1,5,1,1.5)
k=.70-.17*late+.04*fib-.16*ss(1.35,2.2,por)+.05*big
scr=ss(2.6,3.3,noise(S,20,300,1,18,.2));H=.05*fib-.35*ss(1.2,2.1,por)+.12*late
C=np.stack([k,k*.93-.02*late,k*.84-.04*late],-1)*(1+.12*scr[...,None]);save('wood',C,H*.5,.46+.12*late+.06*big+.1*ss(1.2,2.2,por)+.15*scr,1.0)
# --- piso de tablas (6 tablas por 2 m)
n=6;r=np.floor(v*n).astype(int);fv=v*n-r;off=rng.random(n)[r];U=(u+off)%1;cut=rng.uniform(.35,.65,n)[r];b=(U>cut).astype(int);fu=np.where(b==0,U/cut,(U-cut)/(1-cut));ln=np.where(b==0,cut,1-cut)
late=np.zeros((S,S),np.float32);tone=np.zeros((S,S),np.float32);hue=np.zeros((S,S),np.float32);bow=np.zeros((S,S),np.float32);fibS=np.zeros((S,S),np.float32)
for i in range(n):
    for j in(0,1):
        m=(r==i)&(b==j);late+=m*grain(S,fv,fu*ln*3,100+i*7+j,w1*.8,w2*.7,0);tone+=m*rng.uniform(-.15,.14);hue+=m*rng.uniform(-.05,.06);bow+=m*rng.uniform(.02,.1);fibS+=m*np.roll(fib,rng.integers(S),1)
ex=np.minimum(fu,1-fu)*ln*S;ey=np.minimum(fv,1-fv)*S/n;wob=.7*noise(S,8,60);edge=np.minimum(ss(.6,3.2,ey+wob),ss(.8,3,ex+wob*.4));late=cv2.GaussianBlur(late,(0,0),.9)
dirt=noise(S,2,30,1,1,1.1);wear=ss(.2,1.7,noise(S,1,12,.6,1.2,1.2));scr=ss(2.4,3.2,noise(S,14,400,16,1.2,.2))+ss(2.8,3.5,noise(S,14,300,2,14,.2))
k=(.50+tone-.19*late+.05*fibS+.08*wear)*(1-.28*ss(.5,2,dirt))*(.22+.78*edge);k*=1-.25*(1-ss(0,16,ey))*.8
nail=np.zeros((S,S),np.float32)
for i in range(n):
    for x in(0,cut[int((i+.5)*S/n),0]):
        for o in(-.012,.012):
            for y in(.22,.78):cv2.circle(nail,(int(((x-off[int((i+.5)*S/n),0]+o)%1)*S),int((i+y)*S/n)),3,1,-1,cv2.LINE_AA)
k=k*(1-.7*nail);C=np.stack([k*(1.0+hue),k*.79,k*(.60-hue)],-1);g=k.mean();C=mixc(C,np.repeat((C.mean(-1)*1.08)[...,None],3,-1),.28+.4*wear)
H=edge*1.5+bow*-((fv-.5)**2)*4+.06*fibS+.14*late-.5*nail-.12*scr;save('floor',C,H,np.clip(.50+.2*ss(0,2,dirt)+.14*wear+.25*(1-edge)-.10*(late)+.12*scr,0,1),1.5)
# --- papel tapiz damasco
M=cv2.UMat(np.zeros((4,4),np.uint8)).get();W,Hh=1024//3+1,512
def damask():
    w,h=683,1024;im=np.zeros((h,w),np.uint8);cx=w//2
    def leaf(x,y,a,l,wd,c=255):
        t=np.linspace(0,1,24);s=np.sin(np.pi*t**.75)*wd;bend=.5*np.sin(np.pi*t)*l*.28
        px=t*l;top=np.stack([px,bend-s],1);bot=np.stack([px,bend+s],1)[::-1];P=np.concatenate([top,bot]);ca,sa=np.cos(a),np.sin(a)
        for m in(1,-1):
            Q=np.stack([m*(P[:,0]*ca-P[:,1]*sa)+m*x+cx,P[:,0]*sa+P[:,1]*ca+y],1);cv2.fillPoly(im,[np.int32(Q*16)],c,cv2.LINE_AA,4)
            V=np.stack([t[2:-3]*l,bend[2:-3]],1);V=np.stack([m*(V[:,0]*ca-V[:,1]*sa)+m*x+cx,V[:,0]*sa+V[:,1]*ca+y],1);cv2.polylines(im,[np.int32(V*16)],False,0,3,cv2.LINE_AA,4)
    for yy in(512,):
        for a,l,wd,y in((-1.45,200,34,0),(-1.0,190,32,10),(-.55,170,30,40),(-.1,140,26,75),(.45,120,24,110),(1.0,120,20,130)):leaf(6,yy+y,a,l,wd)
        for a,l,wd,y in((-1.2,90,15,-5),(-.75,90,14,18),(-.3,80,13,50)):leaf(0,yy+y,a,l,wd,0)
        for a,l,wd,y in((-1.3,80,9,-5),(-.75,80,8,18),(-.3,70,8,50)):leaf(0,yy+y,a,l,wd,255)
        for m in(1,-1):
            t=np.linspace(0,1,80)
            q=np.stack([cx+m*(40+215*np.sin(t*np.pi*.98)),yy+250-500*t],1);cv2.polylines(im,[np.int32(q*16)],False,255,9,cv2.LINE_AA,4)
            for s in np.linspace(.1,.9,11):
                x=40+215*np.sin(s*np.pi*.98);y=250-500*s;P=np.array([cx+m*(x+18),yy+y]);cv2.ellipse(im,(int(P[0]),int(P[1])),(19,8),m*(-60+110*s),0,360,255,-1,cv2.LINE_AA)
            for k in range(26):
                a=k*.36;R=46-k*1.6;cv2.circle(im,(int(cx+m*(150+R*np.cos(a))),int(yy+205+R*np.sin(a))),4,255,-1,cv2.LINE_AA)
        for y,R in((150,26),(190,18),(222,12),(246,7)):cv2.circle(im,(cx,yy+y),R,255,-1,cv2.LINE_AA);cv2.circle(im,(cx,yy+y),max(2,R-8),0,2,cv2.LINE_AA)
    return np.maximum(im,0)
d=damask();A=cv2.resize(d,(256,384),interpolation=cv2.INTER_AREA)
big=np.zeros((S,S),np.uint8);tile=np.zeros((512,256),np.uint8);A=cv2.resize(d[200:830],(300,290),interpolation=cv2.INTER_AREA)
for X in range(5):
    for Y in range(5):
        cx=X*256;cy=Y*256+(X%2)*0
        if (X+Y)%2:continue
        x0,y0=cx-150,cy-145
        for yy in range(290):
            ys=(y0+yy)%S;xs=(x0+np.arange(300))%S;big[ys,xs]=np.maximum(big[ys,xs],A[yy])
mot=big.astype(np.float32)/255
drip=noise(S,2,60,.2,1,1.2);st=noise(S,1,24,1,.8,1.4);pap=noise(S,60,500,1,1,.2);seam=ss(2.5,.6,np.abs((np.arange(S)[None]%512)-256))*np.ones((S,1))
pe=ss(1.95,2.12,noise(S,2,60,1,.7,1.35));ring=np.exp(-((noise(S,1,7,1,1,1.6)-.9)/.07)**2)
k=.66+.13*(mot-.3)+.022*pap;k*=1-.22*ss(.2,1.9,st)-.2*ss(.5,2.1,drip)-.16*ring;k*=1-.35*seam
C=np.stack([k,k*.965,k*.88],-1);C=mixc(C,np.stack([k*.98,k*.84,k*.6],-1),.6*ss(.2,2,st));pl=.56+.07*noise(S,3,200);ed=np.clip(pe*(1-pe)*4,0,1);C=mixc(C,np.stack([pl,pl*.93,pl*.82],-1),pe)*(1-.45*ed[...,None])
save('wall',C,.10*mot*(1-pe)-.55*pe+.018*pap+.10*noise(S,2,12,1,.6,1)*.5-.2*seam,np.clip(.86-.16*mot*(1-pe)+.1*pe,0,1),1.7)
# --- azulejo de pared
n=6;X,Y=u*n,v*n;i,j=X.astype(int),Y.astype(int);a,b=X-i,Y-j;e=np.minimum(np.minimum(a,1-a),np.minimum(b,1-b))*S/n;idr=rng.random((n,n))[j,i];tl=rng.uniform(-1,1,(2,n,n))[:,j,i]
cr,_=vor(S,1500,np.stack([noise(S,10,80),noise(S,10,80)],-1)*2.2);craz=ss(1.3,.2,cr)*ss(-.2,1.4,noise(S,1,8)+idr-.4);body=ss(1.6,4.5,e);glz=noise(S,3,24,1,1,1.2)
ck=np.zeros((S,S),np.float32)
for _ in range(7):
    q=np.array([rng.integers(S),rng.integers(S)],float);an=rng.uniform(0,6.3)
    for _ in range(26):
        z=q+np.array([np.cos(an),np.sin(an)])*8;cv2.line(ck,tuple(np.int32(q)),tuple(np.int32(z)),1.,1,cv2.LINE_AA);q=z;an+=rng.uniform(-.4,.4)
drip=noise(S,2,50,.13,1,1.1);rust=ss(1.0,2.4,drip);gr=ss(9,1.5,e)
k=.74+.09*(idr-.5)+.03*glz-.16*craz;C=np.stack([k,k*.985,k*.915],-1);C=C*(1-.34*gr[...,None]*body[...,None]);C=mixc(C,C*col(170,112,60),.65*rust);gk=.23+.05*noise(S,20,300);C=mixc(np.stack([gk,gk*.9,gk*.75],-1),C,body)*(1-.75*ck[...,None])
H=body*1.1+(tl[0]*(a-.5)+tl[1]*(b-.5))*.5*body+.05*glz-.06*craz-.4*ck;save('tile',C,H,np.clip(.17+.5*(1-body)+.22*rust+.2*craz+.12*ss(0,2,glz)+.3*gr,0,1),1.8)
# --- piso damero de mármol gastado
n=4;X,Y=u*n,v*n;i,j=X.astype(int),Y.astype(int);a,b=X-i,Y-j;e=np.minimum(np.minimum(a,1-a),np.minimum(b,1-b))*S/n;bk=((i+j)%2).astype(np.float32);vw=np.stack([noise(S,2,40),noise(S,2,40)],-1)
def veins(s):
    q=np.zeros((S,S),np.float32)
    for f,wd in((3,.05),(6,.045),(11,.06)):q+=np.exp(-(np.abs(noise(S,1,f*5,1,1.3,1.3))/wd)**1)*(.8/np.sqrt(f/3))
    return np.clip(q,0,1)
vn=veins(1);vb=veins(2);body=ss(.8,2.4,e);wr=ss(.1,2,noise(S,1,20,1,1,1.2));chip=ss(3.4,1.2,e+2.2*noise(S,20,90))
lt=.64+.04*noise(S,2,30)-.26*vn;dk=.085+.015*noise(S,2,40)+.22*vb*.7;k=lt*(1-bk)+dk*bk;k=k*(1-.18*wr*(1-bk))+.06*wr*bk
C=np.stack([k,k*.97,k*(.91+.05*bk)],-1);C=mixc(C,np.repeat((.12+.02*noise(S,20,300))[...,None],3,-1)*col(255,235,205),np.maximum(1-body,chip*.8))*(1-.35*ss(.8,2.4,noise(S,2,40))[...,None])*(1-.0*ck[...,None])
ck2=np.roll(ck,(300,180),(0,1));C*=1-.7*ck2[...,None]
save('marble',C,body*.7-.5*chip-.35*ck2+.02*wr,np.clip(.20+.36*wr+.35*(1-body)+.3*chip,0,1),1.4)
# --- cielo raso
S=512 if 0 else 1024;jit=np.stack([noise(S,2,60),noise(S,2,60)],-1)*13;cr,_=vor(S,14,jit);ac=ss(-.3,.9,noise(S,1,5));crk=ss(2.4,.5,cr)*ac;cr2,_=vor(S,90,jit*.5);fl=ss(1.3,.3,cr2)*ss(.6,1.5,noise(S,1,6));crk=np.maximum(crk,fl*.8)
wst=noise(S,1,9,1,1,1.6);rg=np.exp(-((wst-1.)/.05)**2)+.6*np.exp(-((wst-1.25)/.04)**2);ins=ss(.95,1.5,wst);peel=ss(2.2,2.3,noise(S,3,70,1,1,1.2));fn=noise(S,80,500,1,1,.2)
k=.63+.035*noise(S,2,40)+.02*fn;k*=1-.45*crk;C=np.stack([k,k*.965,k*.89],-1);C=mixc(C,C*col(190,140,82),np.clip(.22*ins+.5*rg,0,1));C=mixc(C,np.stack([k*.62,k*.55,k*.46],-1),peel)
save('plaster',C,-.7*crk-.5*peel+.03*fn+.09*noise(S,2,20),np.clip(.9-.0*k,0,1),1.5,small=512)
# --- telas, cuero, esmalte, metal, ladrillo  (512)
S=512;x,y=np.meshgrid(np.arange(S),np.arange(S))
wa=np.sin(x*2*np.pi/8)*np.where((y//4)%2==0,1,-1);wf=np.sin(y*2*np.pi/8)*np.where((x//4)%2==0,1,-1);sl=noise(S,10,250,1,30,.2)+noise(S,10,250,30,1,.2);mg=noise(S,1,14,1,1,1.3);we=np.maximum(wa,wf);k=.64+.07*we+.05*sl+.05*mg;k*=1-.22*ss(.7,2,noise(S,1,10))
save('cloth',np.stack([k,k*.98,k*.95],-1),we*.22+.07*sl+.35*noise(S,1,7,1,1,1.4)*.5,np.full((S,S),.95,np.float32),1.)
c1,id1=vor(S,5200);cre=np.zeros((S,S),np.float32);cr3,_=vor(S,60,np.stack([noise(S,3,40),noise(S,3,40)],-1)*9);cre=ss(3.2,.4,cr3)*ss(-.2,1.2,noise(S,1,6));pb=ss(.1,2.4,c1);wr=ss(.5,1.9,noise(S,1,16,1,1,1.2))
k=.58+.10*pb+.03*rng.random(5200).astype(np.float32)[id1]-.2*cre;C=np.stack([k,k*.97,k*.93],-1);C=mixc(C,np.stack([k*1.25,k*1.1,k*.95],-1),.28*wr)
save('leather',C,.32*pb-.8*cre+.12*noise(S,2,14),np.clip(.36+.25*wr+.18*(1-pb)+.1*cre,0,1),1.)
jit=np.stack([noise(S,4,50),noise(S,4,50)],-1)*3;cr4,_=vor(S,420,jit);cz=ss(1.,.1,cr4)*ss(0,1.4,noise(S,1,6));chips=ss(2.25,2.4,noise(S,4,60,1,1,.9));hal=ss(1.5,2.4,cv2.GaussianBlur(noise(S,4,60,1,1,.9)*0+chips*3,(0,0),6));rs=ss(.9,2.3,noise(S,1,40,.14,1,1.1));gm=ss(.2,2,noise(S,1,12,1,1,1.4))
k=.86+.02*noise(S,2,20)-.10*cz;C=np.stack([k,k*.985,k*.93],-1);C=mixc(C,C*col(205,168,118),.35*gm+.45*rs);C=mixc(C,C*col(150,88,45),.8*hal);C=mixc(C,np.stack([np.full_like(k,.13),np.full_like(k,.075),np.full_like(k,.05)],-1),chips)
save('enamel',C,-.5*chips-.03*cz+.03*noise(S,2,12),np.clip(.13+.12*gm+.16*rs+.7*chips+.08*cz,0,1),1.)
br=noise(S,30,400,30,1,.15);pat=ss(-.2,1.6,noise(S,2,60,1,1,1.1));pit=ss(2.1,2.6,noise(S,30,200,1,1,.3));k=.78+.05*br-.2*pat-.25*pit;C=np.stack([k,k*.97,k*.92],-1);C=mixc(C,C*col(170,200,165),.25*pat)
save('metal',C,.03*br-.3*pit-.05*pat,np.clip(.24+.34*pat+.3*pit+.04*br,0,1),1.)
n=8;Y=y/S*n;j=Y.astype(int);X=x/S*4+(j%2)*.5;i=np.floor(X).astype(int)%4;a,b=(X%1),(Y%1);e=np.minimum(np.minimum(a,1-a)*S/4,np.minimum(b,1-b)*S/n)+1.6*noise(S,10,80);bd=ss(2,5.5,e);t=rng.random((n,4))[j,i];sg=noise(S,20,250,1,1,.5)
C=mixc(col(120,66,48)*np.ones((S,S,3)),col(84,50,42)*np.ones((S,S,3)),t)*(1+.12*sg[...,None]);C=mixc(np.repeat((.33+.04*sg)[...,None],3,-1)*col(255,238,215),C,bd)*(1-.4*ss(.2,2,noise(S,1,10))[...,None])
save('brick',C,bd*1.1+.12*sg+t*.3*bd,np.full((S,S),.9,np.float32),1.6)
# --- alfombra persa
S=1024;q=np.zeros((S,S,3),np.float32);red,nav,gold,iv,te=col(92,30,27),col(28,31,43),col(141,110,68),col(160,145,114),col(50,68,64)
im=np.ones((S,S,3),np.float32)*red;bd=lambda a,b,c:cv2.rectangle(im,(a,a),(S-a,S-a),[float(z) for z in c],-1,cv2.LINE_AA)
bd(0,0,nav);bd(22,0,iv);bd(30,0,red);bd(58,0,gold);bd(64,0,nav);bd(150,0,gold);bd(156,0,iv);bd(164,0,te);bd(190,0,gold);bd(196,0,red)
def ros(x,y,R,cs,m=8,ph=0):
    for s,c in cs:
        t=np.linspace(0,2*np.pi,140);rr=R*s*(1+.17*np.cos(m*t+ph));cv2.fillPoly(im,[np.int32(np.stack([x+rr*np.cos(t),y+rr*np.sin(t)],1)*16)],[float(z) for z in c],cv2.LINE_AA,4)
L=lambda z:[float(a) for a in z]
def vine(P,c,w=3):cv2.polylines(im,[np.int32(np.array(P)*16)],False,L(c),w,cv2.LINE_AA,4)
for side in range(4):
    for k in range(9):
        t=107+k*(S-214)/8;p=[(t,107),(S-107,t),(S-t,S-107),(107,S-t)][side];ros(*p,27,[(1,gold),(.82,red),(.5,iv),(.25,nav)],8)
        if k<8:
            t2=t+(S-214)/16;p2=[(t2,107),(S-107,t2),(S-t2,S-107),(107,S-t2)][side];ros(*p2,13,[(1,iv),(.6,te)],5)
            tt=np.linspace(0,1,30);A=107+(k+tt)*(S-214)/8;Bq=107+24*np.sin(tt*2*np.pi);vine([[(a,b),(S-b,a),(S-a,S-b),(b,S-a)][side] for a,b in zip(A,Bq)],gold)
    for k in range(34):
        t=44+k*(S-88)/33;p=[(t,44),(S-44,t),(S-t,S-44),(44,S-t)][side];ros(*p,9,[(1,gold),(.5,nav)],4)
    for k in range(40):
        t=177+k*(S-354)/39;p=[(t,177),(S-177,t),(S-t,S-177),(177,S-t)][side];ros(*p,7,[(1,iv if k%2 else gold)],4)
r2=np.random.default_rng(5)
pts=[(r2.uniform(215,S/2),r2.uniform(215,S/2)) for _ in range(70)]
for x,y in pts:
    for X,Y in((x,y),(S-x,y),(x,S-y),(S-x,S-y)):
        g=r2.uniform(0,6);vine([(X+t*34*np.cos(g+t*2),Y+t*34*np.sin(g+t*2)) for t in np.linspace(0,1,14)],te,2);ros(X,Y,10+(x*7)%9,[(1,gold if int(x)%2 else iv),(.62,nav if int(y)%2 else te),(.3,iv)],6)
for cx,cy in((196,196),(S-196,196),(196,S-196),(S-196,S-196)):pass
ros(S/2,S/2,252,[(1,iv),(.975,nav),(.8,gold),(.785,te),(.6,gold),(.585,red),(.38,iv),(.365,nav),(.2,gold),(.12,red)],12)
for k in range(12):
    a=k*np.pi/6;ros(S/2+222*np.cos(a),S/2+222*np.sin(a),15,[(1,gold),(.55,red)],5);ros(S/2+172*np.cos(a+.26),S/2+172*np.sin(a+.26),18,[(1,iv),(.6,red),(.3,gold)],6);ros(S/2+120*np.cos(a),S/2+120*np.sin(a),13,[(1,gold),(.5,nav)],5)
x,y=np.meshgrid(np.arange(S),np.arange(S));kn=np.sin(x*np.pi/2)*.5+np.sin(y*np.pi/1.5)*.5;pn=noise(S,60,500,1,2.5,.2);wr=ss(.4,2.2,noise(S,1,12,1,1,1.2));st=ss(1.4,2.2,noise(S,1,9,1,1,1.6))
im=cv2.GaussianBlur(im,(0,0),.9);im*=(1+.07*pn+.05*kn)[...,None];im=mixc(im,np.repeat((im.mean(-1)*.7+.14)[...,None],3,-1)*col(255,236,205),.5*wr);im*=1-.6*st[...,None]
save('rug',im,.12*pn+.1*kn-.3*wr,np.full((S,S),.97,np.float32),1.,small=512)
