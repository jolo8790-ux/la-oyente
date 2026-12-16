# Escultura de "La Oyente": campo de distancias -> malla con huesos
import numpy as np, struct
from skimage.measure import marching_cubes
from scipy.ndimage import map_coordinates, gaussian_filter
rng=np.random.default_rng(7)
def seg(P,a,b,ra,rb):
    a=np.array(a,float);b=np.array(b,float);d=b-a
    t=np.clip(((P-a)@d)/(d@d),0,1)
    return np.linalg.norm(P-a-t[...,None]*d,axis=-1)-(ra+(rb-ra)*t)
def ell(P,c,r):
    r=np.array(r,float);q=(P-np.array(c))/r;k=np.linalg.norm(q,axis=-1)
    return (k-1)*r.min()*np.clip(k,.6,1.4)
def smin(a,b,k):
    h=np.clip(.5+.5*(b-a)/k,0,1);return b+(a-b)*h-k*h*(1-h)
def smax(a,b,k): return -smin(-a,-b,k)
J={'hip':(0,1.14,0),'chest':(0,1.52,.02),'head':(0,1.80,.10)}
bones=[('hips',-1,(0,1.14,0)),('chest',0,(0,1.34,0)),('head',1,(0,1.80,.08))]
for s,n in((1,'L'),(-1,'R')):
    b=len(bones)
    bones+=[('arm'+n,1,(s*.2,1.69,.02)),('fore'+n,b,(s*.37,1.2,-.02)),('hand'+n,b+1,(s*.45,.74,.05))]
for s,n in((1,'L'),(-1,'R')):
    b=len(bones)
    bones+=[('leg'+n,0,(s*.095,1.1,0)),('shin'+n,b,(s*.125,.6,.05)),('foot'+n,b+1,(s*.13,.1,-.02))]
bones+=[('jaw',2,(0,1.93,.11))]
def body(P):
    d=ell(P,(0,1.13,0),(.125,.1,.085))
    d=smin(d,seg(P,(0,1.15,-.01),(0,1.36,-.015),.06,.066),.06)           # cintura
    rib=ell(P,(0,1.52,.0),(.165,.2,.115))
    y=P[...,1]; rib=rib+.007*np.sin((y+.25*np.abs(P[...,0]))*2*np.pi/.052)*np.clip((.2-np.abs(y-1.5))/.1,0,1)
    d=smin(d,rib,.05)
    d=smin(d,seg(P,(0,1.68,0),(0,1.84,.07),.05,.04),.05)
    X=P.copy();X[...,0]=np.abs(X[...,0])
    d=smin(d,seg(X,(.02,1.69,.06),(.19,1.71,.02),.018,.03),.03)           # claviculas
    d=smin(d,ell(X,(.1,1.6,-.085),(.065,.09,.022)),.03)                   # omoplatos
    for i in range(11):                                                  # vertebras
        yy=1.18+i*.058; d=smin(d,ell(P,(0,yy,-.068-.045*np.sin(i/10*3.1)),(.014,.018,.02)),.018)
    d=smin(d,seg(X,(.2,1.69,.02),(.37,1.2,-.02),.042,.027),.04)
    d=smin(d,ell(X,(.37,1.2,-.025),(.034,.042,.034)),.03)
    d=smin(d,seg(X,(.37,1.2,-.02),(.45,.74,.05),.032,.02),.025)
    d=smin(d,ell(X,(.456,.69,.055),(.022,.055,.042)),.03)
    for i,z in enumerate((.018,.044,.07,.094)):
        k=(.455+.004*i,.65,z); m=(.475,.54,z*1.35-.01); e=(.455,.42+.02*abs(i-1.5),z*1.5-.005)
        d=smin(d,seg(X,k,m,.0115,.0095),.012); d=smin(d,seg(X,m,e,.0105,.004),.008)
    d=smin(d,seg(X,(.44,.71,.08),(.40,.60,.13),.012,.005),.015)
    d=smin(d,seg(X,(.095,1.1,0),(.125,.6,.05),.062,.036),.05)
    d=smin(d,ell(X,(.125,.6,.058),(.042,.052,.042)),.03)
    d=smin(d,seg(X,(.125,.6,.045),(.13,.1,-.02),.04,.023),.03)
    d=smin(d,ell(X,(.126,.43,-.005),(.03,.1,.032)),.05)
    d=smin(d,seg(X,(.13,.05,-.04),(.14,.03,.13),.032,.022),.03)
    for i in range(4): d=smin(d,seg(X,(.115+.016*i,.025,.12),(.112+.021*i,.015,.2-.012*i),.011,.006),.01)
    Q=P*np.array([1,2.6,1]);w=np.sin(Q[...,0]*95+3*np.sin(Q[...,1]*23))*np.sin(Q[...,1]*88+2.5*np.sin(Q[...,2]*41+Q[...,0]*30));d=d+.0016*w
    return d
def head(P):
    X=P.copy();X[...,0]=np.abs(X[...,0])
    d=ell(P,(0,2.045,.095),(.094,.125,.118))
    d=smin(d,ell(P,(0,1.93,.15),(.062,.115,.07)),.05)                     # cara larga
    d=smin(d,ell(X,(.058,1.985,.165),(.026,.016,.03)),.025)               # pomulos
    d=smin(d,ell(X,(.04,2.055,.19),(.035,.013,.02)),.025)                 # ceja
    d=smin(d,seg(P,(0,1.79,.07),(0,1.92,.09),.04,.05),.05)
    d=smax(d,-ell(X,(.04,2.02,.222),(.027,.023,.03)),.018)                # cuencas
    d=smin(d,ell(X,(.04,2.018,.186),(.02,.017,.012)),.01)
    d=smin(d,seg(P,(0,2.02,.205),(0,1.975,.225),.008,.011),.015)
    d=smax(d,-ell(X,(.07,1.91,.17),(.02,.05,.04)),.03)                    # mejillas hundidas
    d=smax(d,-ell(P,(0,1.905,.215),(.047,.04,.085)),.008)                 # boca
    # orejas enormes
    e=ell(X,(.108,2.02,.05),(.034,.078,.024)); e=smax(e,-ell(X,(.113,2.024,.07),(.023,.06,.024)),.008)
    d=smin(d,e,.015)
    for i in range(9):                                                   # dientes
        a=(i-4)/4; x=.04*a; z=.213-.028*a*a; l=.02+.011*rng.random()
        d=np.minimum(d,seg(P,(x,1.942-.006*a*a,z),(x*.95,1.942-l,z+.002),.0052,.0015))
        d=np.minimum(d,seg(P,(x*.9,1.868+.006*a*a,z-.004),(x*.9,1.868+l*.9,z-.002),.005,.0015))
    w=np.sin(P[...,1]*330+5*np.sin(P[...,0]*38)+3*np.sin(P[...,2]*50))*np.clip((P[...,1]-2.045)/.03,0,1)*np.clip((.2-np.abs(P[...,1]-2.06))/.1,0,1);d=d+.0011*w
    return d
def mesh(f,lo,hi,h):
    ax=[np.arange(l,u,h,dtype=np.float32) for l,u in zip(lo,hi)]
    G=np.stack(np.meshgrid(*ax,indexing='ij'),-1)
    D=np.concatenate([f(G[i:i+20]) for i in range(0,len(G),20)]).astype(np.float32)
    v,fc,n,_=marching_cubes(D,0)
    g=np.stack(np.gradient(D),-1);N=np.stack([map_coordinates(g[...,k],v.T,order=1) for k in range(3)],1)
    N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
    ao=np.zeros(len(v))
    for s in(.012,.03,.06): ao+=np.clip(map_coordinates(D,(v+N*s/h).T,order=1,mode='nearest')/s,0,1)/3
    no=gaussian_filter(rng.random(D.shape),.028/h);no=(no-no.mean())/no.std(); nv=map_coordinates(no,v.T,order=1)
    nf=gaussian_filter(rng.random(D.shape),.011/h);nf=(nf-nf.mean())/nf.std(); nw=map_coordinates(nf,v.T,order=1)
    return v*h+np.array(lo),fc[:,::-1],N,ao,nv,nw
def col(V,ao,nv,nw,hd):
    base=np.array([.43,.42,.39]);c=np.repeat(base[None],len(V),0)
    vein=np.exp(-(nv/.16)**2); c=c*(1-.28*vein[:,None]*np.array([.6,1,.75]))
    c*=(1+.13*nw[:,None]);pa=1/(1+np.exp(-(nv-.5)*5));c=c*(1-pa[:,None]*np.array([.45,.5,.42])); c*=(.16+.84*ao[:,None]**1.3)
    ext=np.clip((.75-V[:,1])/.4,0,1)*(np.abs(V[:,0])>.3)+np.clip((.16-V[:,1])/.2,0,1); c*=(1-.75*np.clip(ext,0,1))[:,None]
    if hd:
        X=np.abs(V[:,0]);m=((V[:,0]/.05)**2+((V[:,1]-1.905)/.044)**2<1)&(V[:,2]>.1)
        t=m&(V[:,2]>.178)&(ao>.35)
        c[m]=c[m]*np.array([.28,.05,.05]); c[t]=np.array([.5,.43,.27])*(.5+.5*ao[t,None])
        s=((X-.04)/.034)**2+((V[:,1]-2.02)/.03)**2; c*=(1-.72*np.exp(-s*1.1)*(V[:,2]>.12))[:,None]
        st=(np.abs(V[:,1]-2.02-.0)<.0035)&(X>.016)&(X<.064)&(V[:,2]>.14); c[st]*=.25
        st=(np.abs(((X-.018)%.011)-.0055)<.0018)&(np.abs(V[:,1]-2.02)<.012)&(X>.016)&(X<.064)&(V[:,2]>.14); c[st]*=.2
        dr=(np.abs(X-.04-.004*np.sin(V[:,1]*90))<.006)&(V[:,1]<2.01)&(V[:,1]>1.93)&(V[:,2]>.15); c[dr]*=np.array([.45,.22,.2])
    return np.clip(c,0,1)
S=[((0,1.08,0),(0,1.2,0)),((0,1.36,0),(0,1.74,0)),((0,1.84,.08),(0,2.1,.1))]
B={b[0]:i for i,b in enumerate(bones)}
def weights(V):
    d=np.full((len(V),len(bones)),9.)
    d[:,0]=seg(V,(0,1.1,0),(0,1.24,0),.1,.07);d[:,1]=seg(V,(0,1.4,0),(0,1.72,0),.15,.13);d[:,2]=seg(V,(0,1.84,.08),(0,2.0,.1),.04,.05)
    for s,n in((1,'L'),(-1,'R')):
        sd=np.where(V[:,0]*s>0,0,9)
        for nm,a,b in(('arm',(.22,1.67,.02),(.37,1.2,-.02)),('fore',(.37,1.2,-.02),(.45,.74,.05)),('hand',(.45,.74,.05),(.46,.42,.06)),('leg',(.1,1.06,0),(.125,.6,.05)),('shin',(.125,.6,.05),(.13,.1,-.02)),('foot',(.13,.06,-.04),(.14,.03,.2))):
            d[:,B[nm+n]]=seg(V,(s*a[0],a[1],a[2]),(s*b[0],b[1],b[2]),.04,.03)+sd
    d=np.maximum(d,0)+.012; w=d**-4.
    i=np.argsort(-w,1)[:,:2]; a=np.take_along_axis(w,i,1); return i,a[:,0]/a.sum(1)
V1,F1,N1,a1,n1,m1=mesh(body,(-.56,-.02,-.2),(.56,1.86,.28),.0115)
V2,F2,N2,a2,n2,m2=mesh(head,(-.21,1.78,-.06),(.21,2.21,.27),.0052)
C=np.concatenate([col(V1,a1,n1,m1,0),col(V2,a2,n2,m2,1)])
I1,W1=weights(V1)
jw=np.clip((1.905-V2[:,1])/.012,0,1)*np.clip((V2[:,2]-.10)/.05,0,1)
I2=np.tile([B['jaw'],2],(len(V2),1));W2=jw
V=np.concatenate([V1,V2]);N=np.concatenate([N1,N2]);F=np.concatenate([F1,F2+len(V1)]);I=np.concatenate([I1,I2]);W=np.concatenate([W1,W2])
a,b,c=V[F[:,0]],V[F[:,1]],V[F[:,2]]; fl=(np.cross(b-a,c-a)*N[F[:,0]]).sum(1).mean()
if fl<0:F=F[:,::-1]
assert len(V)<65536,len(V)
o=struct.pack('<II',len(V),len(F))+(V/2.5*32767).astype('<i2').tobytes()+F.astype('<u2').tobytes()+np.clip(N*127,-127,127).astype('i1').tobytes()+(C*255).astype('u1').tobytes()+I.astype('u1').tobytes()+(W*255).astype('u1').tobytes()
open('src/creature.bin','wb').write(o)
import json;json.dump(bones,open('src/bones.json','w'))
print(len(V),len(F),len(o)/1e3,'KB')
