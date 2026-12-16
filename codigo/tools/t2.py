import sys;sys.path.insert(0,'tools')
from h import *
with sync_playwright() as p:
    g=page(p);g.set_default_timeout(90000)
    g.evaluate("T.ui();T.frame(performance.now())");g.screenshot(path='/tmp/u0.png')
    g.evaluate("T.start()");g.wait_for_function("T.mode=='play'")
    g.evaluate("T.newGame()")
    print(g.evaluate("""(()=>new Promise(r=>{T.start();setTimeout(()=>{const out={};const{P,inp,E}=T;const D=k=>{const[a,b,c,d]=k[1];return Math.hypot((a+c)/2-E.x,(b+d)/2-E.z)};
     for(const d of['calma','normal','pesadilla'])for(const s of['bruto','cuidadoso','ropero']){let c=0,ch=0,T0=0;const n=10;for(let k=0;k<n;k++){T.dif=d;T.newGame();inp.hold=0;inp.y=inp.run=0;const G=T.G;T.wake();E.tm=G.d.grace*.5;if(s=='ropero'){G.hide=T.W.inter.filter(i=>i.kind=='hide')[k%5];G.light=false}let wp=[],was=0,t=0;for(;t<300*20&&!G.dead;t++){const ds=Math.hypot(P.x-E.x,P.z-E.z);
       if(s=='ropero')inp.hold=ds<2.6;else{if(!wp.length||(s!='bruto'&&(E.st=='chase'&&!was||t%60==0&&ds<5&&E.st!='chase'))){let R=Object.values(T.ROOMS);if(s!='bruto'&&ds<7)R=R.sort((a,b)=>D(b)-D(a)).slice(0,3);const q=R[Math.random()*R.length|0][1];wp=T.path(P.x,P.z,(q[0]+q[2])/2,(q[1]+q[3])/2)||[]}while(wp.length&&Math.hypot(wp[0][0]-P.x,wp[0][1]-P.z)<.15)wp.shift();T.W.doors.forEach(d=>{if(Math.hypot(d.pos.x-P.x,d.pos.z-P.z)<.9)d.open=true});if(wp.length){P.yaw=Math.atan2(-(wp[0][0]-P.x),-(wp[0][1]-P.z));inp.y=-1}else inp.y=0;const w=E.st=='chase';inp.run=w&&ds<6;G.crouch=s!='bruto'&&(!w||ds>6.5)&&ds<9;G.light=!(s!='bruto'&&ds<6)}
       T.step(.05);if(E.st=='chase'&&!was)ch++;was=E.st=='chase'}T0+=t/20;if(G.dead)c++}out[d+' '+s]=c+'/'+n+' atrapado, '+Math.round(T0/n)+' s, '+(ch/n).toFixed(1)+' persec.'}r(out)},1500)}))()"""))
    g.evaluate("T.newGame();T.G.hide=T.W.inter.filter(i=>i.kind=='hide')[2];T.P.yaw=Math.atan2(-T.G.hide.dir.x,-T.G.hide.dir.z);T.wake();T.E.st='wait';T.E.tm=99;for(let i=0;i<30;i++)T.step(.03);T.G.pulse=0;T.E.x=T.G.hide.front.x+T.G.hide.dir.x*.7;T.E.z=T.G.hide.front.z+T.G.hide.dir.z*.7;T.G.light=false;T.frame(performance.now())")
    g.evaluate("T.frame(performance.now())");g.screenshot(path='/tmp/u6.png')
    g.evaluate("T.newGame();T.E.st='wait';T.E.tm=99;Object.assign(T.P,{x:14,z:11.2,yaw:-.95,pitch:-.1});for(let i=0;i<20;i++)T.step(.03)");g.set_viewport_size({'width':780,'height':390});g.evaluate("T.size();T.frame(performance.now())");g.wait_for_timeout(50);g.evaluate("T.frame(performance.now())");g.screenshot(path='/tmp/u7.png')
    print(g.errs)
