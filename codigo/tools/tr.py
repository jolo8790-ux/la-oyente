# Igual que un jugador: sin modo prueba, con el bucle del juego corriendo
import sys;sys.path.insert(0,'tools')
from h import *
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--use-fake-ui-for-media-stream','--use-fake-device-for-media-stream','--use-file-for-fake-video-capture=/tmp/cam.mjpeg']);c=b.new_context(viewport={'width':390,'height':700},has_touch=True,is_mobile=True);g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)));g.set_default_timeout(90000);g.route('**/fonts.g*/**',lambda r:r.abort())
    g.add_init_script("""window.__DBG=1;window.tl=[];window.cams=[];const md=navigator.mediaDevices,gm=md.getUserMedia.bind(md);md.getUserMedia=async c=>{const s=await gm({audio:false,video:c.video.facingMode?.exact?true:c.video});const t=s.getVideoTracks()[0],o={k:JSON.stringify(c.video).slice(0,40),a:Math.round(performance.now())};cams.push(o);const st=t.stop.bind(t);t.stop=()=>{o.b??=Math.round(performance.now());st()};return s};
    const P=MediaStreamTrack.prototype,ac=P.applyConstraints;P.getCapabilities=()=>({torch:true});P.applyConstraints=function(c){if(c?.advanced?.[0]&&'torch'in c.advanced[0]){tl.push(c.advanced[0].torch);return Promise.resolve()}return ac.call(this,c)}""")
    g.goto(f'http://127.0.0.1:{srv.server_port}/');g.wait_for_selector('#boot',state='detached');g.tap('#go');g.tap('#askY');g.wait_for_timeout(2200);g.screenshot(path='/tmp/r0.png');print('a los 2 s:',g.inner_text('#askS'))
    g.wait_for_function("!document.querySelector('#askN').hidden");print('final:',g.inner_text('#askS'),g.evaluate("JSON.stringify([tl,cams.map(c=>[c.k,(c.b??0)-c.a])])"),er);g.screenshot(path='/tmp/r1.png');g.tap('#askN');g.wait_for_function("T.mode=='play'")
    S="T.G.wakeT=T.G.hv=1e9;T.W.doors.forEach(d=>d.open=false);"
    g.evaluate("cams.length=0;tl.length=0;T.setQ(0);"+S+"T.G.ev=1e9;Object.assign(T.P,{x:19.2,z:4,yaw:Math.PI,pitch:0});0")
    for i in range(6):g.wait_for_timeout(5000);print('espejo',g.evaluate("JSON.stringify([!!T.MI.stream,+T.MI.fa.toFixed(2),T.MI.video.readyState,cams.length])"))
    g.screenshot(path='/tmp/r2.png')
    g.evaluate(S+"T.G.ev=9;T.G.lw=-99;Object.assign(T.P,{x:2.05,z:1.6,yaw:0});0")
    try:g.wait_for_function("tl.filter(x=>x).length>=2",timeout=150000)
    except Exception:pass
    g.wait_for_timeout(4000);print('ventana',g.evaluate("JSON.stringify([tl,cams.map(c=>[c.k.slice(0,30),!!c.b])])"),er);b.close()
