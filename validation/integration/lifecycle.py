from pathlib import Path
import json
from playwright.sync_api import sync_playwright
out=Path(__file__).parent
with sync_playwright() as p:
 b=p.chromium.launch(channel='msedge',headless=True);page=b.new_page(ignore_https_errors=True,viewport={'width':1400,'height':1000})
 page.add_init_script("""window.sockets=[];const WS=WebSocket;window.WebSocket=class extends WS{constructor(...a){super(...a);sockets.push(this)}};window.urls=new Set();const c=URL.createObjectURL.bind(URL),r=URL.revokeObjectURL.bind(URL);URL.createObjectURL=b=>{const u=c(b);urls.add(u);return u};URL.revokeObjectURL=u=>{urls.delete(u);r(u)};""")
 page.goto('https://localhost:18440/');page.locator('#login-token-input').fill('integration-local-only');page.locator('#login-btn').click();page.locator('.mode-toggle-btn[data-mode="monitor"]').click()
 page.wait_for_function("document.querySelector('[data-topic=\"/pr424/jpeg\"] img')?.naturalWidth===320")
 n=page.evaluate('sockets.length');page.evaluate("sockets.filter(s=>s.url.includes('/ws/bus/')).forEach(s=>s.close())")
 page.wait_for_function('n=>sockets.length>n',arg=n,timeout=15000)
 page.wait_for_function("sockets.some(s=>s.url.includes('/ws/bus/')&&s.readyState===1)")
 page.locator('.mode-toggle-btn[data-mode="configure"]').click()
 page.wait_for_function("sockets.filter(s=>s.url.includes('/ws/bus/')).every(s=>s.readyState===3)&&urls.size===0")
 (out/'lifecycle.json').write_text(json.dumps({'websocketReconnect':True,'normalNavigationDeactivate':True,'busSocketsClosed':True,'blobUrlsReleased':True}))
 b.close()

