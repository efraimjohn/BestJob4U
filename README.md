# BestJob4U

An adaptive career quiz that ranks the **top 10** jobs for you in your field, from your answers and current (Nov 2026) Philippine and international market data. It runs as Claude artifacts.

| App | Field | Artifact |
|---|---|---|
| BestJob4U (combined, public) | All 3 fields + field picker | https://claude.ai/artifact/CcQn7MSqfwcxr6aRZMgdvc |
| BestJob4U Tourism | Tourism & Hospitality (blue) | https://claude.ai/artifact/KR4eMvGwfjCT31SG3WVrG9 |
| BestJob4U Agri | Agribusiness & Entrepreneurship (green) | https://claude.ai/artifact/EpBQ89wBGadDKDjyGMGhyG |
| BestJob4U Tech | Computing & IT (orange) | https://claude.ai/artifact/Do1D5Pp8NeTZXbE7VFYtKf |
| BestJob4U Data (private) | Owner dashboard for results friends send | https://claude.ai/artifact/1Hg15Yjtsyfg8zYtvdxYTY |

## File map
```
src/index.html, src/engine.js   one shared page + engine for every app
data/*.json                     job and question data the apps load (built by research/)
research/                       data builders + raw outputs (research/out/)
tools/build_versions.py         builds dist/<app>/ for all five apps from src/ + data/
tools/simulate*.js              accuracy simulations
tools/test_*.py                 Playwright browser tests (serve dist/)
dist/<app>/                     exactly what gets published to each artifact
mocks/                          latest design mocks (dedicated-version start screens A/B/C; B chosen)
docs/STATUS.md                  status, decisions, publish log
docs/ROADMAP.md                 future work
```

## Build, test, publish
```bash
python3 research/build_all.py        # only after changing research data; rebuilds data/ (byte-identical today)
python3 tools/build_versions.py      # rebuild all five apps into dist/
node tools/simulate.js 0.12          # tech accuracy; fields: node tools/simulate_fields.js 0.12 tourism_hospitality
CHROME=/usr/bin/google-chrome python3 tools/test_versions.py   # also test_combined, test_save_code, test_send_dashboard
```
Publish each `dist/<app>/` folder's files to its artifact, then log the artifact version and commit hash in `docs/STATUS.md`.

## Workflow
1. Pull first. The repo is the source of truth, not the artifacts.
2. Edit `src/` or `data/`, never `dist/` by hand. Make UI changes as mocks first.
3. Run `tools/build_versions.py`, then the simulations and browser tests.
4. Commit and push, with `docs/STATUS.md` updated in the same commit.
5. Publish from `dist/`, then add the publish log entry.

Notes:
- The public combined app can't be updated while it's shared publicly from a session without network access. Turn public sharing off, publish, then turn it back on.
- Versions differ only by `data-field`, title and accent colour, which `build_versions.py` injects. Keep one shared page.
