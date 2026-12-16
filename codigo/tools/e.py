import sys;sys.path.insert(0,'tools')
from h import *
with sync_playwright() as p:
    g=page(p);print(g.evaluate("document.querySelector('#boot')?.textContent"));print('\n'.join(g.errs)[:1800]);print(g.evaluate("window.T?[T.ren.info.render.triangles]:0"))
