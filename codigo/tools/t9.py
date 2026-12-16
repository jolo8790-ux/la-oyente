import sys;sys.path.insert(0,'tools')
from h import *
with sync_playwright() as p:
    g=page(p,390,780);g.set_default_timeout(90000);g.evaluate("T.start()");g.wait_for_function("T.mode=='play'")
    print(g.evaluate('''(async()=>{const log=[];const{P,E,W,G,LINK,DI}=T;const run=n=>{for(let i=0;i<n;i++)T.step(1/30)};const away=()=>{if(E.st!='off'){E.x=-60;E.st='wait';E.tm=1e9}T.G.qT=0;T.Q.on=0;T.Q.x=-60};
     const go=(o,need)=>{const pos=o.pos||o;const f=pos.x<22?0:pos.x<46?1:2;const cur=P.x<22?0:P.x<46?1:2;if(f!=cur)log.push('PISO INCORRECTO '+pos.x);const q=T.path(P.x,P.z,pos.x,pos.z);const e=q&&q.at(-1)||[P.x,P.z];if(!q)log.push('sin ruta '+pos.x+','+pos.z);[P.x,P.z]=e;away();for(let k=0;k<4;k++){const dx=pos.x-P.x,dz=pos.z-P.z;P.yaw=Math.atan2(-dx,-dz);P.pitch=Math.atan2(pos.y-P.h,Math.hypot(dx,dz));T.step(1/30)}const t=T.tgt;if(t!==o)log.push('NO APUNTA '+(o.kind||o.item||o.ammo)+' -> '+(t&&(t.kind||t.item||t.label)));T.use();run(95);away();run(2);if(T.panel)T.closeP()};
     const I=k=>W.inter.find(i=>i.kind==k),ST=W.inter.filter(i=>i.kind=='stairs');T.G.ev=T.G.hv=1e9;T.G.wakeT=1e9;
     go(ST[0]);log.push('sin hacha up='+T.G.up);go(DI.hacha.userData);for(let k=0;k<4;k++)go(ST[0]);log.push('up='+T.G.up+' fase='+T.G.phase);P.x=31.6;P.z=9;run(30);
     go(I('hatch'));log.push('att='+T.G.att);go(I('case'));go(DI.llavin.userData);go(I('case'));log.push('vitrina='+T.G.caseO);go(DI.revolver.userData);log.push('arma '+T.G.it.revolver+' balas '+T.G.ammo);
     go(DI.gancho.userData);go(I('hatch'));log.push('att='+T.G.att);go(I('hatch'));log.push('piso x='+P.x.toFixed(1));go(I('trunk'));log.push('llaves '+T.G.keys);go(ST[1]);log.push('x='+P.x.toFixed(1));
     for(const i of W.inter.filter(i=>i.kind=='drawer'&&i.pos.x>22&&i.pos.x<46))go(i);log.push('x='+P.x.toFixed(1)+' balas '+T.G.ammo+' paginas '+T.G.pages);
     // subir persiguiendo
     P.x=34;P.z=7.5;E.x=10;E.z=12;E.st='pat';E.path=null;E.stun=0;E.via=null;T.noise(34,7.5,30);let t=0;while((E.x<22)&&t++<900){T.G.lives=9;T.step(1/30);if(T.G.dead)break}log.push('La Oyente sube en '+(t/30).toFixed(1)+' s, x='+E.x.toFixed(1)+' '+E.st);
     // disparo
     away();T.G.dead=0;P.x=26;P.z=7.5;P.yaw=-Math.PI/2;P.pitch=0;E.x=31;E.z=7.5;E.st='chase';E.lost=0;E.wind=9;E.tm=0;T.G.ammo=2;T.G.gunO=1;T.G.cool=0;T.G.hide=null;W.doors.forEach(d=>d.open=false);T.step(.01);T.shoot();log.push('disparo aturde '+E.stun.toFixed(1)+' balas '+T.G.ammo);
     return log})()'''))
    g.evaluate("T.E.x=-60;T.E.stun=0;T.E.st='wait';T.E.tm=1e9;T.G.dead=0;T.G.cool=0;Object.assign(T.P,{x:26,z:7.5,yaw:-1.57,pitch:0});for(let i=0;i<20;i++)T.step(.03);T.frame(performance.now())");g.screenshot(path='/tmp/g1.png');g.evaluate("T.G.ammo=3;T.shoot();T.frame(performance.now())");shot(g,'/tmp/g2.jpg')
    g.evaluate("T.openP('pause')");g.screenshot(path='/tmp/g3.png');g.evaluate("T.closeP();T.W.dyn.glassCase.visible=true;T.G.bat=1;T.G.light=true;T.DI.revolver.visible=true;const u=T.W.inter.find(i=>i.kind=='case').pos;T.W.doors.forEach(d=>d.open=true);Object.assign(T.P,{x:u.x,z:10.4,yaw:0,pitch:-.35});T.G.gunO=0;for(let i=0;i<20;i++)T.step(.03)");shot(g,'/tmp/g4.jpg')
    g.evaluate("Object.assign(T.P,{x:58.8,z:8,yaw:-1.45,pitch:-.05});T.G.flash=0;for(let i=0;i<20;i++)T.step(.03)");shot(g,'/tmp/g5.jpg');print(g.evaluate("[T.ren.info.render.triangles,T.ren.info.render.calls]"),g.errs)
