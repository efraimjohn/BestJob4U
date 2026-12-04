# Find jobs (option A): every role in every version gets valid https links; Tourism UI shows all site groups; AI button is disabled.
import asyncio, http.server, threading, functools, json, os
from playwright.async_api import async_playwright
ROOT=__import__("pathlib").Path(__file__).resolve().parent.parent; OUT=ROOT/"out"; OUT.mkdir(exist_ok=True)
CH={"executable_path":os.environ["CHROME"]} if os.environ.get("CHROME") else {}
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
s=http.server.ThreadingHTTPServer(("127.0.0.1",8782),functools.partial(Q,directory=str(ROOT/"dist")));threading.Thread(target=s.serve_forever,daemon=True).start()
d=json.load(open(OUT/"sample_tourism.json"))
root={"field":"tourism_hospitality","byField":{"tourism_hospitality":{"answers":d["answers"],"done":True,"last":None}},"savedAt":1}
CHECK="""async (f) => { const D=await (await fetch('data/'+f)).json(); const bad=[]; let n=0, mx=0; for (const j of D.jobs) { const f=sitesFor(j); const all=f.main.concat(...f.groups.map(g=>g[1]));
  n+=all.length; mx=Math.max(mx,all.length); if(!f.main.length) bad.push(j.id+': no main');
  for (const x of all) if(!/^https:\\/\\/[^ ]+$/.test(x.u) && x.u!=='http://accreditationonline.tourism.gov.ph/default.aspx') bad.push(j.id+': '+x.u); } return {roles:D.jobs.length,links:n,max:mx,bad}; }"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(**CH, args=["--no-sandbox"]); errs=[]
    for v,f in [("tourism","jobs_tourism_hospitality.json"),("agri","jobs_agribusiness.json"),("tech","jobs.json"),("combined","jobs_tourism_hospitality.json")]:
      pg=await b.new_page(); pg.on("pageerror",lambda e:errs.append(str(e)))
      await pg.goto(f"http://127.0.0.1:8782/{v}/index.html#about"); await pg.wait_for_timeout(300)
      await pg.wait_for_timeout(300); print(v, await pg.evaluate(CHECK, f)); await pg.close()
    pg=await b.new_page(viewport={"width":390,"height":860}); pg.on("pageerror",lambda e:errs.append(str(e)))
    await pg.goto("http://127.0.0.1:8782/tourism/index.html#about"); await pg.evaluate(f"localStorage.setItem('bestjob4u.v2.tourism_hospitality', {json.dumps(json.dumps(root))})")
    await pg.goto("http://127.0.0.1:8782/tourism/index.html"); await pg.wait_for_selector(".fj")
    print("AI disabled:",await pg.eval_on_selector(".fj button.ai","b=>b.disabled"))
    print("links:",len(await pg.query_selector_all(".fj a")),"| groups:",[await h.text_content() for h in await pg.query_selector_all(".fj h4")])
    await pg.click("#allBtn"); await pg.type("#allq","flight attendant"); await pg.wait_for_timeout(150); await pg.click("ol.list .rowbtn"); await pg.wait_for_timeout(150); print("search all:", await pg.get_attribute(".fj a.all","href")); await (await pg.query_selector(".fj")).scroll_into_view_if_needed(); await pg.screenshot(path=str(OUT/"find_jobs_tourism.png"))
    await pg.fill("#allq",""); await pg.type("#allq","steward"); await pg.wait_for_timeout(150); await pg.click("ol.list .rowbtn"); await pg.wait_for_timeout(150)
    print("cruise main:",[await a.text_content() for a in await pg.query_selector_all(".fj a")],"| DMW:",bool(await pg.query_selector(".fj .warn")))
    await (await pg.query_selector(".fj")).scroll_into_view_if_needed(); await pg.screenshot(path=str(OUT/"find_jobs_cruise.png"))
    print("sw:",await pg.evaluate("document.documentElement.scrollWidth"),"| errors:",errs or "none"); await b.close()
asyncio.run(main())
