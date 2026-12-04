// Sample run for review: a persona answers the Tourism quiz; prints the top 10 and writes out/sample_tourism.json
// (answers in app save format, so a browser test can load them). Persona = fresh BSTM/BSHM grad who enjoys guests and travel,
// open to working in the PH or abroad, no Japanese. Traits = average of front office, travel consultant and cabin crew roles.
const fs = require('fs'), path = require('path'); const R = (...p) => path.join(__dirname, '..', ...p);
const Eng = require(R('src', 'engine.js'));
const E = Eng.init(JSON.parse(fs.readFileSync(R('data', 'jobs_tourism_hospitality.json'))), JSON.parse(fs.readFileSync(R('data', 'questions_tourism_hospitality.json'))));
const byId = Object.fromEntries(E.jobs.map(j => [j.id, j]));
const mix = ['front_office', 'travel_consultant', 'cabin_crew'].map(id => byId[id].traits);
const P = Object.fromEntries(Object.keys(mix[0]).map(d => [d, mix.reduce((s, t) => s + t[d], 0) / mix.length]));
const dist = t => Object.keys(P).reduce((s, d) => s + (t[d] - P[d]) ** 2, 0);
const answers = [];
for (let step = 0; step < 80; step++) {
  const nx = Eng.nextQuestion(E, answers);
  if (nx.kind === 'done') break;
  if (nx.kind === 'block') {
    const v = {}; nx.qs.forEach(q => v[q.flag || q.key] = q.type === 'dealbreaker' ? 'ok' : ({ pay: 2, demand: 2, stability: 2 }[q.key] ?? 1));
    answers.push({ qid: nx.id, values: v }); continue;
  }
  const q = nx.q; let opt = 0;
  if (q.type === 'context') opt = { years: 0, market: 1, pivot: 1, ja: 0 }[q.key];
  else if (q.type === 'tiebreak') { let best = Infinity; q.options.forEach((o, i) => { if (!o.boost.length) return; const d = dist(byId[o.boost[0]].traits); if (d < best) { best = d; opt = i; } }); }
  else { let best = Infinity; q.options.forEach((o, i) => { let s = 0; for (const [d, v] of Object.entries(o.effect)) s += (v - P[d]) ** 2; s /= Object.keys(o.effect).length; if (s < best) { best = s; opt = i; } }); }
  answers.push({ qid: q.id, opt });
}
const r = Eng.results(E, answers);
r.top.forEach((x, i) => { const m = x.job.market; console.log(`${i + 1}. ${x.job.title} | fit ${Math.round(x.fit * 100)}% | ${m.demand} | ₱${m.ph_senior_monthly_php[0].toLocaleString()}–${m.ph_senior_monthly_php[1].toLocaleString()}${m.destination ? ' (' + m.destination + ')' : ''}`); });
console.log('answers:', answers.length);
fs.mkdirSync(R('out'), { recursive: true });
fs.writeFileSync(R('out', 'sample_tourism.json'), JSON.stringify({ answers, top: r.top.map(x => x.job.title) }));
