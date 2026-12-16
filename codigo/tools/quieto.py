# "El Quieto": maniquí articulado con cara de porcelana
import re
src=open('tools/creature.py').read();exec(src[:src.index("V1,F1,N1,a1")])
def body2(P):
    X=P.copy();X[...,0]=np.abs(X[...,0]);m=np.minimum
    d=smin(ell(P,(0,1.12,0),(.135,.09,.095)),ell(X,(.085,1.08,0),(.07,.075,.08)),.03)
    d=m(d,ell(P,(0,1.235,0),(.075,.06,.065)))
    c=smin(ell(P,(0,1.4,0),(.12,.13,.085)),ell(P,(0,1.57,.0),(.175,.14,.1)),.06); d=m(d,c)
    d=m(d,np.linalg.norm(X-np.array([.205,1.67,.01]),axis=-1)-.05)
    d=m(d,seg(X,(.235,1.6,.01),(.35,1.25,-.015),.043,.03)); d=m(d,np.linalg.norm(X-np.array([.37,1.2,-.02]),axis=-1)-.034)
    d=m(d,seg(X,(.385,1.15,-.01),(.44,.8,.04),.034,.02)); d=m(d,np.linalg.norm(X-np.array([.45,.755,.05]),axis=-1)-.022)
    d=m(d,ell(X,(.456,.695,.055),(.017,.046,.04)))
    for i,z in enumerate((.02,.044,.068,.09)):
        d=m(d,seg(X,(.455,.65,z),(.47,.555,z*1.3-.008),.0105,.009)); d=m(d,seg(X,(.47,.545,z*1.3-.008),(.452,.42+.018*abs(i-1.5),z*1.45-.005),.0095,.004))
    d=m(d,seg(X,(.445,.7,.085),(.41,.6,.125),.011,.006))
    d=m(d,seg(X,(.098,1.02,0),(.12,.67,.04),.064,.042)); d=m(d,np.linalg.norm(X-np.array([.125,.605,.05]),axis=-1)-.044)
    d=m(d,seg(X,(.127,.54,.035),(.13,.17,-.015),.044,.026)); d=m(d,np.linalg.norm(X-np.array([.13,.11,-.015]),axis=-1)-.03)
    d=m(d,smin(seg(X,(.13,.045,-.05),(.14,.035,.14),.036,.026),ell(X,(.14,.03,.16),(.036,.022,.045)),.02))
    d=m(d,seg(P,(0,1.68,.01),(0,1.82,.06),.036,.032)); d=m(d,np.linalg.norm(P-np.array([0,1.835,.07]),axis=-1)-.043)
    return d
def head2(P):
    X=P.copy();X[...,0]=np.abs(X[...,0])
    d=ell(P,(0,2.03,.085),(.1,.128,.118)); d=smin(d,ell(P,(0,1.935,.13),(.072,.085,.075)),.06)
    d=smin(d,ell(X,(.052,1.975,.175),(.032,.026,.028)),.03); d=smin(d,seg(P,(0,2.04,.195),(0,1.975,.222),.008,.012),.02)
    d=smin(d,ell(X,(.04,2.062,.19),(.034,.008,.014)),.02)
    d=smax(d,-ell(X,(.041,2.025,.2),(.024,.02,.05)),.005)
    d=smin(d,ell(P,(0,1.918,.196),(.03,.007,.012)),.012)
    # trozo de porcelana roto en la frente
    d=smax(d,-ell(P,(-.06,2.115,.15),(.045,.04,.05)),.003)
    sh=np.abs(d+.004)-.004; hollow=smax(sh,-(P[...,2]-.05),.01); return np.where(P[...,2]>.06,hollow,d)
def crk(V):
    q=np.zeros(len(V))
    r=np.random.default_rng(4)
    for _ in range(9):
        a=np.array([-.06,2.1,.17]);ang=r.uniform(-2.6,.6)
        for k in range(9):
            b=a+np.array([np.cos(ang)*.02,np.sin(ang)*.02,0]);ang+=r.uniform(-.6,.6)
            p=V[:,:2];ab=(b-a)[:2];t=np.clip(((p-a[:2])@ab)/(ab@ab),0,1);e=np.linalg.norm(p-a[:2]-t[:,None]*ab,axis=1);q=np.maximum(q,(e<.0022*(1-k/12))*(V[:,2]>.06));a=b
    return q
V1,F1,N1,a1,n1,m1=mesh(body2,(-.56,-.02,-.2),(.56,1.9,.28),.0138)
V2,F2,N2,a2,n2,m2=mesh(head2,(-.16,1.83,-.06),(.16,2.2,.26),.0035)
g=.5+.5*np.sin(V1[:,1]*150+6*n1+9*V1[:,0]);c1=np.array([.34,.21,.12])*(.7+.3*g+.1*m1)[:,None]*(.14+.86*a1[:,None]**1.4)
c2=np.array([.74,.70,.62])*(.10+.90*a2[:,None]**1.2)*(1+.05*m2[:,None]);c2*=(1-.3*np.clip(n2-.4,0,1))[:,None]
X=np.abs(V2[:,0]);fr=V2[:,2]>.1
ck=np.exp(-((X-.058)**2+(V2[:,1]-1.968)**2)/.0005)*fr;c2=c2*(1-ck[:,None]*np.array([.12,.42,.38]))
sm=1.912+.95*np.clip(X-.02,0,1)**1.15; l=(np.abs(V2[:,1]-sm)<.0045*(1-X/.1))&(X<.075)&fr;c2[l]=[.22,.015,.02]
br=(np.abs(V2[:,1]-2.078+.25*np.abs(X-.04))<.003)&(X>.016)&(X<.066)&fr;c2[br]*=.12
st=((X-.041)**2/.030**2+(V2[:,1]-2.025)**2/.026**2<1)&fr;c2[st]*=.06
tr=(np.abs(X-.041)<.0035)&(V2[:,1]<2.005)&(V2[:,1]>1.93)&fr;c2[tr]*=.25
c2[crk(V2)>0]*=.1
I1,W1=weights(V1);I2=np.tile([2,2],(len(V2),1));W2=np.ones(len(V2))
# las piezas rígidas no se doblan: cada una sigue a un solo hueso
W1=np.where(W1>.5,1.,0.)
V=np.concatenate([V1,V2]);N=np.concatenate([N1,N2]);F=np.concatenate([F1,F2+len(V1)]);C=np.clip(np.concatenate([c1,c2]),0,1);I=np.concatenate([I1,I2]);W=np.concatenate([W1,W2])
a,b,c=V[F[:,0]],V[F[:,1]],V[F[:,2]]
if (np.cross(b-a,c-a)*N[F[:,0]]).sum(1).mean()<0:F=F[:,::-1]
assert len(V)<65536,len(V)
o=struct.pack('<II',len(V),len(F))+(V/2.5*32767).astype('<i2').tobytes()+F.astype('<u2').tobytes()+np.clip(N*127,-127,127).astype('i1').tobytes()+(C*255).astype('u1').tobytes()+I.astype('u1').tobytes()+(W*255).astype('u1').tobytes()
open('src/quieto.bin','wb').write(o);print(len(V),len(F),len(o)//1000,'KB')
