# Tira de poses en el espejo
import sys;sys.path.insert(0,'tools')
from h import *
import base64,subprocess
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader']);g=b.new_page(viewport={'width':420,'height':620});er=[];g.on('pageerror',lambda e:er.append(str(e)));g.on('console',lambda m:m.type=='error' and 'ERR_FAILED' not in m.text and er.append(m.text[:600]));g.set_default_timeout(120000);g.route('**/fonts.g*/**',lambda r:r.abort());g.add_init_script('window.__TEST=1');g.goto(f'http://127.0.0.1:{srv.server_port}/');g.wait_for_function('window.T',timeout=90000);g.evaluate("T.start()");g.wait_for_function("T.mode=='play'")
    g.evaluate("T.size();T.setQ(1);T.G.wakeT=T.G.hv=T.G.ev=1e9;T.G.pulse=0;T.G.light=true;T.W.doors.forEach(d=>d.open=false);0")
    V={'bano':"T.PX=19.2;T.PZ=3.75;T.Y0=Math.PI",'pasillo':"T.PX=34.3;T.PZ=2.2;T.Y0=-1.57"}
    L=[]
    for r,pos in V.items():
        g.evaluate(pos)
        for i,(a,ex) in enumerate([("{yaw:T.Y0}",""),("{yaw:T.Y0+.42}",""),("{yaw:T.Y0-.42,pitch:.22}",""),("{yaw:T.Y0,pitch:-.3}",""),("{yaw:T.Y0}","sp:1,ph:1.57,"),("{yaw:T.Y0}","sp:1,ph:4.71,"),("{yaw:T.Y0}","LUZ")]):
            g.evaluate("T.G.light=%s;T.G.bat=1;Object.assign(T.P,{x:T.PX,z:T.PZ,pitch:-.02},%s);window.EX=%s"%('false' if ex=='LUZ' else 'true',a,'null' if ex in('','LUZ') else '{'+ex+'}'))
            g.evaluate("if(!window.op){window.op=T.MI.pose.bind(T.MI);T.MI.pose=function(c,n,o){for(let i=0;i<(window.EX?1:60);i++){o={...o,time:o.time};T.MI.st.t=o.time-.05;if(window.EX)Object.assign(T.MI.st,window.EX);op(c,n,o)}}};0")
            for _ in range(3):g.evaluate("T.frame(performance.now())");g.wait_for_timeout(30)
            f=f'/tmp/v{r}{i}.jpg';open(f,'wb').write(base64.b64decode(g.evaluate("(T.frame(performance.now()),T.draw(),document.querySelector('#c').toDataURL('image/jpeg',.92))").split(',')[1]));L.append(f)
    print(er[:3]);subprocess.run('montage '+' '.join(L)+' -tile 7x -geometry 330x487+3+3 /tmp/s.jpg',shell=True)
