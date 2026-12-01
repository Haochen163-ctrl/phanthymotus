import json,subprocess
from pathlib import Path
from playwright.sync_api import sync_playwright,expect
out=Path(__file__).parent
checks=[]
def mode(m):
 subprocess.run(['wsl','-d','Ubuntu-22.04','--','docker','exec','integration-424-392','bash','-lc','echo '+m+' > /tmp/jpeg-mode'],check=True,capture_output=True)
with sync_playwright() as p:
 b=p.chromium.launch(channel='msedge',headless=True)
 page=b.new_page(ignore_https_errors=True,viewport={'width':1400,'height':1000})
 errors=[];page.on('pageerror',lambda e: errors.append(str(e)))
 page.goto('https://localhost:18440/')
 page.locator('#login-token-input').fill('integration-local-only');page.locator('#login-btn').click()
 page.locator('#app').wait_for(state='visible');checks.append('full application login')
 page.evaluate("""async()=>{const post=(p,d)=>fetch(p,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(d)}).then(r=>r.json());await post('/api/canvas/claim-edit',{session_id:'integration'});await post('/api/canvas/layout',{session_id:'integration',cards:[{id:'software',mcpId:'software-test',toolName:'synthetic',topicOut:['png','jpeg','depth','fields'].map(n=>({topic:'/pr424/'+n}))}]});}""")
 page.locator('.mode-toggle-btn[data-mode="monitor"]').click();checks.append('normal Monitor navigation')
 a=page.locator('[data-topic="/pr424/jpeg"]');png=page.locator('[data-topic="/pr424/png"]')
 page.wait_for_function("document.querySelector('[data-topic=\"/pr424/png\"] img')?.naturalWidth===320")
 page.wait_for_timeout(11000);expect(a.locator('.monitor-card-empty')).to_be_visible();checks.append('PNG via ROS/Core/WS; JPEG initial waiting')
 mode('start');expect(a.locator('.monitor-card-empty')).to_be_hidden(timeout=10000)
 mode('stop');page.wait_for_timeout(11000);expect(a.locator('.monitor-video-stale')).to_be_visible();assert a.locator('img').evaluate('(e)=>e.naturalWidth')==320
 page.screenshot(path=str(out/'stale.png'),full_page=True);checks.append('stale after 10s; last good frame retained; PNG coexists')
 mode('bad');page.wait_for_timeout(11000);expect(a.locator('.monitor-video-stale')).to_be_visible();checks.append('corrupt frames do not renew freshness')
 mode('start');expect(a.locator('.monitor-video-stale')).to_be_hidden(timeout=10000)
 page.locator('[data-topic="/pr424/fields"] [data-mode="kv"]').click()
 for keys in [['status','measurement.min','measurement.max'],['status','measurement.min'],['status','measurement'],['status','measurement.max']]:
  page.wait_for_function("expected=>JSON.stringify([...document.querySelectorAll('[data-topic=\"/pr424/fields\"] .kv-key')].map(e=>e.textContent).sort())===JSON.stringify(expected.sort())",arg=keys,timeout=20000)
 checks.append('parent replacement and unrelated field retention')
 page.wait_for_function("()=>{const c=document.querySelector('[data-topic=\"/pr424/depth\"] canvas');return c&&c.getContext('2d').getImageData(0,0,1,1).data[3]===255}")
 checks.append('depth regression')
 page.reload();page.locator('.mode-toggle-btn[data-mode="monitor"]').click();page.wait_for_function("document.querySelector('[data-topic=\"/pr424/jpeg\"] img')?.naturalWidth===320")
 checks.append('full page refresh');page.screenshot(path=str(out/'recovered.png'),full_page=True)
 (out/'browser.json').write_text(json.dumps({'checks':checks,'pageErrors':errors},indent=2));assert not errors,errors
 b.close()
