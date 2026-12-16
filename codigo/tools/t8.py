import sys;sys.path.insert(0,'tools')
from h import *
import subprocess
with sync_playwright() as p:
    g=page(p,640,560);g.set_default_timeout(90000);g.evaluate("T.start()");g.wait_for_function("T.mode=='play'")
    print(g.evaluate('''(()=>{const{W,path,LINK}=T;const bad=[];const st=[[10,15.7],LINK['01'][1],LINK['12'][1]];const ok=(x,z,n)=>{const f=x<22?0:x<46?1:2;const q=path(...st[f],x,z);if(!q)return bad.push(n+' sin ruta');const e=q.at(-1)||st[f];const d=Math.hypot(e[0]-x,e[1]-z);if(d>1.35)bad.push(n+' lejos '+d.toFixed(2))};for(const i of W.inter)ok(i.front?i.front.x:i.pos.x,i.front?i.front.z:i.pos.z,i.kind+' '+(i.name||'')+i.pos.x.toFixed(1)+','+i.pos.z.toFixed(1));W.doors.forEach(d=>ok(d.pos.x,d.pos.z,'puerta '+d.pos.x+','+d.pos.z));for(const k in T.ROOMS){const[a,b,c,d]=T.ROOMS[k][1];ok((a+c)/2,(b+d)/2,k)}for(const m of W.marks)ok(m[0]+Math.sin(m[3])*1.2,m[2]+Math.cos(m[3])*1.2,'marca '+m);for(const l in LINK)ok(...LINK[l][0],l);return bad})()'''))
    i=0;L=[]
    def v(js):
        global i
        g.evaluate("(()=>{T.G.wakeT=T.G.hv=T.G.ev=1e9;T.G.pulse=0;T.G.bat=1;T.W.doors.forEach(d=>d.open=d.pos.x%%2>1);%s;for(let k=0;k<14;k++)T.step(.02)})()"%js);shot(g,f'/tmp/f{i}.jpg');L.append(f'/tmp/f{i}.jpg');i+=1
    P=lambda x,z,y,q=-.12:v(f"Object.assign(T.P,{{x:{x},z:{z},yaw:{y},pitch:{q}}})")
    P(8.8,15.6,.6);P(31.9,8.2,2.9,-.35);P(33,14.8,.1);P(25,7.4,-1.57,-.05)
    P(31,5.2,.9);P(34.8,5.3,.1);P(36.8,5.3,-.8);P(30.2,9.8,2.4);P(26.6,14.2,-2.2)
    P(38,16,-.8);P(40.6,10.7,-.35,-.1);P(40.4,9,.0,.75);P(64,8.5,1.57,0);P(54,9.6,2.6,-.15);P(60,8,-.6,-.1)
    v("T.G.it.revolver=1;T.G.gunO=1;T.G.ammo=4;Object.assign(T.P,{x:34,z:8.4,yaw:1.57,pitch:-.05})")
    print(g.evaluate("[T.ren.info.render.triangles,T.ren.info.render.calls]"),g.errs)
subprocess.run('montage '+' '.join(L)+' -tile 4x -geometry 600x525+4+4 /tmp/f.jpg',shell=True)
