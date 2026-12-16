import sys;sys.path.insert(0,'tools')
from h import *
import subprocess
def cap(g,f):open(f,'wb').write(__import__('base64').b64decode(g.evaluate("(T.frame(performance.now()),T.draw(),document.querySelector('#c').toDataURL('image/jpeg',.92))").split(',')[1]))
with sync_playwright() as p:
    L=[]
    for cam in(0,1):
        b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader']+(['--use-fake-ui-for-media-stream','--use-fake-device-for-media-stream','--use-file-for-fake-video-capture=/tmp/cam.mjpeg'] if cam else []));g=b.new_page(viewport={'width':480,'height':640});er=[];g.on('pageerror',lambda e:er.append(str(e)+(e.stack or '')[:300]));g.on('console',lambda m:m.type=='error' and 'ERR_FAILED' not in m.text and er.append(m.text[:400]));g.set_default_timeout(120000);g.route('**/fonts.g*/**',lambda r:r.abort());g.add_init_script('window.__TEST=1');g.goto(f'http://127.0.0.1:{srv.server_port}/');g.wait_for_function('window.T',timeout=90000)
        if cam:
            g.click('#immB');g.click('#iCam');g.wait_for_timeout(900);print(g.inner_text('#camS'),g.evaluate("T.SET.cam"));g.screenshot(path='/tmp/mi.png');g.click('#immX')
        g.evaluate("T.start()");g.wait_for_function("T.mode=='play'")
        S="T.G.wakeT=T.G.hv=T.G.ev=1e9;T.G.pulse=0;T.G.bat=1;T.G.light=true;T.W.doors.forEach(d=>d.open=false);"
        def v(js,n,pre=''):
            g.evaluate("(()=>{%s%s;for(let k=0;k<14;k++)T.step(.02)})()"%(S,js));g.evaluate("T.frame(performance.now())");g.wait_for_timeout(900 if cam else 20)
            for _ in range(8):g.evaluate("T.frame(performance.now())");g.wait_for_timeout(60)
            if pre:g.evaluate(pre)
            f=f'/tmp/mm{cam}{n}.jpg';cap(g,f);L.append(f)
        g.set_viewport_size({'width':390,'height':743});g.evaluate("T.size();T.setQ(1)");v("Object.assign(T.P,{x:19.15,z:4.15,yaw:Math.PI+.12,pitch:.02})",9);g.set_viewport_size({'width':480,'height':640});g.evaluate("T.size();T.setQ(0)")
        v("Object.assign(T.P,{x:19.2,z:3.75,yaw:Math.PI,pitch:-.02})",0)
        v("",1,"(()=>{Object.assign(T.gh,{on:1,t:1.05,k:0,s:1,last:0});})()")
        v("",2,"(()=>{Object.assign(T.gh,{on:1,t:1.3,k:1,s:1,last:0});})()")
        v("",3,"(()=>{Object.assign(T.gh,{on:1,t:1.3,k:2,s:-1,last:0});})()")
        if not cam:v("T.gh.on=0;Object.assign(T.P,{x:34.6,z:2.2,yaw:-1.57,pitch:-.02})",4);v("Object.assign(T.P,{x:13.6,z:3.3,yaw:Math.PI,pitch:-.05})",5)
        print(cam,g.evaluate("[!!T.MI.stream,T.MI.fa.toFixed(2),T.W.dyn.mirrors.length]"))
        g.evaluate("Object.assign(T.P,{x:10,z:13,yaw:0});for(let i=0;i<80;i++){T.step(.04);T.mirrorStep(.04)}");print('lejos: cámara encendida =',g.evaluate("!!T.MI.stream"),er)
    g.evaluate("(()=>{window.__b=[];const o=document.querySelector('#bolt');new MutationObserver(()=>__b.push(o.style.opacity)).observe(o,{attributes:true});Object.assign(T.P,{x:2.05,z:1.6,yaw:0});T.G.ev=9;T.G.lw=-99;for(let i=0;i<200;i++)T.step(.03)})()");g.wait_for_timeout(700);print('ventana: destellos',g.evaluate("__b"),'flash',g.evaluate("T.G.flash"))
subprocess.run('montage '+' '.join(L)+' /tmp/mi.png -tile 6x -geometry 400x533+4+4 /tmp/s.jpg',shell=True)
