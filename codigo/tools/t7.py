import sys;sys.path.insert(0,'tools')
from h import *
import subprocess
with sync_playwright() as p:
    g=page(p,640,560);g.set_default_timeout(90000);g.evaluate("T.start()");g.wait_for_function("T.mode=='play'")
    i=0;L=[]
    def v(js,fl=0):
        global i
        g.evaluate("(()=>{T.G.wakeT=T.G.hv=T.G.ev=1e9;T.G.pulse=0;T.G.bat=1;%s;for(let k=0;k<14;k++)T.step(.02);T.G.flash=%s;T.step(.001)})()"%(js,fl));shot(g,f'/tmp/f{i}.jpg');L.append(f'/tmp/f{i}.jpg');i+=1
    v("Object.assign(T.P,{x:2,z:1.5,yaw:0,pitch:-.02});T.G.light=false")
    v("Object.assign(T.P,{x:2,z:1.5,yaw:0,pitch:-.02})",.9)
    v("Object.assign(T.P,{x:3.4,z:15.6,yaw:Math.PI,pitch:-.05})")
    v("Object.assign(T.P,{x:15.9,z:15.2,yaw:Math.PI-.2,pitch:-.05});T.G.light=false")
    v("Object.assign(T.P,{x:17.6,z:8.6,yaw:-1.4,pitch:0})",.9)
    g.evaluate("T.G.light=true;T.outside();T.E.tm=1e9;T.E.z=3;for(let k=0;k<60;k++)T.step(.03)")
    v("T.G.light=true;Object.assign(T.P,{x:10,z:15,yaw:Math.PI,pitch:-.05})")
    v("Object.assign(T.P,{x:10,z:20.5,yaw:Math.PI-.1,pitch:-.1})")
    v("Object.assign(T.P,{x:10.4,z:27,yaw:0,pitch:.1})",.9)
    v("Object.assign(T.P,{x:T.pathX(32),z:32,yaw:Math.PI+.35,pitch:-.05})")
    v("Object.assign(T.P,{x:T.pathX(44),z:44,yaw:Math.PI,pitch:0})")
    print(g.evaluate("[T.ren.info.render.triangles,T.ren.info.render.calls]"))
    # escape con persecución
    print(g.evaluate('''(()=>{const r=[];for(const d of['calma','normal','pesadilla'])for(const run of[1,0]){T.dif=d;T.newGame();const{P,E,inp}=T;T.G.wakeT=1e9;P.x=10;P.z=15.5;T.outside();let t=0;while(t<60*30&&!T.G.won&&!T.G.dead){const z=P.z+1.4,x=P.z<19.5?10:T.pathX(z);P.yaw=Math.atan2(-(x-P.x),-(z-P.z));inp.y=-1;inp.run=run;T.step(1/30);t++}inp.y=inp.run=0;r.push(d+(run?' corriendo ':' caminando ')+(T.G.won?'escapa':T.G.dead?'atrapado':'?')+' '+(t/30).toFixed(1)+'s dist '+Math.hypot(P.x-E.x,P.z-E.z).toFixed(1))}return r})()'''));print(g.errs)
subprocess.run('montage '+' '.join(L)+' -tile 4x -geometry 640x560+4+4 /tmp/f.jpg',shell=True)
