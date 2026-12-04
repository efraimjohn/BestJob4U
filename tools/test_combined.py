import asyncio, http.server, threading, functools, json
from playwright.async_api import async_playwright
ROOT=__import__("pathlib").Path(__file__).resolve().parent.parent; OUT=ROOT/"out"; OUT.mkdir(exist_ok=True)
import os; CH={"executable_path":os.environ["CHROME"]} if os.environ.get("CHROME") else {}
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
s=http.server.ThreadingHTTPServer(("127.0.0.1",8771),functools.partial(Q,directory=str(ROOT/"dist/combined")));threading.Thread(target=s.serve_forever,daemon=True).start()
B="http://127.0.0.1:8771/index.html"
async def run_quiz(pg, name, shot):
    steps=0
    while steps<80:
        await pg.wait_for_timeout(30)
        if "#results" in pg.url: break
        if await pg.query_selector("#cont"): await pg.click("#cont")
        else:
            o=await pg.query_selector_all(".opt")
            if not o: break
            await o[(steps*3+1)%len(o)].click()
        if steps==6 and shot: await pg.screenshot(path=str(OUT/f"v3_{name}_quiz.png"))
        steps+=1
    await pg.wait_for_timeout(300); return steps
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(**CH, args=["--no-sandbox"])
    errs=[]
    for w,name in [(390,"phone"),(1280,"desk")]:
      ctx=await b.new_context(viewport={"width":w,"height":860}); pg=await ctx.new_page()
      pg.on("pageerror",lambda e:errs.append(str(e)))
      # old v2 save should migrate into Computing
      await pg.goto(B); await pg.evaluate("localStorage.setItem('bestjob4u.v2', JSON.stringify({answers:[{qid:'ctx_years',opt:3}],done:false,last:null,savedAt:1}))")
      await pg.reload(); await pg.wait_for_timeout(600)
      print(name,"migrated -> resume card:",bool(await pg.query_selector("#resume")),"| chip:",await pg.text_content(".fieldchip .chip"))
      # fresh user -> picker
      await pg.evaluate("localStorage.clear()"); await pg.reload(); await pg.wait_for_selector("#fsearch")
      await pg.fill("#fsearch","bstm"); await pg.wait_for_timeout(100)
      print(" search bstm ->",await pg.eval_on_selector_all("#flist .fopt b","e=>e.map(x=>x.textContent)"))
      await pg.fill("#fsearch","agriculture"); await pg.wait_for_timeout(100)
      print(" search agriculture ->",await pg.eval_on_selector_all("#flist .fopt b","e=>e.map(x=>x.textContent)"),"| note:",bool(await pg.query_selector("text=Plain BS Agriculture")))
      await pg.fill("#fsearch","hospitality"); await pg.wait_for_timeout(100)
      print(" search hospitality ->",await pg.eval_on_selector_all("#flist .fopt b","e=>e.map(x=>x.textContent)"))
      if name=="phone": await pg.screenshot(path=str(OUT/f"v3_{name}_picker.png"))
      await pg.fill("#fsearch",""); await pg.click("#flist .fopt[data-f=tourism_hospitality]"); await pg.click("#fgo")
      await pg.wait_for_selector("#go"); print(" start h1:",await pg.text_content("#v-quiz h1"))
      if name=="phone": await pg.screenshot(path=str(OUT/f"v3_{name}_start.png"))
      await pg.click("#go"); n=await run_quiz(pg,name,name=="phone")
      rows=await pg.query_selector_all("ol.list li")
      print(" tourism steps",n,"rows",len(rows),"top3:",await pg.eval_on_selector_all("ol.list li .t","e=>e.slice(0,3).map(x=>x.textContent)"))
      await pg.click("#fbtn"); await pg.click("button.chip[data-v='Abroad']"); await pg.wait_for_timeout(100)
      print(" abroad filter rows:",len(await pg.query_selector_all("ol.list li")))
      await pg.click(".chip.x"); await pg.click("#fbtn")
      await pg.click("ol.list li:nth-child(1) .rowbtn"); await pg.click("ol.list li:nth-child(1) .rowbtn")
      await pg.screenshot(path=str(OUT/f"v3_{name}_results_tour.png"),full_page=True)
      print(" sw",await pg.evaluate("document.documentElement.scrollWidth"),"vs",w)
      # switch via settings to agri, then back keeps tourism result
      await pg.goto(B+"#settings"); await pg.wait_for_selector("#slist")
      print(" settings shows:",await pg.eval_on_selector_all("#slist small","e=>e.map(x=>x.textContent.slice(-20))"))
      if name=="phone": await pg.screenshot(path=str(OUT/f"v3_{name}_settings.png"))
      await pg.click("#slist .fopt[data-f=agribusiness]"); await pg.wait_for_selector("#go")
      await pg.click("#go"); n=await run_quiz(pg,name,False)
      print(" agri steps",n,"top3:",await pg.eval_on_selector_all("ol.list li .t","e=>e.slice(0,3).map(x=>x.textContent)"))
      await pg.screenshot(path=str(OUT/f"v3_{name}_results_agri.png"),full_page=True)
      await pg.goto(B+"#settings"); await pg.wait_for_selector("#slist"); await pg.click("#slist .fopt[data-f=tourism_hospitality]"); await pg.wait_for_timeout(300)
      print(" back to tourism, last result card:",bool(await pg.query_selector("text=Last result")))
      await pg.goto(B); await pg.wait_for_timeout(600); print(" return visit opens:",pg.url.split('#')[-1],"| rows:",len(await pg.query_selector_all("ol.list li")))
      for v in ["about","roadmap"]:
        await pg.goto(B+"#"+v); await pg.wait_for_timeout(200)
        print(" ",v,await pg.text_content(f"#v-{v} h1"),"| sw",await pg.evaluate("document.documentElement.scrollWidth"))
      # tech still works
      await pg.goto(B+"#settings"); await pg.wait_for_selector("#slist"); await pg.click("#slist .fopt[data-f=computing]"); await pg.wait_for_selector("#go")
      await pg.click("#go"); n=await run_quiz(pg,name,False); print(" computing steps",n,"rows",len(await pg.query_selector_all("ol.list li")))
      print(" header width ok:",await pg.evaluate("document.querySelector('header').scrollWidth<=innerWidth"))
      await ctx.close()
    print("page errors:",errs or "none")
    await b.close()
asyncio.run(main())
