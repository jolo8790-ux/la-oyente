import sys;sys.path.insert(0,'tools')
from h import *
with sync_playwright() as p:
    g=page(p,560,560);print(g.errs[:5]);shot(g,'/tmp/menu.jpg');print(g.evaluate('''(()=>{const {W,near,path,NX,free}=T;const bad=[];const ok=(x,z,n)=>{const q=path(10,15.7,x,z);if(!q)bad.push(n+' sin ruta');else{const e=q.at(-1)||[10,15.7];const d=Math.hypot(e[0]-x,e[1]-z);if(d>1.3)bad.push(n+' lejos '+d.toFixed(2))}};for(const i of W.inter)ok(i.front?i.front.x:i.pos.x,i.front?i.front.z:i.pos.z,i.kind+' '+(i.name||i.pos.x.toFixed(1)));W.doors.forEach(d=>ok(d.pos.x,d.pos.z,'puerta '+d.pos.x+','+d.pos.z));for(const k in T.ROOMS){const[a,b,c,d]=T.ROOMS[k][1];ok((a+c)/2,(b+d)/2,k)}return {bad,tri:T.ren.info.render.triangles,calls:T.ren.info.render.calls}})()'''))
    g.evaluate("T.start()");g.wait_for_function("T.mode=='play'",timeout=60000)
    V=[('a',16.9,2.4,-.95,-.45),('b',17.6,3,-1.75,-.2),('c',17.3,3.3,-2.2,-.3),('d',12.6,2.8,.6,-.35),('e',4.6,12.8,2.6,-.35),('f',1.75,14.5,1.57,-.2),('g',5,4.4,.8,-.15),('h',11.3,15.2,-2.1,-.3),('i',17,10.6,.4,-.3),('j',1.6,11.3,-.5,-.3),('k',16.9,14.6,-1.0,-.3),('l',8.5,9.6,-3.0,-.1),('n',10.5,11,3.14,-.1),('o',18.4,14.9,-1.7,-.2),('p',16.2,11.2,-1.0,-.3)]
    import subprocess
    for n,x,z,y,q in V: 
        g.evaluate(f"(()=>{{T.G.phase=0;T.G.wakeT=1e9;T.G.ev=1e9;T.G.hv=1e9;Object.assign(T.P,{{x:{x},z:{z},yaw:{y},pitch:{q}}});T.W.doors.forEach(d=>d.open=d.pos.x>9);for(let i=0;i<14;i++)T.step(.03)}})()");shot(g,f'/tmp/v_{n}.jpg')
    pass
    print(g.errs[:5])
subprocess.run('cd /tmp && montage menu.jpg '+' '.join(f'v_{v[0]}.jpg' for v in V)+' -tile 5x -geometry 480x480+4+4 m.jpg',shell=True)
