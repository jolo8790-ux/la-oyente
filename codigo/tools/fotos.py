# "Fotos" antiguas: escenas propias esculpidas e iluminadas, envejecidas como placa de 1890
import numpy as np, cv2
rng=np.random.default_rng(21);W,H=384,576
def seg(P,a,b,ra,rb):
    a=np.array(a,np.float32);b=np.array(b,np.float32);d=b-a;t=np.clip(((P-a)@d)/(d@d),0,1);return np.linalg.norm(P-a-t[:,None]*d,axis=1)-(ra+(rb-ra)*t)
def ell(P,c,r):
    r=np.array(r,np.float32);q=(P-np.array(c,np.float32))/r;k=np.linalg.norm(q,axis=1);return (k-1)*r.min()*np.clip(k,.6,1.5)
def smin(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b+(a-b)*h-k*h*(1-h)
def smax(a,b,k):return -smin(-a,-b,k)
def U(*L):
    d=L[0][0];m=np.full(len(d),L[0][1],np.float32)
    for a,b in L[1:]:c=a<d;d=np.where(c,a,d);m=np.where(c,b,m)
    return d,m
def head(P,c,s,kind='f',yaw=0,detail=1):
    q=(P-np.array(c,np.float32))/s;cy,sy=np.cos(yaw),np.sin(yaw);q=np.stack([q[:,0]*cy-q[:,2]*sy,q[:,1],q[:,0]*sy+q[:,2]*cy],1);X=q.copy();X[:,0]=np.abs(X[:,0])
    d=ell(q,(0,.03,-.01),(.077,.1,.095));d=smin(d,ell(q,(0,-.045,.028),(.055,.068,.058)),.04);d=smin(d,ell(q,(0,-.098,.045),(.024,.018,.022)),.025);d=smin(d,ell(X,(.042,-.022,.058),(.022,.016,.02)),.025);d=smin(d,ell(X,(.03,.034,.077),(.026,.008,.012)),.018)
    d=smax(d,-ell(X,(.031,.012,.098),(.018,.012,.019)),.014);d=smin(d,ell(X,(.031,.011,.072),(.0155,.0115,.0125)),.004)
    d=smin(d,seg(q,(0,.02,.088),(0,-.03,.109),.0065,.0105),.012);d=smin(d,ell(X,(.0105,-.034,.098),(.008,.0065,.01)),.007);d=smin(d,ell(q,(0,-.0585,.086),(.023,.0052,.011)),.006);d=smin(d,ell(q,(0,-.0685,.085),(.019,.0065,.01)),.005);d=smax(d,-ell(q,(0,-.0632,.1),(.021,.0014,.012)),.003)
    d=smin(d,ell(X,(.079,-.005,-.005),(.01,.027,.016)),.008);d=smin(d,seg(q,(0,-.07,-.01),(0,-.2,-.03),.043,.05),.03);return d*s
def photo(sdf,cam,look,fov,light,bg,alb,fogk=.0,exp=1.):
    cam=np.array(cam,np.float32);f=np.array(look,np.float32)-cam;f/=np.linalg.norm(f);r=np.cross(f,[0,1,0]);r/=np.linalg.norm(r);u=np.cross(r,f);x,y=np.meshgrid((np.arange(W)+.5)/W*2-1,1-(np.arange(H)+.5)/H*2);t=np.tan(fov/2);D=(f+x[...,None]*t*W/H*r+y[...,None]*t*u).reshape(-1,3).astype(np.float32);D/=np.linalg.norm(D,axis=1,keepdims=True)
    T=np.full(len(D),.3,np.float32);M=np.zeros(len(D),np.float32);act=np.arange(len(D));hit=np.zeros(len(D),bool)
    for i in range(110):
        d,m=sdf(cam+D[act]*T[act,None]);T[act]+=d*.8;h=d<.0007*T[act];hit[act[h]]=1;M[act[h]]=m[h];act=act[~h&(T[act]<14)]
        if len(act)<40:break
    P=cam+D*T[:,None];I=np.where(hit)[0];p=P[I];e=.0012;n=np.stack([sdf(p+np.eye(3,dtype=np.float32)[k]*e)[0]-sdf(p-np.eye(3,dtype=np.float32)[k]*e)[0] for k in range(3)],1);n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9
    L=np.array(light,np.float32);l=L-p;dl=np.linalg.norm(l,axis=1,keepdims=True);l/=dl;sh=np.ones(len(p),np.float32);s=np.full(len(p),.03,np.float32)
    for i in range(34):d,_=sdf(p+n*.006+l*s[:,None]);sh=np.minimum(sh,np.clip(7*d/s,0,1));s+=np.clip(d,.015,.25)
    ao=np.zeros(len(p),np.float32)
    for k in(.02,.05,.11,.24):ao+=np.clip(sdf(p+n*k)[0]/k,0,1)/4
    dif=np.clip((n*l).sum(1),0,1)*sh;hv=l-D[I];hv/=np.linalg.norm(hv,axis=1,keepdims=True);sp=np.clip((n*hv).sum(1),0,1)**22*sh;a=alb(p,M[I]);c=a*(dif*1.15+.22*ao*(.6+.4*n[:,1]))*(.35+.65*ao)+.05*sp
    im=bg(x,y).reshape(-1).astype(np.float32);im[I]=c;im=im*np.exp(-fogk*T)+(1-np.exp(-fogk*np.minimum(T,14)))*.45;return (im*exp).reshape(H,W),M.reshape(H,W)*hit.reshape(H,W)
nz=lambda s,S=(H,W):cv2.resize(cv2.GaussianBlur(rng.standard_normal((S[0],S[1])).astype(np.float32),(0,0),s),(W,H))
def old(im,seedk,blurFaces=None,dark=1.):
    im=im.astype(np.float32)
    g=cv2.GaussianBlur(im,(0,0),.9);g=g*.8+.2*cv2.GaussianBlur(im,(0,0),9)
    for(cx,cy,r,a,l)in blurFaces or []:
        k=np.zeros((l*2+1,l*2+1),np.float32);cv2.ellipse(k,(l,l),(l,max(1,l//4)),a,200,340,1,1);k/=k.sum();b=cv2.filter2D(g,-1,k)*.65+.35*np.roll(g,l//2,1);yy,xx=np.mgrid[0:H,0:W];w=np.clip(1.35-np.hypot((xx-cx)/r,(yy-cy)/(r*1.25)),0,1)[...];g=g*(1-w)+b*w
    n=lambda s:(lambda q:(q-q.mean())/q.std())(nz(s))
    g=.10+.80*np.clip(g*dark,0,1.1)**.85;yy,xx=np.mgrid[-1:1:H*1j,-1:1:W*1j];v=np.clip(1.28-.62*(xx**2+yy**2*.95),0,1);g=g*v
    g+=.018*n(.7)+.02*n(1.6)+.03*n(40);fade=np.clip(.9*np.maximum(np.abs(xx)**7,np.abs(yy)**9)+.12*n(30)*np.maximum(np.abs(xx)**3,np.abs(yy)**3),0,1);g=g*(1-fade*.55)+.5*fade*.55
    fx=np.zeros((H,W),np.float32)
    for k in range(60):cv2.circle(fx,(int(rng.integers(W)),int(rng.integers(H))),int(rng.integers(1,5)),float(rng.uniform(.1,.6)),-1,cv2.LINE_AA)
    sc=np.zeros((H,W),np.float32)
    for k in range(26):
        p=np.array([rng.uniform(0,W),rng.uniform(0,H)]);a=rng.normal(1.57,.5);q=p+np.array([np.cos(a),np.sin(a)])*rng.uniform(20,230);cv2.line(sc,tuple(np.int32(p)),tuple(np.int32(q)),float(rng.uniform(.15,.7)),1,cv2.LINE_AA)
    cr=np.zeros((H,W),np.float32);p=np.array([rng.choice([0.,W]),rng.uniform(.1,.9)*H]);a=0 if p[0]<1 else np.pi
    for k in range(44):a+=rng.normal(0,.22);q=p+np.array([np.cos(a),np.sin(a)])*9;cv2.line(cr,tuple(np.int32(p)),tuple(np.int32(q)),1.,2,cv2.LINE_AA);p=q
    g=g+.25*sc-.3*cr*.6+.2*np.roll(cr,2,0);st=1/(1+np.exp(-(n(26)-1.25)*9));ring=np.exp(-((n(26)-1.2)/.07)**2)
    g=np.clip(g,0,1)[...,None];A=np.array([.045,.033,.024]);B=np.array([.40,.32,.22]);C=np.array([.83,.75,.60]);c=np.where(g<.5,A+(B-A)*g*2,B+(C-B)*(g*2-1));c=c*(1-.42*cv2.GaussianBlur(fx,(0,0),.8)[...,None]*np.array([.6,1,1.4]));c=c*(1-st[...,None]*np.array([.12,.22,.38]));c*=(1-.2*ring)[...,None]
    return np.clip(c,0,1)
fl=lambda P:P[:,1]
def stripes(P,f):return .5+.5*np.sin(P[:,0]*f)
# personas de época
def woman(P,x,z,s=1,seated=0):
    c=np.array([x,0,z],np.float32);q=(P-c)/s;X=q.copy();X[:,0]=np.abs(X[:,0]);yb=-.32 if seated else 0
    sk=seg(q,(0,.95+yb,0),(0,.1,.12 if seated else 0),.11,.42)+.012*np.sin(np.arctan2(q[:,0],q[:,2])*15)*np.clip(1-q[:,1],0,1);b=ell(q,(0,1.18+yb,0),(.135,.22,.10));b=smin(b,ell(q,(0,1.3+yb,0),(.18,.09,.09)),.05);ar=smin(seg(X,(.19,1.34+yb,0),(.25,1.08+yb,.03),.062,.042),seg(X,(.25,1.08+yb,.03),(.07,.92+yb,.2),.042,.032),.03);d=smin(smin(sk,b,.06),ar,.02);h=ell(X,(.035,.915+yb,.225),(.04,.022,.03));return d*s,h*s,head(q,(0,1.56+yb,.01),1.02)*s,np.minimum(ell(q,(0,1.605+yb,-.018),(.088,.1,.1)),ell(q,(0,1.68+yb,-.075),(.05,.045,.05)))*s,q,yb
def man(P,x,z,s=1):
    q=(P-np.array([x,0,z],np.float32))/s;X=q.copy();X[:,0]=np.abs(X[:,0]);b=smin(ell(q,(0,1.28,0),(.2,.27,.125)),ell(q,(0,1.45,0),(.235,.09,.1)),.06);c=seg(q,(0,1.15,0),(0,.62,0),.16,.21);l=seg(X,(.09,.8,0),(.1,.05,.0),.085,.065);a=smin(seg(X,(.245,1.47,0),(.285,1.17,0),.066,.05),seg(X,(.285,1.17,0),(.27,.9,.06),.05,.036),.03);d=smin(smin(b,c,.05),np.minimum(l,a),.02);return d*s,ell(X,(.27,.85,.075),(.03,.05,.025))*s,head(q,(0,1.72,.01),1.06)*s,ell(q,(0,1.775,-.015),(.085,.085,.1))*s,q
def child(P,x,z,s):d=woman(P,x,z,s);return d
def alb(p,m):
    a=np.full(len(p),.25,np.float32)
    for k,v in{1:.30,2:.045,3:.66,4:.06,5:.62,6:.10,7:.36,8:.02,9:.8,10:.18}.items():a[m==k]=v
    t=m==1;a[t]*=.75+.25*np.sin(p[t,0]*9)*np.sin(p[t,2]*9);return a
bgS=lambda x,y:.16+.10*np.exp(-((x*.8)**2+(y-.15)**2)*1.2)
def famil(v):
    def f(P):
        w=woman(P,-.17,.1,1,1);m=man(P,.3,-.28);c1=woman(P,-.68,.08,.70);L=[(fl(P),1),(P[:,2]+1.1,7),(w[0],2),(w[1],3),(w[2],3),(w[3],4),(m[0],2),(m[1],3),(m[2],3),(m[3],4)]
        if v==0:L+=[(c1[0],5),(c1[1],3),(c1[2],3),(c1[3],4)]
        c2=man(P,.72,.16,.62);L+=[(c2[0],6),(c2[1],3),(c2[2],3),(c2[3],4)]
        col=np.maximum(ell(P,(-.17,1.03,.1),(.11,.05,.09)),-9);L+=[(col,9)];q=m[4];L+=[(np.maximum(ell(q,(0,1.5,.07),(.045,.1,.05)),-9),9)]
        return U(*L)
    im,_=photo(f,(0,1.18,3.35),(0,.98,0),.72,(-1.9,2.7,2.6),bgS,alb,exp=1.25);return im
def mother(v):
    def f(P):
        b=ell(P,(0,-.36,-.02),(.23,.17,.12));b=smin(b,seg(P,(0,-.3,-.02),(0,-.17,-.02),.1,.055),.05)+.002*np.sin(P[:,1]*90);hd=head(P,(0,0,0),1.12);hr=ell(P,(0,.045,-.028),(.1,.122,.122))+.0022*np.sin(P[:,0]*260+P[:,1]*60);hr=smax(hr,-ell(P,(0,-.03,.1),(.074,.1,.09)),.012);bun=ell(P,(0,.15,-.07),(.06,.05,.06))
        X=P.copy();X[:,0]=np.abs(X[:,0]);col=seg(X,(0,-.185,.035),(.06,-.172,.0),.016,.016);L=[(P[:,2]+1.4,7),(b,2),(hd,3),(hr,4),(bun,4),(col,9),(ell(P,(0,-.215,.07),(.018,.022,.012)),10)]
        if v==0:
            band=np.maximum(np.maximum(hd-.0055+.0014*np.sin(P[:,1]*420+P[:,0]*30),np.abs(P[:,1]-.014-.05*P[:,0])-.027),-.02);L.append((band,5))
        else:
            m=smax(hd,-ell(X,(.035,.013,.1),(.023,.02,.05)),.006);m=smax(m,-ell(P,(0,-.085,.1),(.022,.043,.05)),.006);L[2]=(m,3)
        return U(*L)
    im,_=photo(f,(.0,-.04,1.25),(0,-.07,0),.50,(-.75,.75,1.0),lambda x,y:.13+.13*np.exp(-((x)**2+(y-.1)**2)*1.6),alb,exp=1.2 if v==0 else 1.0);return im
def kids(v):
    def f(P):
        a=woman(P,-.2,0,.68);b=man(P,.2,.05,.64);L=[(fl(P)+.03*np.sin(P[:,0]*3+P[:,2]*2),1)]
        if v==0:L+=[(a[0],5),(a[3]-.006,4),(a[1],3)]
        L+=[(b[0],6),(b[2],3),(b[3]-.006,4)];L.append((np.minimum(seg(P,(-.05,.62,0),(.05,.6,.02),.018,.018),9),3))
        for x,z,r in((-1.5,-2.2,.16),(1.3,-1.6,.2),(-.6,-3.6,.15),(.75,-4.2,.18),(-2.4,-3.8,.2),(2.4,-3.4,.17),(.1,-6,.16),(-1.3,-6.4,.2),(1.7,-6.1,.2)):
            L.append((np.hypot(P[:,0]-x-.05*np.sin(P[:,1]*1.3+x),P[:,2]-z)-r*(1-.04*P[:,1])-.02*np.sin(P[:,1]*9+np.arctan2(P[:,2]-z,P[:,0]-x)*5),10));L.append((seg(P,(x,2.1,z),(x+.9*np.sign(x+.01),3.2,z+.2),.07,.03),10))
        if v:
            q=P-np.array([-.28,0,-.35]);X=q.copy();X[:,0]=np.abs(X[:,0]);t=smin(seg(q,(0,2.0,0),(0,.9,0),.1,.13),seg(q,(0,1.1,0),(0,.0,0),.12,.2),.1);t=smin(t,np.minimum(seg(q,(-.12,1.95,0),(-.25,1.1,.06),.035,.025),seg(q,(.12,1.95,0),(.44,1.0,.33),.035,.022)),.04);L+=[(t,8),(ell(q,(0,2.28,0),(.085,.13,.1)),4)]
        return U(*L)
    im,_=photo(f,(0,.95,3.0),(0,.85,0),.82,(1.5,4.5,-3.0),lambda x,y:.62+.1*y,alb,fogk=.075,exp=1.15);return im
def taller(v):
    def f(P):
        L=[(fl(P),1),(P[:,2]+.9,7)]
        if v==0:m=man(P,.3,0);L+=[(m[0],2),(m[1],3),(m[2],3),(m[3],4),(np.maximum(ell(m[4],(0,1.2,.1),(.15,.35,.05)),-9),5)]
        q=P-np.array([-.33,0,.1]);X=q.copy();X[:,0]=np.abs(X[:,0]);d=np.minimum(ell(q,(0,1.4,0),(.15,.2,.1)),ell(q,(0,1.08,0),(.13,.1,.09)));d=np.minimum(d,ell(q,(0,1.22,0),(.07,.06,.06)));S=lambda a,b,r,s:seg(X,a,b,r,s)
        for a in(S((.2,1.5,0),(.27,1.2,0),.045,.035),S((.28,1.14,0),(.3,.85,.05),.035,.022),S((.09,1.0,0),(.11,.6,0),.06,.045),S((.11,.5,0),(.11,.08,0),.045,.028),S((.11,.04,-.02),(.12,.03,.13),.035,.028),ell(X,(.305,.77,.06),(.018,.07,.035))):d=np.minimum(d,a)
        yaw=0 if v else -.6;cy,sy=np.cos(yaw),np.sin(yaw);h=q-np.array([0,1.78,0]);h=np.stack([h[:,0]*cy-h[:,2]*sy,h[:,1],h[:,0]*sy+h[:,2]*cy],1);hx=h.copy();hx[:,0]=np.abs(hx[:,0]);hh=smin(ell(h,(0,.02,0),(.09,.12,.1)),ell(h,(0,-.06,.03),(.06,.07,.06)),.05);hh=smax(hh,-ell(hx,(.034,.015,.1),(.021,.018,.045)),.005);L+=[(d,10),(hh,9),(seg(q,(0,1.6,0),(0,1.7,0),.035,.035),10)]
        tb=np.maximum(np.maximum(np.abs(P[:,1]-.8)-.03,np.abs(P[:,2]+.55)-.25),np.abs(P[:,0])-1.3);L.append((tb,10))
        for i in range(6):L.append((np.linalg.norm((P-np.array([-1.0+i*.36,.9,-.5]))/np.array([1,1.2,1]),axis=1)-.07,9))
        for i in range(7):L.append((seg(P,(-1.05+i*.34,2.5,-.6),(-1.05+i*.34,1.9-.1*(i%3),-.6),.02,.03),5))
        return U(*L)
    im,_=photo(f,(0,1.35,3.2),(0,1.12,0),.74,(1.6,2.6,2.2),bgS,alb,exp=1.3);return im
def game(n):
    i=cv2.imread(f'/tmp/ph_{n}.jpg',0);i=cv2.resize(i,(W,H)).astype(np.float32)/255;lo,hi=np.percentile(i,2),np.percentile(i,99.3);return np.clip((i-lo)/(hi-lo),0,1)**.62*.85
F=lambda *a:list(a)
A=[old(famil(0),0,F((150,165,34,0,9),(237,127,32,0,6),(82,236,26,0,14),(313,262,24,0,8))),old(mother(0),1),old(game('casa_a'),2),old(kids(0),3),old(taller(0),4,F((240,118,32,0,7))),old(game('cuna_a'),5),old(game('gal_a'),6),old(game('ham_a'),7)]
B=[old(famil(1),0,F((150,165,36,0,26),(237,127,34,10,26),(313,262,26,0,24)),.85),old(mother(1),1,None,.9),old(game('casa_b'),2),old(kids(1),3,None,.85),old(taller(1),4,None,.8),old(game('cuna_b'),5),old(game('gal_b'),6),old(game('ham_b'),7)]
for n,L in(('fotos',A),('fotos2',B)):cv2.imwrite(f'site/tex/{n}.jpg',(np.concatenate([cv2.resize(i.astype(np.float32),(256,384),interpolation=cv2.INTER_AREA) for i in L],1)[...,::-1]*255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,88])
cv2.imwrite('/tmp/fo.jpg',(np.concatenate([np.concatenate(A,1),np.concatenate(B,1)],0)[...,::-1]*255).astype(np.uint8))
