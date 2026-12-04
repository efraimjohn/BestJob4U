"""Build a single-file HTML of a dedicated version (engine + data inlined), e.g. for sending as a file.
Usage: python3 tools/build_single.py tourism   -> dist/single/BestJob4U-Tourism.html
Run tools/build_versions.py first. Never edit the output by hand."""
import sys, json, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
v = sys.argv[1] if len(sys.argv) > 1 else "tourism"
src = ROOT / "dist" / v
html = (src / "index.html").read_text()
eng = (src / "engine.js").read_text()
data = {f"data/{p.name}": json.loads(p.read_text()) for p in sorted((src / "data").glob("*.json"))}
tag = '<script src="engine.js"></script>'
assert tag in html
emb = "<script>window.EMBED=" + json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + ";</script>\n"
html = html.replace(tag, emb + "<script>\n" + eng.replace("</script", "<\\/script") + "\n</script>")
old = "fetch(f.jobs).then(r => r.json()), fetch(f.qs).then(r => r.json())"
assert old in html
html = html.replace(old, "(window.EMBED && EMBED[f.jobs] ? Promise.resolve(EMBED[f.jobs]) : fetch(f.jobs).then(r => r.json())), (window.EMBED && EMBED[f.qs] ? Promise.resolve(EMBED[f.qs]) : fetch(f.qs).then(r => r.json()))")
out = ROOT / "dist" / "single"; out.mkdir(parents=True, exist_ok=True)
name = {"tourism": "Tourism", "agri": "Agri", "tech": "Tech"}.get(v, v)
f = out / f"BestJob4U-{name}.html"; f.write_text(html)
print(f, f.stat().st_size)
