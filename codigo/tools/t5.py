import sys;sys.path.insert(0,'tools')
from h import *
import subprocess
with sync_playwright() as p:
    g=page(p);g.set_default_timeout(90000);shot(g,'/tmp/q0.jpg')
    g.evaluate("T.start()");g.wait_for_function("T.mode=='play'")
    print(g.evaluate('''(()=>{const r={};const{P,Q,E,step,inp}=T;const G=T.G;r.vacia=[T.cr.root.visible,T.qt.root.visible,E.st];const run=n=>{for(let i=0;i<n;i++)step(1/30)};
     for(let i=0;i<40;i++)T.haunt();run(30);r.inicio=T.G.phase;G.wakeT=.01;run(3);r.despierta=[G.phase,E.st,T.cr.root.visible,+Math.hypot(E.x-P.x,E.z-P.z).toFixed(1)];
     E.x=-60;E.st='wait';E.tm=1e9;T.wakeQ();Q.cool=0;P.x=10;P.z=13;P.yaw=0;T.W.doors.forEach(d=>d.open=true);run(8);r.aparece=[+Q.x.toFixed(1),+Q.z.toFixed(1),T.seeQ()];
     Q.x=10;Q.z=8.5;Q.path=null;G.bat=1;G.light=true;Q.stare=0;run(30);r.mirandolo=[Q.z,+Q.stare.toFixed(2)];P.yaw=Math.PI;run(30);r.deEspaldas=+Q.z.toFixed(2);P.yaw=0;const z=Q.z;run(15);r.quieto=Q.z==z;G.light=false;run(15);r.sinLuz=+(Q.z-z).toFixed(2);G.light=true;run(130);r.seVa=Q.x<-50;r.cool=Q.cool|0;
     Q.x=10;Q.z=10;Q.stare=0;P.yaw=Math.PI;let n=0;while(!G.dead&&n++<300)step(1/30);r.atrapa=(n/30).toFixed(1);r.quien=G.killer===T.qt;return r})()'''))
    g.evaluate("for(let i=0;i<14;i++)T.step(.03)");shot(g,'/tmp/q1.jpg')
    def sc(n,js):
        g.evaluate("(()=>{T.newGame();const{P,Q,E}=T;T.G.phase=2;T.G.bat=1;E.x=-60;E.st='wait';E.tm=1e9;T.G.wakeT=1e9;T.G.hv=1e9;T.G.ev=1e9;Q.met=1;T.G.hints.quieto=1;"+js+";for(let i=0;i<20;i++)T.step(.01)})()");shot(g,f'/tmp/q{n}.jpg')
    sc(2,"P.x=10;P.z=13.4;P.pitch=-.1;Q.on=1;T.qt.root.visible=true;Q.x=10;Q.z=11.2;Q.n=0;Q.yaw=0;T.qt.set(0)")
    sc(3,"P.x=10;P.z=13.4;P.pitch=-.1;Q.on=1;T.qt.root.visible=true;Q.x=10;Q.z=11.2;Q.n=2;Q.yaw=0;T.qt.set(2)")
    sc(4,"P.x=4;P.z=6;P.yaw=-1.57;Q.on=1;T.qt.root.visible=true;Q.x=11;Q.z=6;Q.n=1;Q.yaw=-1.57;T.qt.set(1)")
    sc(5,"P.x=19;P.z=4;P.yaw=.5;P.pitch=-.25");sc(6,"P.x=14.5;P.z=10.8;P.yaw=-1;P.pitch=-.15");sc(7,"P.x=8;P.z=8;P.yaw=-2.6;P.pitch=.1");sc(8,"P.x=8.3;P.z=6;P.yaw=.9;P.pitch=0;T.W.dyn.pics(1)")
    print(g.errs)
subprocess.run('cd /tmp && montage q0.jpg q1.jpg q2.jpg q3.jpg q4.jpg q5.jpg q6.jpg q7.jpg q8.jpg -tile 5x -geometry 390x780+4+4 q.jpg',shell=True)
