import sys;sys.path.insert(0,'tools')
from h import *
with sync_playwright() as p:
    g=page(p,480,720);g.set_default_timeout(90000);g.evaluate("T.start()");g.wait_for_function("T.mode=='play'")
    S="T.G.wakeT=T.G.hv=T.G.ev=1e9;T.G.pulse=0;T.G.light=true;T.G.it={};T.E.x=-60;T.E.st='off';T.Q.on=0;T.cr.root.visible=T.qt.root.visible=false;T.scene.traverse(o=>{if(o.isPoints||o.isLineSegments)o.visible=false});"
    def v(n,js,post='',fl=0,fov=50):
        g.evaluate("(()=>{%s%s;for(let k=0;k<20;k++)T.step(.02);T.G.flash=%s;T.step(.001);T.cam.fov=%s;T.cam.updateProjectionMatrix()})()"%(S,js,fl,fov));g.evaluate("T.frame(performance.now())");g.evaluate("(()=>{T.cam.fov=%s;T.cam.updateProjectionMatrix();%s})()"%(fov,post));open(f'/tmp/ph_{n}.jpg','wb').write(__import__('base64').b64decode(g.evaluate("(T.scene.traverse(o=>{if(o.isPoints||o.isLineSegments)o.visible=false}),T.ren.render(T.scene,T.cam),document.querySelector('#c').toDataURL('image/jpeg',.95))").split(',')[1]))
    g.evaluate("T.W.doors.forEach(d=>d.open=d.pos.x<30)")
    v('cuna_a',"Object.assign(T.P,{x:31.2,z:5.3,yaw:.85,pitch:-.28})")
    v('cuna_b',"Object.assign(T.P,{x:31.2,z:5.3,yaw:.85,pitch:-.28})","T.cr.root.visible=true;T.cr.root.position.set(27.2,0,3.6);T.cr.root.rotation.y=1.1;for(let i=0;i<30;i++)T.cr.pose(.05,i*.05,0,2)")
    v('gal_a',"T.W.doors.forEach(d=>d.open=false);Object.assign(T.P,{x:25,z:7.5,yaw:-1.57,pitch:-.03})")
    v('gal_b',"Object.assign(T.P,{x:25,z:7.5,yaw:-1.57,pitch:-.03})","T.qt.root.visible=true;T.qt.set(0);T.qt.root.position.set(30.2,0,7.5);T.qt.root.rotation.y=-1.57")
    g.evaluate("T.outside();T.E.tm=1e9;for(let k=0;k<60;k++)T.step(.03)")
    v('casa_a',"T.G.out=1;Object.assign(T.P,{x:13.5,z:34,yaw:.22,pitch:.06})","",1.0,44)
    v('casa_b',"T.G.out=1;Object.assign(T.P,{x:13.5,z:34,yaw:.22,pitch:.06})","T.cr.root.visible=true;T.cr.root.position.set(12.6,-.3,25);T.cr.root.rotation.y=.1;for(let i=0;i<30;i++)T.cr.pose(.05,i*.05,0,2)",1.0,44)
    v('ham_a',"T.G.out=1;Object.assign(T.P,{x:8.2,z:21.3,yaw:Math.PI/2-.1,pitch:.04})","",1.0,56)
    v('ham_b',"T.G.out=1;Object.assign(T.P,{x:8.2,z:21.3,yaw:Math.PI/2-.1,pitch:.04})","T.qt.root.visible=true;T.qt.set(2);T.qt.root.position.set(3.4,-.3,21.9);T.qt.root.rotation.y=Math.PI/2",1.0,54)
