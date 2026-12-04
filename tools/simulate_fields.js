const fs = require('fs');
const path = require('path');
const R = (...p) => path.join(__dirname, '..', ...p);
fs.mkdirSync(R('out'), { recursive: true });
const Eng = require(R('src', 'engine.js'));
const E = Eng.init(JSON.parse(fs.readFileSync(R('data', 'jobs_'+process.argv[3]+'.json'))), JSON.parse(fs.readFileSync(R('data', 'questions_'+process.argv[3]+'.json'))));
let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
const gauss = () => Math.sqrt(-2 * Math.log(rnd() + 1e-9)) * Math.cos(2 * Math.PI * rnd());
const NOISE = +(process.argv[2] || 0.12);

function simulate(target) {
  const answers = [];
  for (let step = 0; step < 80; step++) {
    const nx = Eng.nextQuestion(E, answers);
    if (nx.kind === 'done') break;
    if (nx.kind === 'block') {
      const values = {}; nx.qs.forEach(q => values[q.flag || q.key] = q.type === 'dealbreaker' ? 'ok' : 1);
      answers.push({ qid: nx.id, values }); continue;
    }
    const q = nx.q;
    let opt = 0;
    if (q.type === 'context') opt = q.key === 'years' ? 3 : q.key === 'market' ? (target.market.abroad_only ? 2 : 1) : q.key === 'ja' ? (target.lang_req && target.lang_req.ja ? 2 : 0) : 2;
    else if (q.type === 'tiebreak') { opt = q.options.findIndex(o => o.boost.includes(target.id)); if (opt < 0) opt = q.options.length - 1; /* "None of these" when target isn't in the cluster */ }
    else {
      const noisy = Object.fromEntries(Object.entries(target.traits).map(([d, v]) => [d, Math.min(1, Math.max(0, v + NOISE * gauss()))]));
      let best = Infinity;
      q.options.forEach((o, i) => { let s = 0; for (const [d, v] of Object.entries(o.effect)) s += (v - noisy[d]) ** 2; s /= Object.keys(o.effect).length; if (s < best) { best = s; opt = i; } });
    }
    answers.push({ qid: q.id, opt });
  }
  const res = Eng.results(E, answers);
  const rankTop = res.top.findIndex(r => r.job.id === target.id);
  const rankRaw = res.ranked.findIndex(r => r.job.id === target.id);
  return { rankTop, rankRaw, adaptive: res.state.adaptive, total: answers.length, issues: res.issues.length,
           top1: res.top[0].job.id, top: res.top.map(r => r.job.id) };
}

const t0 = Date.now(); const rows = [];
for (const job of E.jobs) rows.push({ id: job.id, ...simulate(job) });
const n = rows.length;
const inTop7 = rows.filter(r => r.rankTop >= 0).length, top1 = rows.filter(r => r.rankTop === 0).length, top3 = rows.filter(r => r.rankTop >= 0 && r.rankTop < 3).length;
const avg = k => (rows.reduce((s, r) => s + r[k], 0) / n).toFixed(1);
console.log(`noise=${NOISE}  jobs=${n}  top1=${(100*top1/n).toFixed(0)}%  top3=${(100*top3/n).toFixed(0)}%  top7=${(100*inTop7/n).toFixed(0)}%`);
console.log(`avg adaptive Qs=${avg('adaptive')}  avg screens=${avg('total')}  max adaptive=${Math.max(...rows.map(r=>r.adaptive))}  avg conflicts=${avg('issues')}  time=${((Date.now()-t0)/n).toFixed(0)}ms/run`);
const miss = rows.filter(r => r.rankTop < 0);
console.log('missed:', miss.map(r => `${r.id}(raw#${r.rankRaw + 1}; got ${r.top1})`).join(' | '));
fs.writeFileSync(R('out', 'sim_'+process.argv[3]+'.json'), JSON.stringify(rows, null, 1));
