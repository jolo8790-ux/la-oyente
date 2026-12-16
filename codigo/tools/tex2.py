src=open('tools/tex.py').read();exec(src[:src.index("S=1024;u,v=")])
import cairocffi as ca
S=512
# corteza
jit=np.stack([noise(S,3,40),noise(S,3,40)],-1)*np.array([5,16]);g=np.stack(np.meshgrid(np.arange(S),np.arange(S)),-1).astype(np.float32)
def vorA(n,ay):
    p=rng.random((n,2))*S;q=np.concatenate([p+np.array([i,j])*S for i in(-1,0,1)for j in(-1,0,1)])*np.array([1,ay]);d,i=cKDTree(q).query(((g+jit).reshape(-1,2))*np.array([1,ay]),k=2);return (d[:,1]-d[:,0]).reshape(S,S).astype(np.float32),(i[:,0]%n).reshape(S,S)
d,i=vorA(260,.22);pl=ss(.6,6,d);t=rng.random(260)[i];fb=noise(S,20,250,.3,3,.3);ms=ss(.6,2.1,noise(S,1,20,1,.6,1.2))
k=.10+.27*pl*(.65+.6*t)+.03*fb;C=np.stack([k*1.0,k*.93,k*.84],-1);C=mixc(C,np.stack([k*.62,k*.82,k*.42],-1),.6*ms);save('bark',C,pl*1.1+.12*fb+.3*t*pl,np.full((S,S),.92),1.8)
# suelo del bosque: barro, hojas y ramitas
S=1024;m=noise(S,1,60,1,1,1.2);k=.15+.035*noise(S,10,400,1,1,.3)+.03*m;C=np.stack([k*1.1,k*.95,k*.74],-1).astype(np.float32);H=.18*m+.03*noise(S,30,400,1,1,.2)
lf=np.zeros((S,S,4),np.uint8);hh=np.zeros((S,S),np.float32)
im=cv2.cvtColor((np.clip(C,0,1)*255).astype(np.uint8),cv2.COLOR_RGB2BGR)
for n in range(5200):
    x,y=rng.random(2)*S;a=rng.uniform(0,6.3);l=rng.uniform(9,21);w=l*rng.uniform(.3,.5);tt=np.linspace(0,1,10);s=np.sin(np.pi*tt)**.8*w/2
    P=np.concatenate([np.stack([(tt-.5)*l,s],1),np.stack([(tt-.5)*l,-s],1)[::-1]]);R=np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]]);P=P@R.T
    b=rng.uniform(.5,1.15)*(.5+.5*n/5200);c=np.array([[58,40,24],[74,48,24],[46,36,24],[64,34,20],[50,46,26]][rng.integers(5)])*b;c=tuple(float(z) for z in c[::-1])
    for ox in(-S,0,S):
        for oy in(-S,0,S):
            if -25<x+ox<S+25 and -25<y+oy<S+25:
                Q=np.int32((P+[x+ox,y+oy])*16);cv2.fillPoly(im,[Q+16],(8,9,11),cv2.LINE_AA,4);cv2.fillPoly(im,[Q],c,cv2.LINE_AA,4);cv2.fillPoly(hh,[np.int32(P+[x+ox,y+oy])],float(.4+.6*n/5200))
                v=np.array([[-.5*l,0],[.5*l,0]])@R.T+[x+ox,y+oy];cv2.line(im,tuple(np.int32(v[0])),tuple(np.int32(v[1])),tuple(z*.6 for z in c),1,cv2.LINE_AA)
for n in range(90):
    x,y=rng.random(2)*S;a=rng.uniform(0,6.3);l=rng.uniform(40,130);p=(int(x),int(y));q=(int(x+np.cos(a)*l),int(y+np.sin(a)*l));cv2.line(im,p,q,(18,24,32),3,cv2.LINE_AA);cv2.line(hh,p,q,1.2,3,cv2.LINE_AA)
C=cv2.cvtColor(im,cv2.COLOR_BGR2RGB).astype(np.float32)/255;save('ground',C,H+.5*cv2.GaussianBlur(hh,(0,0),1),np.full((S,S),.8),1.3)
# tarjetas con transparencia
def card(w,h,fn,out):
    s=ca.ImageSurface(ca.FORMAT_ARGB32,w,h);c=ca.Context(s);c.set_line_cap(ca.LINE_CAP_ROUND);fn(c,w,h);a=np.frombuffer(s.get_data(),np.uint8).reshape(h,w,4).copy().astype(np.float32);al=a[...,3:]/255;rgb=np.where(al>0,a[...,:3]/np.maximum(al,1e-3),0)
    m=(al[...,0]>.5).astype(np.uint8);f=rgb.copy();blur=cv2.GaussianBlur(rgb*al,(0,0),6)/np.maximum(cv2.GaussianBlur(al,(0,0),6)[...,None] if cv2.GaussianBlur(al,(0,0),6).ndim==2 else cv2.GaussianBlur(al,(0,0),6),1e-3);f=np.where(al>.02,rgb,blur)
    cv2.imwrite(f'site/tex/{out}.png',np.dstack([np.clip(f,0,255),al[...,0]*255]).astype(np.uint8),[cv2.IMWRITE_PNG_COMPRESSION,9])
def pine(c,w,h):
    r=np.random.default_rng(3)
    def needles(x0,y0,x1,y1,L):
        n=int(np.hypot(x1-x0,y1-y0)/2.1)
        for k in range(n):
            t=k/n;x=x0+(x1-x0)*t;y=y0+(y1-y0)*t;a=np.arctan2(y1-y0,x1-x0)
            for s in(-1,1):
                b=a+s*r.uniform(.5,1.1);l=L*(1-.45*t)*r.uniform(.7,1.1);g=r.uniform(.5,1.25);c.set_source_rgb(.085*g,.125*g,.075*g);c.set_line_width(1.7);c.move_to(x,y);c.line_to(x+np.cos(b)*l,y+np.sin(b)*l);c.stroke()
    c.set_source_rgb(.09,.065,.045);c.set_line_width(7);c.move_to(0,h*.45);c.curve_to(w*.4,h*.38,w*.7,h*.5,w*.97,h*.6);c.stroke()
    for k in range(17):
        t=.04+.9*k/17;x=w*t*.97;y=h*(.45-.07*np.sin(t*3)+.15*t*t)
        for s in(-1,1):
            l=w*.30*(1-t*.72)*r.uniform(.8,1.15);a=s*r.uniform(.62,.95)+.15;X=x+np.cos(a)*l;Y=y+np.sin(a)*l+6;needles(x,y,X,Y,17)
    needles(w*.5,h*.45,w*.99,h*.6,17)
card(512,320,pine,'pine')
def grass(c,w,h):
    r=np.random.default_rng(9)
    for k in range(120):
        x=w*(.5+.42*r.normal()*.55);l=h*r.uniform(.35,.95);b=r.normal()*w*.22;g=r.uniform(.5,1.3);c.set_source_rgb(.15*g,.15*g,.08*g)
        wd=r.uniform(2,4.5);c.move_to(x-wd/2,h);c.curve_to(x-wd/2,h-l*.5,x+b*.3,h-l*.8,x+b,h-l);c.curve_to(x+b*.3+wd,h-l*.78,x+wd/2,h-l*.5,x+wd/2,h);c.fill()
card(256,256,grass,'grass')
def line(c,w,h):
    r=np.random.default_rng(2);c.set_source_rgb(1,1,1)
    for k in range(190):
        x=r.uniform(0,w);H=h*r.uniform(.35,.97);bw=H*r.uniform(.13,.2)
        for ox in(-w,0,w):
            X=x+ox
            if X<-90 or X>w+90:continue
            if k%3:
                c.move_to(X,h-H);n=14
                for s in(1,-1):
                    R_=np.random.default_rng(k*2+(s>0))
                    for j in range(1,n+1):
                        q=j/n;yy=h-H+H*q*.93;c.line_to(X+s*bw*q*R_.uniform(.75,1.15),yy);c.line_to(X+s*bw*q*.45,yy-H*.012)
                    c.line_to(X,h) if s>0 else None
                    if s>0:c.close_path();c.fill();c.move_to(X,h-H)
                c.close_path();c.fill()
            else:
                rr=np.random.default_rng(k)
                def br(x,y,a,l,wd):
                    if l<4:return
                    X2=x+np.cos(a)*l;Y2=y+np.sin(a)*l;c.set_line_width(max(.8,wd));c.move_to(x,y);c.line_to(X2,Y2);c.stroke();br(X2,Y2,a-rr.uniform(.15,.55),l*.74,wd*.62);br(X2,Y2,a+rr.uniform(.15,.55),l*.72,wd*.6)
                br(X,h,-np.pi/2+rr.uniform(-.08,.08),H*.27,7)
card(2048,256,line,'line')
