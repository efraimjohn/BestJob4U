"""Rebuild all research data and the app data files, in order.
Tech:   build_jobs -> build_traits -> build_questions  (research/out/jobs.json, questions.json)
        then minified copies go to data/jobs.json and data/questions.json.
Fields: build_fields -> build_field_models          (research/out/fields_v1.*, data/*_<field>.json)
Run: python3 research/build_all.py   (no -I flag; scripts import nothing local)"""
import json, runpy, pathlib
HERE = pathlib.Path(__file__).resolve().parent
for s in ["build_jobs.py", "build_traits.py", "build_questions.py"]:
    runpy.run_path(str(HERE / s), run_name="__main__")
for name in ["jobs.json", "questions.json"]:
    d = json.load(open(HERE / "out" / name, encoding="utf-8"))
    json.dump(d, open(HERE.parent / "data" / name, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
for s in ["build_fields.py", "build_field_models.py"]:
    runpy.run_path(str(HERE / s), run_name="__main__")
print("done")
