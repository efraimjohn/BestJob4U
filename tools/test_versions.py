import asyncio, http.server, threading, functools
from playwright.async_api import async_playwright
ROOT=__import__("pathlib").Path(__file__).resolve().parent.parent; OUT=ROOT/"out"; OUT.mkdir(exist_ok=True)
import os; CH={"executable_path":os.environ["CHROME"]} if os.environ.get("CHROME") else {}
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
s=http.server.ThreadingHTTPServer(("127.0.0.1",8776),functools.partial(Q,directory=str(ROOT/"dist")));threading.Thread(target=s.serve_forever,daemon=True).start()
async def quiz(pg):
  for st in range(90):
    await pg.wait_for_timeout(25)
    if "#results" in pg.url: break
    if await pg.query_selector("#cont"): await pg.click("#cont")
    else:
      o=await pg.query_selector_all(".opt"); await o[(st*3+1)%len(o)].click()
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(**CH, args=["--no-sandbox"]); errs=[]
    ctx=await b.new_context(viewport={"width":390,"height":860},color_scheme="dark")
    for v in ["tourism","agri","tech"]:
      pg=await ctx.new_page(); pg.on("pageerror",lambda e:errs.append(v+": "+str(e)))
      U=f"http://127.0.0.1:8776/{v}/index.html"
      await pg.goto(U); await pg.wait_for_selector("#go")
      acc=await pg.evaluate("getComputedStyle(document.querySelector('#go')).backgroundColor")
      print(v,"| picker:",bool(await pg.query_selector("#fsearch")),"| chip:",bool(await pg.query_selector(".fieldchip")),"| btn:",acc,"| h1:",await pg.text_content("#v-quiz h1"))
      await pg.screenshot(path=str(OUT/f"ver_{v}_start.png"))
      await pg.click("#go"); await quiz(pg)
      print("  results rows:",len(await pg.query_selector_all("ol.list li")),"| top1:",await pg.text_content("ol.list li .t"))
      await pg.goto(U); await pg.wait_for_timeout(600)
      print("  reload opens:",pg.url.split('#')[-1] if '#' in pg.url else '(none)',"| rows:",len(await pg.query_selector_all("ol.list li")))
      await pg.goto(U+"#settings"); await pg.wait_for_timeout(300)
      print("  settings field section:",bool(await pg.query_selector("#slist")))
      await pg.goto(U+"#results"); await pg.wait_for_timeout(300); await pg.click("#redo"); await pg.wait_for_timeout(300)
      print("  retake ->",pg.url.split('#')[-1],"| question shown:",bool(await pg.query_selector(".opt")))
      print("  sw:",await pg.evaluate("document.documentElement.scrollWidth"))
      await pg.close()
    # combined app: first load picker; done -> reload opens results
    pg=await ctx.new_page(); pg.on("pageerror",lambda e:errs.append("app: "+str(e)))
    await pg.goto("http://127.0.0.1:8776/combined/index.html"); await pg.wait_for_selector("#fsearch")
    await pg.click(".fopt[data-f=tourism_hospitality]"); await pg.click("#fgo"); await pg.click("#go"); await quiz(pg)
    await pg.goto("http://127.0.0.1:8776/combined/index.html"); await pg.wait_for_timeout(600)
    print("combined reload opens:",pg.url.split('#')[-1] if '#' in pg.url else '(none)')
    print("errors:",errs or "none"); await b.close()
asyncio.run(main())
