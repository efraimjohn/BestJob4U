# All jobs (browse) view: every version lists all roles sorted by demand, search + filters work, rows expand with Find jobs.
import asyncio, http.server, threading, functools, os
from playwright.async_api import async_playwright
ROOT=__import__("pathlib").Path(__file__).resolve().parent.parent; OUT=ROOT/"out"; OUT.mkdir(exist_ok=True)
CH={"executable_path":os.environ["CHROME"]} if os.environ.get("CHROME") else {}
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
s=http.server.ThreadingHTTPServer(("127.0.0.1",8787),functools.partial(Q,directory=str(ROOT/"dist")));threading.Thread(target=s.serve_forever,daemon=True).start()
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(**CH,args=["--no-sandbox"]); errs=[]
    for v,q in [("tourism","cabin"),("agri","farm"),("tech","backend")]:
      pg=await b.new_page(viewport={"width":390,"height":844}); pg.on("pageerror",lambda e:errs.append(str(e)))
      await pg.goto(f"http://127.0.0.1:8787/{v}/index.html#jobs"); await pg.wait_for_selector("#blist li")
      n=await pg.locator("#blist > li").count(); first=await pg.text_content("#blist li .t")
      await pg.click("[data-bf=abroad]"); ab=await pg.locator("#blist > li").count()
      await pg.click("[data-bf=all]"); await pg.fill("#bq",q); await pg.wait_for_timeout(100); hits=await pg.locator("#blist > li").count()
      await pg.click("#blist .rowbtn"); links=await pg.locator("#blist .fj a").count()
      sw=await pg.evaluate("document.documentElement.scrollWidth")
      print(v,"| rows",n,"| first:",first,"| abroad",ab,f"| '{q}'",hits,"| links",links,"| sw",sw)
      if v=="tourism":
        await pg.fill("#bq",""); await pg.wait_for_timeout(100); await pg.screenshot(path=str(OUT/"browse_tourism.png"))
    print("errors:",errs or "none"); await b.close()
asyncio.run(main())
