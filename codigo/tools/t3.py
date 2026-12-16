import sys;sys.path.insert(0,'tools')
from h import *
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader']);g=b.new_page(viewport={'width':390,'height':664},has_touch=True,is_mobile=True);er=[];g.on('pageerror',lambda e:er.append(str(e)));g.set_default_timeout(90000)
    g.route('**/fonts.g*/**',lambda r:r.abort());g.goto(f'http://127.0.0.1:{srv.server_port}/');g.wait_for_selector('#boot',state='detached');g.click('#how');g.click('#helpX');g.click('[data-d=calma]');g.click('#go');g.click('#askN');g.wait_for_function("document.body.className=='play'")
    c=g.context.new_cdp_session(g);T=lambda k,pts:c.send('Input.dispatchTouchEvent',{'type':k,'touchPoints':[{'x':x,'y':y,'id':i} for i,x,y in pts]})
    T('touchStart',[(1,90,520)]);T('touchMove',[(1,90,475)]);g.wait_for_timeout(2500);T('touchStart',[(1,90,475),(2,300,300)]);T('touchMove',[(1,90,475),(2,340,310)]);g.wait_for_timeout(2500);g.screenshot(path='/tmp/r.png');T('touchEnd',[]);g.tap('#bCrouch');g.tap('#bLight');g.wait_for_timeout(900);print(g.evaluate("[document.querySelector('#bCrouch').className,document.querySelector('#bLight').className]"));g.tap('#bPause');g.wait_for_timeout(600);g.screenshot(path='/tmp/r2.png');g.tap('#close');print(g.evaluate("document.querySelector('#panel').hidden"),er)
