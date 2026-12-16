import sys;sys.path.insert(0,'tools')
from h import *
with sync_playwright() as p:
    g=page(p);g.set_default_timeout(40000)
    print(g.evaluate("(()=>{try{const t=performance.now();T.A.start();return performance.now()-t}catch(e){return e.message+e.stack.slice(0,300)}})()"),g.errs)
    print(g.evaluate("(()=>{try{T.newGame();return 1}catch(e){return e.message+e.stack.slice(0,300)}})()"))
