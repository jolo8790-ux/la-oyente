import sys;sys.path.insert(0,'tools')
from h import *
with sync_playwright() as p:
    g=page(p);g.set_default_timeout(90000);g.evaluate("T.start()");g.wait_for_function("T.mode=='play'")
    g.evaluate("T.wake();T.G.ev=T.G.hv=1e9;Object.assign(T.P,{x:10,z:13.4,yaw:0,pitch:-.1});T.E.x=10;T.E.z=10.9;T.E.yaw=0;T.E.st='wait';T.E.tm=99;T.G.phase=1;T.G.pulse=0;for(let i=0;i<6;i++)T.step(.01);T.cr.root.position.set(10,0,10.9);T.cr.root.rotation.y=.3");open('/tmp/w1.jpg','wb').write(__import__('base64').b64decode(g.evaluate("(T.ren.render(T.scene,T.cam),document.querySelector('#c').toDataURL('image/jpeg',.9))").split(',')[1]))
    g.evaluate("T.G.dead=0;T.caught(T.cr);for(let i=0;i<18;i++)T.step(.03)");shot(g,'/tmp/w2.jpg');print(g.errs)
