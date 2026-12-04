import asyncio, http.server, threading, functools
from playwright.async_api import async_playwright
ROOT=__import__("pathlib").Path(__file__).resolve().parent.parent; OUT=ROOT/"out"; OUT.mkdir(exist_ok=True)
import os; CH={"executable_path":os.environ["CHROME"]} if os.environ.get("CHROME") else {}
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
s=http.server.ThreadingHTTPServer(("127.0.0.1",8773),functools.partial(Q,directory=str(ROOT/"dist/combined")));threading.Thread(target=s.serve_forever,daemon=True).start()
B="http://127.0.0.1:8773/index.html"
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
    c1=await b.new_context(viewport={"width":390,"height":860}); pg=await c1.new_page(); pg.on("pageerror",lambda e:errs.append(str(e)))
    await pg.goto(B); await pg.wait_for_selector("#fsearch")
    await pg.click(".fopt[data-f=tourism_hospitality]"); await pg.click("#fgo"); await pg.click("#go"); await quiz(pg)
    top_a=await pg.eval_on_selector_all("ol.list li .t","e=>e.map(x=>x.textContent)")
    await pg.goto(B+"#settings"); await pg.click(".fopt[data-f=agribusiness]"); await pg.click("#go"); await quiz(pg,12)
    await pg.goto(B+"#settings"); await pg.click("#mkCode"); code=await pg.input_value("#codeTxt")
    print("code len",len(code),code[:60]+"…")
    await pg.screenshot(path=str(OUT/f"v4_settings.png"),full_page=True)
    c2=await b.new_context(viewport={"width":390,"height":860}); pg2=await c2.new_page(); pg2.on("pageerror",lambda e:errs.append(str(e)))
    await pg2.goto(B); await pg2.wait_for_selector("#fsearch"); await pg2.click("text=I have a save code")
    await pg2.fill("#codeIn",code); await pg2.click("#ldCode"); await pg2.wait_for_timeout(1200)
    print("after load url",pg2.url.split('#')[1],"| chip:",await pg2.text_content(".fieldchip .chip") if await pg2.query_selector(".fieldchip") else "-")
    await pg2.goto(B+"#settings"); await pg2.wait_for_selector("#slist"); print("statuses:",await pg2.eval_on_selector_all("#slist small","e=>e.map(x=>x.textContent.slice(-22))"))
    await pg2.click("#slist .fopt[data-f=tourism_hospitality]"); await pg2.wait_for_timeout(300); await pg2.goto(B+"#results"); await pg2.wait_for_timeout(400)
    top_b=await pg2.eval_on_selector_all("ol.list li .t","e=>e.map(x=>x.textContent)")
    print("same tourism top10 after load:",top_a==top_b, len(top_b))
    await pg2.goto(B+"#settings"); await pg2.fill("#codeIn","garbage"); await pg2.click("#ldCode"); await pg2.wait_for_timeout(200); print("bad code msg:",await pg2.text_content("#ldMsg"))
    print("errors:",errs or "none"); await b.close()
asyncio.run(main())
