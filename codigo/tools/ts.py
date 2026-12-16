import sys;sys.path.insert(0,'tools')
from h import *
import subprocess
def cap(g,f):
    g.evaluate("T.frame(performance.now())");open(f,'wb').write(__import__('base64').b64decode(g.evaluate("(T.draw(),document.querySelector('#c').toDataURL('image/jpeg',.92))").split(',')[1]))
with sync_playwright() as p:
    g=page(p,600,600);g.set_default_timeout(120000);g.evaluate("T.start()");g.wait_for_function("T.mode=='play'")
    print(g.evaluate('''(()=>{const{P,inp,E}=T;const G=T.G;G.wakeT=G.ev=G.hv=1e9;const r=[];const walk=(yaw,n)=>{P.yaw=yaw;inp.y=-1;let jump=0,ph=P.h,px=P.x;for(let i=0;i<n;i++){const a=P.h,x=P.x;T.step(1/60);const dx=P.x-x;const dh=P.h-a+(dx>20?3.1:dx<-20?-3.1:0);jump=Math.max(jump,Math.abs(dh))}inp.y=0;return [P.x.toFixed(2),P.z.toFixed(2),P.h.toFixed(2),'salto '+jump.toFixed(3)].join(' ')};
      P.x=7.6;P.z=15;r.push('bloqueada: '+walk(0,150));T.setUp(1);G.up=1;r.push('sube: '+walk(0,260));r.push('baja: '+walk(Math.PI,330));
      P.x=34;P.z=7.5;T.wake();E.st='pat';E.x=10;E.z=15;E.path=null;T.noise(34,7.5,30);let t=0,ys=[];while(E.x<22&&t++<600){T.step(1/30);if(t%10==0)ys.push(T.cr.root.position.y.toFixed(1))}for(let i=0;i<40;i++){T.step(1/30);if(i%8==0)ys.push(T.cr.root.position.y.toFixed(1))}r.push('criatura alturas '+ys.join(' '));return r})()'''))
    L=[];i=0
    def v(js,l=0):
        global i
        g.evaluate("(()=>{T.G.dead=0;T.G.wakeT=T.G.hv=T.G.ev=1e9;T.G.pulse=0;T.G.bat=1;T.G.gone=[];T.E.x=-60;T.E.st='wait';T.E.tm=1e9;T.G.light=true;T.W.dyn.boards.forEach(b=>b.visible=false);%s;for(let k=0;k<14;k++)T.step(.02)})()"%js);g.evaluate(f"T.setQ({l})");cap(g,f'/tmp/s{i}.jpg');L.append(f'/tmp/s{i}.jpg');i+=1
    A=["Object.assign(T.P,{x:8.9,z:16,yaw:.3,pitch:.12})","Object.assign(T.P,{x:7.6,z:13.2,h:2,yaw:0,pitch:.35})","Object.assign(T.P,{x:31.6,z:11.4,h:.6,yaw:0,pitch:.15})","Object.assign(T.P,{x:31.8,z:9.2,h:1.6,yaw:2.95,pitch:-.45})","Object.assign(T.P,{x:34,z:15,yaw:.75,pitch:-.2})"]
    for a in A:v(a,0)
    v(A[0],2)
    B=["Object.assign(T.P,{x:16.6,z:2.4,h:1.6,yaw:-.95,pitch:-.35})","Object.assign(T.P,{x:.9,z:11.3,h:1.6,yaw:-.9,pitch:-.15})","Object.assign(T.P,{x:2,z:1.5,h:1.6,yaw:0,pitch:-.02})"]
    for b in B:v(b,0);v(b,2)
    g.evaluate("T.G.up=1;T.outside();T.E.tm=1e9;T.E.z=3;for(let k=0;k<60;k++)T.step(.03)")
    for q in(0,2):v("T.G.out=1;Object.assign(T.P,{x:10,z:20.5,yaw:Math.PI-.1,pitch:-.1})",q)
    print(g.errs)
subprocess.run('montage '+' '.join(L)+' -tile 5x -geometry 480x480+4+4 /tmp/s.jpg',shell=True)
