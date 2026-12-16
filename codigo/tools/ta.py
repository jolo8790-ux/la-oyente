import sys;sys.path.insert(0,'tools')
from h import *
with sync_playwright() as p:
    g=page(p,390,780);g.set_default_timeout(90000);g.evaluate("T.start()");g.wait_for_function("T.mode=='play'")
    S="T.G.wakeT=T.G.hv=T.G.ev=1e9;T.G.pulse=0;T.G.bat=1;T.G.light=true;"
    g.evaluate("(()=>{"+S+"T.W.doors.forEach(d=>d.open=true);const h=T.DI.hacha;h.position.set(.62,.03,13.28);h.rotation.set(-.14,-.4,0);Object.assign(T.P,{x:2,z:14.6,yaw:.85,pitch:-.45});for(let i=0;i<20;i++)T.step(.02)})()");shot(g,'/tmp/a0.jpg')
    g.evaluate("(()=>{T.G.it.hacha=1;Object.assign(T.P,{x:8.2,z:15.1,yaw:.42,pitch:-.12});for(let i=0;i<20;i++)T.step(.02);T.use();for(let i=0;i<9;i++)T.step(.02)})()");shot(g,'/tmp/a1.jpg')
    g.evaluate("(()=>{for(let i=0;i<9;i++)T.step(.02)})()");shot(g,'/tmp/a2.jpg')
    g.evaluate("(()=>{Object.assign(T.P,{x:5.6,z:5.9,yaw:.3,pitch:.02});T.G.swing=0;for(let i=0;i<20;i++)T.step(.02)})()");shot(g,'/tmp/a3.jpg')
    g.evaluate("T.openP('pause')");g.screenshot(path='/tmp/a4.png');print(g.errs)
