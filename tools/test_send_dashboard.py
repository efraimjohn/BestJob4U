import asyncio, http.server, threading, functools
from playwright.async_api import async_playwright
ROOT=__import__("pathlib").Path(__file__).resolve().parent.parent; OUT=ROOT/"out"; OUT.mkdir(exist_ok=True)
import os; CH={"executable_path":os.environ["CHROME"]} if os.environ.get("CHROME") else {}
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
s=http.server.ThreadingHTTPServer(("127.0.0.1",8774),functools.partial(Q,directory=str(ROOT/"dist")));threading.Thread(target=s.serve_forever,daemon=True).start()
B="http://127.0.0.1:8774/combined/index.html"
MOCK="""
(()=>{const docs={};const subs=[];let n=0;
const emit=()=>{const ds=Object.entries(docs).map(([id,d])=>({id,exists:true,data:()=>d,metadata:{fromCache:false}}));subs.forEach(f=>f({docs:ds,metadata:{fromCache:false}}));};
const coll={onSnapshot:(f)=>{subs.push(f);setTimeout(emit,50);return()=>{}},add:async d=>{docs['r'+(++n)]=d;emit();},doc:id=>({delete:async()=>{delete docs[id];emit();}})};
const db={collection:()=>coll};const user={isOwner:async()=>true};
window.claude={use:async k=>k==='db'?db:k==='user'?user:null};})();"""
async def quiz(pg,limit=80):
  for st in range(limit):
    await pg.wait_for_timeout(25)
    if "#results" in pg.url: break
    if await pg.query_selector("#cont"): await pg.click("#cont")
    else:
      o=await pg.query_selector_all(".opt"); await o[(st*3+1)%len(o)].click()
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(**CH, args=["--no-sandbox"]); errs=[]
    # friend: no claude -> no Data tab
    c1=await b.new_context(viewport={"width":390,"height":860}); pg=await c1.new_page(); pg.on("pageerror",lambda e:errs.append(str(e)))
    await c1.grant_permissions(["clipboard-read","clipboard-write"])
    await pg.goto(B); await pg.wait_for_selector("#fsearch"); await pg.click(".fopt[data-f=agribusiness]"); await pg.click("#fgo"); await pg.click("#go"); await quiz(pg)
    print("friend sees Data link:",bool(await pg.query_selector("text=Open results dashboard")))
    await pg.click("#sendBtn"); await pg.fill("#sendName","Kuya"); await pg.click("#copyMsg"); await pg.wait_for_timeout(200)
    msg=await pg.evaluate("navigator.clipboard.readText()"); print("message:\n"+msg[:200])
    await pg.screenshot(path=str(OUT/f"v5_send.png"),full_page=True)
    # owner with mock db
    c2=await b.new_context(viewport={"width":390,"height":860}); await c2.add_init_script(MOCK); pg2=await c2.new_page(); pg2.on("pageerror",lambda e:errs.append(str(e)))
    await pg2.goto("http://127.0.0.1:8774/data/index.html"); await pg2.wait_for_selector("#paste", timeout=5000); print("owner dashboard opens: True")
    await pg2.fill("#paste",msg+"\n\n"+msg); await pg2.click("#addRes"); await pg2.wait_for_timeout(600)
    print("rows:",len(await pg2.query_selector_all(".dtable tbody tr")),"| msg:",await pg2.text_content("#addMsg"))
    print("stat:",await pg2.eval_on_selector_all(".stat b","e=>e.map(x=>x.textContent)"))
    await pg2.screenshot(path=str(OUT/f"v5_dash.png"),full_page=True)
    print("sw",await pg2.evaluate("document.documentElement.scrollWidth"))
    await pg2.click("[data-del]"); await pg2.wait_for_timeout(300); print("after delete rows:",len(await pg2.query_selector_all(".dtable tbody tr")))
    print("errors:",errs or "none"); await b.close()
asyncio.run(main())
