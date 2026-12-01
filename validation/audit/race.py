from pathlib import Path
import json
from playwright.sync_api import sync_playwright
out=Path(__file__).parent
with sync_playwright() as p:
 b=p.chromium.launch(channel='msedge',headless=True);page=b.new_page(ignore_https_errors=True,viewport={'width':1400,'height':1000})
 page.add_init_script("""window.sockets=[];const WS=WebSocket;window.WebSocket=class extends WS{constructor(...a){super(...a);sockets.push(this)}};window.urls=new Set();const c=URL.createObjectURL.bind(URL),r=URL.revokeObjectURL.bind(URL);URL.createObjectURL=b=>{const u=c(b);urls.add(u);return u};URL.revokeObjectURL=u=>{urls.delete(u);r(u)};""")
 page.route('**/js/monitor-dashboard.js',lambda route: route.fulfill(response=route.fetch(),body=route.fetch().text()+"\nexport const audit={cards:_cards,replace:_createCard};"))
 page.goto('https://localhost:18440/');page.locator('#login-token-input').fill('integration-local-only');page.locator('#login-btn').click();page.locator('#app').wait_for(state='visible');page.evaluate("""async()=>{const post=(p,d)=>fetch(p,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(d)}).then(r=>r.json());await post('/api/canvas/claim-edit',{session_id:'audit'});await post('/api/canvas/layout',{session_id:'audit',cards:[{id:'software',mcpId:'software-test',toolName:'synthetic',topicOut:['png','jpeg'].map(n=>({topic:'/pr424/'+n}))}]});}""");page.locator('.mode-toggle-btn[data-mode="monitor"]').click()
 page.wait_for_function("document.querySelector('[data-topic=\"/pr424/jpeg\"] img')?.naturalWidth===320")
 page.evaluate("""async()=>{
 const {audit}=await import('/js/monitor-dashboard.js');const old=audit.cards.get('/pr424/jpeg');window.oldCard=old;window.oldSocket=old.ws;
 const original=HTMLImageElement.prototype.cloneNode;window.delayed=[];
 HTMLImageElement.prototype.cloneNode=function(...args){const img=original.apply(this,args);const add=Object.getOwnPropertyDescriptor(HTMLImageElement.prototype,'src');Object.defineProperty(img,'src',{get(){return add.get.call(this)},set(u){window.delayed.push({img,u,load:this.onload,error:this.onerror});}});return img};
 window.restore=()=>HTMLImageElement.prototype.cloneNode=original;
 }""")
 # Actual ROS frames reach Core and the real browser renderer; hold a decode completion.
 page.wait_for_function('delayed.length>0')
 page.evaluate("""async()=>{const {audit}=await import('/js/monitor-dashboard.js');audit.replace('/pr424/jpeg','image/jpeg',null,0,0,1,2,'log');window.successor=audit.cards.get('/pr424/jpeg');restore();for(const d of delayed){d.load?.();d.error?.();}if(audit.cards.get('/pr424/jpeg')!==successor)throw Error('old callback replaced successor');if(oldSocket.readyState<2)throw Error('old socket open');}""")
 page.wait_for_function("document.querySelector('[data-topic=\"/pr424/jpeg\"] img')?.naturalWidth===320")
 assert page.locator('.monitor-card[data-topic="/pr424/jpeg"]').count()==1
 page.locator('.mode-toggle-btn[data-mode="configure"]').click()
 page.wait_for_function("sockets.filter(s=>s.url.includes('/ws/bus/')).every(s=>s.readyState===3)&&urls.size===0")
 (out/'race.json').write_text(json.dumps({'actualRosFrameDecodeHeld':True,'sameTopicReplacement':True,'savedOldLoadAndErrorCallbacksInvoked':True,'successorDecodedRealJpeg':True,'oldSocketClosed':True,'allUrlsReleased':True,'method':'test-only export appended by Playwright; full app unchanged; clone src held deterministically'}))
 b.close()
