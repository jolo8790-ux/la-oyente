import sys;sys.path.insert(0,'tools')
from h import *
import base64,subprocess
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--use-fake-ui-for-media-stream','--use-fake-device-for-media-stream','--use-file-for-fake-video-capture=/tmp/cam.mjpeg']);g=b.new_page(viewport={'width':450,'height':665});er=[];g.on('pageerror',lambda e:er.append(str(e)));g.set_default_timeout(120000);g.route('**/fonts.g*/**',lambda r:r.abort());g.add_init_script('window.__TEST=1');g.goto(f'http://127.0.0.1:{srv.server_port}/');g.wait_for_function('window.T',timeout=90000);g.click('#immB');g.click('#iCam');g.wait_for_timeout(1500);g.click('#immX')
    g.evaluate("T.start()");g.wait_for_function("T.mode=='play'");g.evaluate("T.size();T.setQ(0);T.G.wakeT=T.G.hv=T.G.ev=1e9;T.G.pulse=0;T.G.light=true;T.G.bat=1;T.W.doors.forEach(d=>d.open=false);0")
    L=[]
    def run(js,n):
        for i in range(n):g.evaluate("i=>{%s;T.frame(performance.now())}"%js,i);g.wait_for_timeout(35)
        print(g.evaluate("(()=>{const s=T.MI.st,r={};for(const k in s)r[k]=+s[k].toFixed(2);r.fa=T.MI.fa;return JSON.stringify(r)})()"))
        f=f'/tmp/x{len(L)}.jpg';open(f,'wb').write(base64.b64decode(g.evaluate("(T.draw(),document.querySelector('#c').toDataURL('image/jpeg',.92))").split(',')[1]));L.append(f)
    run("Object.assign(T.P,{x:19.2,z:4,yaw:Math.PI,pitch:0})",25)
    run("Object.assign(T.P,{x:19.2,z:4,yaw:Math.PI+.3*Math.min(1,i/8),pitch:.1})",14)
    run("Object.assign(T.P,{x:19.2-.02*i,z:4,yaw:Math.PI,pitch:-.1})",14)
    run("T.G.crouch=false;Object.assign(T.P,{x:34.3,z:2.2,yaw:-1.57,pitch:0})",12)
    run("Object.assign(T.P,{x:34+.03*i,z:2.2,yaw:-1.57,pitch:0})",14)
    run("T.G.crouch=true;Object.assign(T.P,{x:34.3,z:2.2,yaw:-1.57,pitch:0});T.step(.03)",25)
    print(er);subprocess.run('montage '+' '.join(L)+' -tile 6x -geometry 380x+3+3 /tmp/s.jpg',shell=True)
