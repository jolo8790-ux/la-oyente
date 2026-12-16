# reflejo del jugador sin cámara: impermeable mojado con capucha, cara en sombra, linterna en la mano
src=open('tools/creature.py').read();exec(src[:src.index("V1,F1,N1,a1")])
F=open('tools/fotos.py').read();g={};exec("import numpy as np\n"+F[F.index("def seg("):F.index("def photo(")],g)
s,e,m,mx=g['seg'],g['ell'],g['smin'],g['smax']
def wrap(f):return lambda P:f(P.reshape(-1,3).astype(np.float32)).reshape(P.shape[:-1])
from scipy.ndimage import map_coordinates as mc,gaussian_filter as gf
_r=np.random.default_rng(12)
def vol(sg):
    v=gf(_r.standard_normal((72,72,72)),sg,mode='wrap');return (v/v.std()).astype(np.float32)
VA,VB,VC=vol((3.2,1.6,3.2)),vol((1.5,2.6,1.5)),vol((1.2,1.2,1.2))
def samp(V,P,f):return mc(V,(P*np.array(f)).T%72,order=1,mode='wrap')
def folds(P,a=1.):
    # arrugas grandes de tela gruesa: crestas irregulares, más marcadas en codos y cintura
    x,y,z=P.T;n=samp(VA,P+np.array([1.3,2.1,.7]),(52,60,52));k=samp(VB,P+np.array([.3,1.1,2.7]),(70,46,70));w=.55+.6*np.exp(-((y-1.14)/.1)**2)+.35*np.exp(-((y-.86)/.09)**2)
    return a*(-.0105*np.clip(1-np.abs(n)*1.5,0,1)*w+.0045*k+.0016*samp(VC,P,(150,150,150)))
def body(P):
    X=P.copy();X[:,0]=np.abs(X[:,0])
    t=m(e(P,(0,1.18,-.005),(.205,.32,.14)),e(P,(0,1.385,-.01),(.235,.095,.108)),.07);t=m(t,s(P,(0,1.05,0),(0,.62,0),.175,.235),.07);t=mx(t,.6-P[:,1],.012)
    q=s(P,(.232,1.40,-.01),(.30,1.12,-.04),.078,.064);q=m(q,s(P,(.30,1.12,-.04),(.27,.86,.06),.064,.056),.025)
    r=s(P,(-.232,1.40,-.01),(-.315,1.17,.03),.078,.068);r=m(r,s(P,(-.315,1.17,.03),(-.185,1.335,.25),.066,.052),.03)
    t=m(t,np.minimum(q,r),.028)+folds(P)
    fr=np.abs(P[:,0]-.012-.006*np.sin(P[:,1]*14));t=np.where((P[:,2]>.05)&(P[:,1]<1.42)&(P[:,1]>.6),t-.007*np.clip(1-fr/.026,0,1)**.5,t)
    for y in(1.33,1.2,1.07,.94,.81):t=np.minimum(t,e(P,(.012,y,.138+.022*np.sin((y-.7)*3.2)),(.012,.012,.008)))
    for sx in(-1,1):t=m(t,np.maximum(e(P,(sx*.125,.93,.15),(.07,.012,.028)),-9),.008)
    # capucha abierta
    c=e(P,(0,1.625,-.022),(.138,.172,.152));c=m(c,e(P,(0,1.47,-.01),(.165,.075,.125)),.06);c=m(c,e(P,(0,1.735,-.08),(.06,.06,.07)),.05)+folds(P,.6);inn=e(P,(0,1.605,.075),(.094,.133,.21));h=mx(c,-inn,.014);t=m(t,h,.02)
    for sx in(-1,1):t=np.minimum(t,s(P,(sx*.045,1.475,.118),(sx*.055+.008*sx,1.33,.15),.0035,.0035))
    l=s(X,(.1,.72,0),(.108,.12,.0),.095,.075)+folds(P,1.2);t=np.minimum(t,l);t=np.minimum(t,m(s(X,(.108,.2,0),(.11,.06,0),.068,.062),s(X,(.11,.045,.0),(.12,.04,.16),.05,.045),.03));return t
def hand(P,c,f):
    q=P-np.array(c,np.float32);d=e(q,(0,0,0),(.034,.04,.03))
    for i in range(4):d=m(d,s(q,(-.026,-.024+i*.018,.012),(.018,-.026+i*.018,.036),.0115,.010),.006)
    return m(d,s(q,(.02,.018,-.01),(.004,.036,.03),.012,.009),.008)
def extra(P):
    hd=g['head'](P,(0,1.615,-.005),1.02);hr=hd-.006+.003*np.sin(P[:,0]*170+P[:,1]*50);hr=mx(hr,-e(P,(0,1.575,.08),(.07,.085,.08)),.008)
    h1=hand(P,(-.175,1.352,.272),1);q=P.copy();q[:,0]*=-1;h2=m(e(P,(.262,.80,.075),(.03,.052,.03)),e(P,(.258,.745,.085),(.024,.04,.024)),.02)
    t=np.maximum(np.hypot(P[:,0]+.168,P[:,1]-1.36)-np.where(P[:,2]>.365,.036,.0215),np.abs(P[:,2]-.315)-.105);return hd*0+9,hr*0+9,np.minimum(h1,h2),t
fE=lambda P:np.minimum.reduce(extra(P))
V1,F1,N1,a1,n1,m1=mesh(wrap(body),(-.44,.0,-.27),(.44,1.83,.35),.0102)
V2,F2,N2,a2,n2,m2=mesh(wrap(fE),(-.28,.68,-.14),(.32,1.77,.44),.0072)
wet=np.clip(.9+.12*n1,.7,1.2);c1=np.array([.036,.038,.032])*wet[:,None]*(1+.08*m1[:,None])*(.10+.90*a1[:,None]**1.4)
bt=np.zeros(len(V1),bool)
for y in(1.33,1.2,1.07,.94,.81):bt|=(np.hypot(V1[:,0]-.012,V1[:,1]-y)<.0125)&(V1[:,2]>.1)
ins=(np.linalg.norm((V1-np.array([0,1.605,.075]))/np.array([.1,.139,.217]),axis=1)<1.03)&(V1[:,2]<.135);c1[ins]*=.03
c1[bt]=[.16,.13,.08];c1[V1[:,1]<.56]*=np.array([.6,.6,.75]);c1[V1[:,1]<.1]*=.4
k=np.argmin(np.stack(extra(V2.astype(np.float32))),0);c2=np.array([[.30,.205,.155],[.02,.016,.013],[.33,.23,.175],[.045,.045,.05]])[k]*(.12+.88*a2[:,None]**1.3)*(1+.05*m2[:,None])
dp=np.clip((V2[:,2]-.02)/.1,0,1)[:,None];fa=k<2;c2[fa]*=(.004+.10*dp[fa]*np.clip((1.555-V2[fa,1])/.05,0,1)[:,None])
def o(n,V,F,N,C):
    a,b,c=V[F[:,0]],V[F[:,1]],V[F[:,2]]
    if (np.cross(b-a,c-a)*N[F[:,0]]).sum(1).mean()<0:F=F[:,::-1]
    assert len(V)<65536,(n,len(V));open(f'src/{n}.bin','wb').write(struct.pack('<II',len(V),len(F))+(V/2.5*32767).astype('<i2').tobytes()+F.astype('<u2').tobytes()+np.clip(N*127,-127,127).astype('i1').tobytes()+(np.clip(C,0,1)*255).astype('u1').tobytes());print(n,len(V))
o('jcuerpo',V1,F1,N1,c1);o('jcabeza',V2,F2,N2,c2)
