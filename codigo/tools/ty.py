import sys;sys.path.insert(0,'tools')
from h import *
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--use-fake-ui-for-media-stream','--use-fake-device-for-media-stream','--use-file-for-fake-video-capture=/tmp/cam.mjpeg']);c=b.new_context(viewport={'width':390,'height':760},has_touch=True,is_mobile=True)
    g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)));g.set_default_timeout(90000);g.route('**/fonts.g*/**',lambda r:r.abort())
    g.add_init_script("window.__TEST=window.__ASK=1;Object.defineProperty(Navigator.prototype,'vibrate',{value:undefined});Object.defineProperty(HTMLInputElement.prototype,'switch',{value:true,configurable:true});window.sw=0;document.addEventListener('change',e=>{if(e.target.matches?.('.hx input')&&e.isTrusted)sw++},true)")
    U=f'http://127.0.0.1:{srv.server_port}/';g.goto(U);g.wait_for_function('window.T');g.tap('#immB');g.tap('#tVi');g.wait_for_timeout(200);print(g.inner_text('#camS')[:60],'toques',g.evaluate('sw'));g.tap('#tCam');g.wait_for_timeout(250);g.screenshot(path='/tmp/y0.png');g.wait_for_timeout(5000);print(g.inner_text('#camS'));g.screenshot(path='/tmp/y1.png');g.tap('#immX');g.tap('#go');g.wait_for_function("T.mode=='play'");g.evaluate("T.G.wakeT=1e9;sw=0")
    r=[]
    for s in('#bLight','#bLight','#bCrouch'):g.tap(s);g.wait_for_timeout(150);r.append(g.evaluate("[T.G.light,T.G.crouch,sw]"))
    print('botones',r);g.evaluate("T.G.light=true;T.G.crouch=false");g.wait_for_timeout(300);g.screenshot(path='/tmp/y2.png')
    h=c.new_page();h.set_default_timeout(90000);h.route('**/fonts.g*/**',lambda r:r.abort());h.route('**/marco.html',lambda r:r.fulfill(content_type='text/html',body='<body style="margin:0"><iframe src="/" style="border:0;width:390px;height:760px"></iframe>'));h.add_init_script("window.__TEST=window.__ASK=1")
    h.goto(U+'marco.html');f=h.frame_locator('iframe');f.locator('#boot').wait_for(state='detached');f.locator('#go').tap();h.wait_for_timeout(300);h.screenshot(path='/tmp/y3.png');f.locator('#askN').tap();h.wait_for_timeout(1500);print('marco: juega',h.frames[1].evaluate("T.mode"),er)
