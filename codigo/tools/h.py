import http.server,threading,functools
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/terror/site'));threading.Thread(target=srv.serve_forever,daemon=True).start()
def page(p,w=390,h=780):
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required']);g=b.new_page(viewport={'width':w,'height':h},has_touch=True);g.errs=[]
    g.on('pageerror',lambda e:g.errs.append(str(e)));g.on('console',lambda m:m.type in('error','warning') and 'GPU stall' not in m.text and 'fonts.g' not in m.text and g.errs.append(m.text[:300]))
    g.add_init_script('window.__TEST=1');g.route('**/fonts.g*/**',lambda r:r.abort());g.goto(f'http://127.0.0.1:{srv.server_port}/');g.wait_for_function('window.T||document.querySelector("#boot")?.textContent.startsWith("No")',timeout=90000);return g
def shot(g,f):
    g.evaluate('T.frame(performance.now());T.ren.render(T.scene,T.cam)');open(f,'wb').write(__import__('base64').b64decode(g.evaluate("(T.ren.render(T.scene,T.cam),document.querySelector('#c').toDataURL('image/jpeg',.9))").split(',')[1]))
