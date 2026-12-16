import sys;sys.path.insert(0,'tools')
from h import *
with sync_playwright() as p:
    for perm in(1,0):
        b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--use-fake-device-for-media-stream']+(['--use-fake-ui-for-media-stream'] if perm else ['--deny-permission-prompts']))
        c=b.new_context(viewport={'width':390,'height':740},has_touch=True,is_mobile=True);g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)));g.set_default_timeout(120000);g.route('**/fonts.g*/**',lambda r:r.abort())
        # teléfono simulado con flash
        g.add_init_script("window.__TEST=window.__ASK=1;window.tl=[];const gm=navigator.mediaDevices.getUserMedia.bind(navigator.mediaDevices);navigator.mediaDevices.getUserMedia=c=>gm({audio:false,video:c.video.facingMode?.exact?true:c.video});const P=MediaStreamTrack.prototype,ac=P.applyConstraints;P.getCapabilities=()=>({torch:true});P.applyConstraints=function(c){if(c?.advanced?.[0]&&'torch'in c.advanced[0]){tl.push(c.advanced[0].torch);return Promise.resolve()}return ac.call(this,c)}")
        g.goto(f'http://127.0.0.1:{srv.server_port}/');g.wait_for_function('window.T');g.click('#go');g.screenshot(path=f'/tmp/ask{perm}.png');g.click('#askY');g.wait_for_function("!document.querySelector('#askN').hidden");print(perm,g.inner_text('#askS'),g.evaluate('tl'));g.screenshot(path=f'/tmp/askb{perm}.png');g.click('#askN');g.wait_for_function("T.mode=='play'")
        if perm:
            g.evaluate("tl.length=0;T.G.wakeT=T.G.hv=1e9;Object.assign(T.P,{x:2.05,z:1.6,yaw:0});T.G.ev=9;T.G.lw=-99")
            for _ in range(115):g.evaluate("T.step(.05);T.mirrorStep(.05)");g.wait_for_timeout(50)
            g.wait_for_timeout(900);print('ventana',g.evaluate("[tl,!!T.MI.stream]"))
            g.evaluate("Object.assign(T.P,{x:19.2,z:3.75,yaw:Math.PI,pitch:0})")
            for _ in range(30):g.evaluate("T.frame(performance.now());T.mirrorStep(.05)");g.wait_for_timeout(60)
            print('espejo',g.evaluate("[!!T.MI.stream,T.MI.fa]"))
        print(er);b.close()
