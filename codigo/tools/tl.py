import sys;sys.path.insert(0,'tools')
from h import *
import subprocess
with sync_playwright() as p:
    g=page(p,800,800);g.evaluate("T.start()");g.wait_for_function("T.mode=='play'",timeout=60000);g.evaluate("T.size();T.setQ(1);T.G.wakeT=T.G.hv=T.G.ev=1e9;0")
    L=[]
    for i,(x,z,y,q,h) in enumerate([(10,15.7,3.14,-.15,1.6),(10,16.35,3.14,-.62,1.5),(10.22,16.42,2.85,-.2,1.35)]):
        g.evaluate(f"Object.assign(T.P,{{x:{x},z:{z},yaw:{y},pitch:{q}}});T.W.doors.forEach(d=>d.open=false);T.G.light=true;T.G.bat=1;for(let i=0;i<10;i++)T.step(.03)");f=f'/tmp/l{i}.jpg';g.evaluate("T.frame(performance.now())");open(f,'wb').write(__import__('base64').b64decode(g.evaluate("(T.frame(performance.now()),T.draw(),document.querySelector('#c').toDataURL('image/jpeg',.92))").split(',')[1]));L.append(f)
    g.evaluate("Object.assign(T.P,{x:10.1,z:15.9,yaw:3.14,pitch:-.75});T.G.keys=[1,0,0];const u=T.W.dyn.locks[0].userData;u.st=1;u.vy=.25;for(let i=0;i<60;i++)T.step(.03);0");f='/tmp/l3.jpg';g.evaluate('T.frame(performance.now())');open(f,'wb').write(__import__('base64').b64decode(g.evaluate("(T.frame(performance.now()),T.draw(),document.querySelector('#c').toDataURL('image/jpeg',.92))").split(',')[1]));L.append(f)
    print(g.errs[:4],g.evaluate("T.W.dyn.locks.map(l=>l.position.toArray())"))
subprocess.run('montage '+' '.join(L)+' -tile 4x -geometry +3+3 /tmp/s.jpg',shell=True)
