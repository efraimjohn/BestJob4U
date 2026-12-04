"""Build every published BestJob4U app from src/ + data/ into dist/.
  dist/combined  -> artifact "BestJob4U" (all three fields, field picker)
  dist/tourism   -> "BestJob4U Tourism" (blue)   dist/agri -> "BestJob4U Agri" (green)
  dist/tech      -> "BestJob4U Tech" (orange)     dist/data -> "BestJob4U Data" (private owner dashboard)
Run: python3 tools/build_versions.py   then commit dist/ and publish each folder's files."""
import pathlib, shutil
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC, DATA, DIST = ROOT / "src", ROOT / "data", ROOT / "dist"
ALL = sorted(p.name for p in DATA.glob("*.json"))
# key: (data-field, title suffix, accent, accent ink, data files)
VERSIONS = {
    "tourism": ("tourism_hospitality", "Tourism", "#2563eb", "light-dark(#1d4ed8,#6ea8ff)", ["jobs_tourism_hospitality.json", "questions_tourism_hospitality.json"]),
    "agri":    ("agribusiness", "Agri", "#15803d", "light-dark(#0f6b32,#4ad08a)", ["jobs_agribusiness.json", "questions_agribusiness.json"]),
    "tech":    ("computing", "Tech", "#ff4f00", "light-dark(#b83700,#ff7a3d)", ["jobs.json", "questions.json"]),
}

def out(name, html, files):
    d = DIST / name
    shutil.rmtree(d, ignore_errors=True); (d / "data").mkdir(parents=True)
    (d / "index.html").write_text(html, encoding="utf-8")
    shutil.copy(SRC / "engine.js", d / "engine.js")
    for f in files: shutil.copy(DATA / f, d / "data" / f)

src = (SRC / "index.html").read_text(encoding="utf-8")
out("combined", src, ALL)
out("data", src.replace('<html lang="en">', '<html lang="en" data-mode="dash">', 1).replace("<title>BestJob4U</title>", "<title>BestJob4U Data</title>", 1), ALL)
for k, (fid, name, acc, ink, files) in VERSIONS.items():
    h = (src.replace('<html lang="en">', f'<html lang="en" data-field="{fid}">', 1)
            .replace("<title>BestJob4U</title>", f"<title>BestJob4U {name}</title>", 1)
            .replace("</style>", f":root{{--acc:{acc};--accInk:{ink}}}\n</style>", 1))
    out(k, h, files)
print("built:", ", ".join(sorted(p.name for p in DIST.iterdir())))
