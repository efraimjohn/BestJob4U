# "See all N ranked" (option B): full ranked list with search, back to top 10. Uses out/sample_tourism.json from tools/sample_persona.js.
import asyncio, http.server, threading, functools, json, os
from playwright.async_api import async_playwright
ROOT=__import__("pathlib").Path(__file__).resolve().parent.parent; OUT=ROOT/"out"
CH={"executable_path":os.environ["CHROME"]} if os.environ.get("CHROME") else {}
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
s=http.server.ThreadingHTTPServer(("127.0.0.1",8781),functools.partial(Q,directory=str(ROOT/"dist/tourism")));threading.Thread(target=s.serve_forever,daemon=True).start()
d=json.load(open(OUT/"sample_tourism.json"))
root={"field":"tourism_hospitality","byField":{"tourism_hospitality":{"answers":d["answers"],"done":True,"last":None}},"savedAt":1}
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(**CH, args=["--no-sandbox"]); errs=[]
    pg=await b.new_page(viewport={"width":390,"height":860},color_scheme="dark"); pg.on("pageerror",lambda e:errs.append(str(e)))
    await pg.goto("http://127.0.0.1:8781/index.html#about"); await pg.evaluate(f"localStorage.setItem('bestjob4u.v2.tourism_hospitality', {json.dumps(json.dumps(root))})")
    await pg.goto("http://127.0.0.1:8781/index.html"); await pg.wait_for_selector("#allBtn")
    print("top10 rows:",len(await pg.query_selector_all("ol.list .rowbtn")),"| button:",await pg.text_content("#allBtn"))
    await pg.click("#allBtn"); await pg.wait_for_timeout(200)
    print("all rows:",len(await pg.query_selector_all("ol.list .rowbtn")),"| h1:",await pg.text_content("#v-results h1"))
    await pg.screenshot(path=str(OUT/"see_all.png"))
    await pg.type("#allq","hotel"); await pg.wait_for_timeout(200)
    print("search 'hotel' rows:",len(await pg.query_selector_all("ol.list .rowbtn")),"| still focused:",await pg.evaluate("document.activeElement.id"))
    await pg.click("ol.list .rowbtn"); await pg.wait_for_timeout(150); print("row expands:",bool(await pg.query_selector("ol.list .det")))
    await pg.click("#allBtn"); await pg.wait_for_timeout(200)
    print("back rows:",len(await pg.query_selector_all("ol.list .rowbtn")),"| h1:",await pg.text_content("#v-results h1"))
    print("sw:",await pg.evaluate("document.documentElement.scrollWidth"))
    print("errors:",errs or "none"); await b.close()
asyncio.run(main())
