/* Tech Career Matcher — engine (Phase 4)
 * Pure functions: state is always recomputed from the answer log, so Back/undo is free.
 * Algorithms:
 *  - Trait estimate: precision-weighted mean per dimension (prior 0.5, weight 1) ~ Bayesian/IRT-style
 *    estimate with confidence = w/(w+K).
 *  - Fit: confidence-weighted distance between user and job trait vectors.
 *  - Market fit: AHP-style weighted sum of pay, demand, remote, PH presence, stability.
 *  - Posterior over jobs: softmax of total score -> used for entropy / information gain (CAT item selection).
 *  - Top 7: Maximal Marginal Relevance for diversity.
 */
(function (root) {
  const CFG = {
    MARKET_W: 0.30, FIT_BAND: 0.04, MIN_ADAPTIVE: 15, MAX_ADAPTIVE: 32, STABLE_FOR: 5, TOPK_GAIN: 25, TEMP: 0.045,
    CONF_K: 2.0, LIKELIHOOD_K: 6, MMR_LAMBDA: 0.85, TIEBREAK_AFTER: 10, TIEBREAK_BOOST: 0.06,
  };
  const GROUPS = { skills: 1, style: 1, anchor: 0.8, value: 0.6, riasec: 0.8 };
  const PRESENCE = { high: 1, medium: 0.6, low: 0.2 };

  function init(jobsData, questionsData) {
    const dims = Object.keys(jobsData.trait_model.dimensions);
    const dimGroup = Object.fromEntries(dims.map(d => [d, jobsData.trait_model.dimensions[d].group]));
    const jobs = jobsData.jobs;
    const qs = questionsData.questions;
    const qById = Object.fromEntries(qs.map(q => [q.id, q]));
    // market normalizers
    const phMid = j => (j.market.ph_senior_monthly_php[0] + j.market.ph_senior_monthly_php[1]) / 2;
    const maxPh = Math.max(...jobs.map(phMid));
    const maxGl = Math.max(1, ...jobs.map(j => j.market.global_median_usd || 0));
    const isField = jobsData.kind === 'field';
    const maxMid = isField ? Math.max(...jobs.map(j => j.market.pay_mid_php)) : 1;
    return { dims, dimGroup, jobs, qs, qById, phMid, maxPh, maxGl, maxMid, isField, clusters: jobsData.clusters };
  }

  /* ---------- state from answers ---------- */
  // answers: [{qid, opt}]  (opt = option index; for block screens: {qid:'block_dealbreakers', values:{flag:val}})
  function computeState(E, answers) {
    const acc = Object.fromEntries(E.dims.map(d => [d, { s: 0.5, w: 1 }]));
    const ctx = { years: 7, market: 'Both', pivot: 0.5, ja: 0 };
    const pri = { pay: 1, demand: 1, remote: 1, ph_presence: 1, stability: 1 };
    const deal = {}; const boost = {}; const asked = new Set(); let adaptive = 0;
    for (const a of answers) {
      asked.add(a.qid);
      const q = E.qById[a.qid];
      if (a.qid === 'block_dealbreakers') { Object.assign(deal, a.values); E.qs.filter(x => x.type === 'dealbreaker').forEach(x => asked.add(x.id)); continue; }
      if (a.qid === 'block_priorities') { Object.assign(pri, a.values); E.qs.filter(x => x.type === 'priority').forEach(x => asked.add(x.id)); continue; }
      if (!q || a.opt == null) continue; // skipped
      const o = q.options[a.opt];
      if (q.type === 'context') { ctx[q.key] = o.value; continue; }
      if (q.type === 'dealbreaker') { deal[q.flag] = o.value; continue; }
      if (q.type === 'priority') { pri[q.key] = o.value; continue; }
      if (q.type === 'tiebreak') {
        for (const id of o.boost) boost[id] = (boost[id] || 0) + CFG.TIEBREAK_BOOST;
        for (const id of (o.penalize || [])) boost[id] = (boost[id] || 0) - CFG.TIEBREAK_BOOST * 1.5;
        continue;
      }
      adaptive++;
      for (const [d, v] of Object.entries(o.effect)) { acc[d].s += v * o.weight; acc[d].w += o.weight; }
    }
    const est = {}, conf = {};
    for (const d of E.dims) { est[d] = acc[d].s / acc[d].w; conf[d] = (acc[d].w - 1) / (acc[d].w - 1 + CFG.CONF_K); }
    return { est, conf, ctx, pri, deal, boost, asked, adaptive, answers };
  }

  /* ---------- scoring ---------- */
  function dimWeights(E, st) {
    const piv = st.ctx.pivot; // small step -> lean on skills; big pivot -> lean on motivation
    const w = {};
    for (const d of E.dims) {
      let g = GROUPS[E.dimGroup[d]];
      if (E.dimGroup[d] === 'skills') g *= 1.3 - 0.6 * piv; else g *= 0.85 + 0.3 * piv;
      w[d] = g * st.conf[d] * (0.4 + 1.2 * Math.abs(st.est[d] - 0.5)); // strong opinions count more
    }
    return w;
  }
  function traitFit(E, st, job, w) {
    let num = 0, den = 0;
    for (const d of E.dims) { const diff = st.est[d] - job.traits[d]; num += w[d] * diff * diff; den += w[d]; }
    return den ? 1 - Math.sqrt(num / den) : 0.5;
  }
  function marketScore(E, st, job) {
    const m = job.market, mk = st.ctx.market;
    const payPh = E.phMid(job) / E.maxPh, payGl = (m.global_median_usd || m.us_median_usd * 0.6 || 0) / E.maxGl;
    const pay = E.isField ? m.pay_mid_php / E.maxMid : mk === 'PH' ? payPh : mk === 'Global' ? payGl : (payPh + payGl) / 2;
    const presence = E.isField ? PRESENCE[m.ph_market_presence] : mk === 'Global' ? 0.6 : PRESENCE[m.ph_market_presence];
    const x = { pay: Math.sqrt(pay), demand: m.demand_rank / 4, remote: m.remote_friendliness,
                ph_presence: presence, stability: m.demand === 'cooling' ? 0.2 : m.demand === 'stable' ? 0.7 : 0.85 };
    // Realism first: built-in floor weights so current market demand always counts, whatever the user rates.
    const BASE = { demand: 3, pay: 1, ph_presence: mk === 'Global' && !E.isField ? 0 : 1.5, remote: mk === 'Global' && !E.isField ? 1 : 0, stability: 1 };
    let num = 0, den = 0;
    for (const k in x) { const p = st.pri[k] + BASE[k]; num += p * x[k]; den += p; }
    return { score: den ? num / den : 0.5, x };
  }
  const FLAG_OF = j => j.flags;
  function scoreAll(E, st) {
    const w = dimWeights(E, st);
    const priSum = Object.values(st.pri).reduce((a, b) => a + b, 0);
    const mW = CFG.MARKET_W + 0.1 * Math.min(1, priSum / 15); // 0.30–0.40: market reality weighs heavily
    const out = [];
    for (const job of E.jobs) {
      let excluded = null, adj = 0;
      for (const [flag, val] of Object.entries(st.deal)) {
        const on = FLAG_OF(job)[flag];
        if (!on) continue;
        if (val === 'exclude') { excluded = flag; break; }
        if (val === 'penalize') adj -= 0.07;
        if (val === 'bonus') adj += 0.03;
      }
      // Field mode: "Philippines only" removes abroad-only roles; "Abroad is the goal" lowers home-based ones.
      if (!excluded && E.isField && job.market.abroad_only && st.ctx.market === 'PH') excluded = 'market';
      if (excluded) { out.push({ job, excluded, total: -1 }); continue; }
      if (E.isField && !job.market.abroad_only && st.ctx.market === 'Global') adj -= 0.06;
      const gap = Math.max(0, job.min_years - st.ctx.years);
      adj -= gap * (0.03 - 0.02 * st.ctx.pivot);
      if (st.ctx.market === 'PH' && job.market.ph_market_presence === 'low') adj -= 0.04;
      // Language requirement (JLPT level as 6-N: N3 = 3). Learners get a small gap penalty; none at all, a large one.
      const need = (job.lang_req || {}).ja;
      if (need) { const gap = need - (st.ctx.ja || 0); adj += gap <= 0 ? 0.04 : (st.ctx.ja ? -gap * (0.03 - 0.015 * st.ctx.pivot) : -0.15); }
      adj += st.boost[job.id] || 0;
      const fit = traitFit(E, st, job, w);
      const mkt = marketScore(E, st, job);
      out.push({ job, fit, adj, market: mkt.score, marketX: mkt.x });
    }
    // Realism, step 1: shortlist = roles within FIT_BAND of your best fit. Step 2: market weighs heavily inside it.
    const bestFit = Math.max(...out.filter(r => !r.excluded).map(r => r.fit + r.adj));
    for (const r of out) {
      if (r.excluded) continue;
      r.inBand = r.fit + r.adj >= bestFit - CFG.FIT_BAND;
      r.total = (1 - mW) * r.fit + mW * r.market + r.adj - (r.inBand ? 0 : 0.25);
    }
    const live = out.filter(r => !r.excluded).sort((a, b) => b.total - a.total);
    // posterior (softmax)
    const mx = live.length ? live[0].total : 0; let Z = 0;
    for (const r of live) { r.p = Math.exp((r.total - mx) / CFG.TEMP); Z += r.p; }
    for (const r of live) r.p /= Z;
    return { ranked: live, excluded: out.filter(r => r.excluded), weights: w };
  }

  /* ---------- question selection (expected information gain) ---------- */
  function gateOk(st, q) {
    if (!q.gate) return true;
    const { dim, op, v } = q.gate; const e = st.est[dim];
    if (st.conf[dim] < 0.3) return false; // need some evidence before branching
    return op === '>' ? e > v : e < v;
  }
  const entropy = ps => -ps.reduce((s, p) => s + (p > 0 ? p * Math.log(p) : 0), 0);
  function expectedGain(E, st, q, top) {
    const base = top.map(r => r.p); const Z0 = base.reduce((a, b) => a + b, 0);
    const p0 = base.map(p => p / Z0); const H0 = entropy(p0);
    let expH = 0;
    const lik = q.options.map(o => top.map(r => {
      let s = 0; for (const [d, v] of Object.entries(o.effect)) s += (v - r.job.traits[d]) ** 2;
      return Math.exp(-CFG.LIKELIHOOD_K * s * o.weight);
    }));
    // P(option) = sum_j p_j * L(o|j), normalized over options
    const po = lik.map(L => L.reduce((s, l, i) => s + l * p0[i], 0)); const Zo = po.reduce((a, b) => a + b, 0);
    lik.forEach((L, k) => {
      const post = L.map((l, i) => l * p0[i]); const Zp = post.reduce((a, b) => a + b, 0) || 1;
      expH += (po[k] / Zo) * entropy(post.map(x => x / Zp));
    });
    return H0 - expH;
  }
  function nextQuestion(E, answers) {
    const st = computeState(E, answers);
    const ctxQ = E.qs.filter(q => q.type === 'context' && !st.asked.has(q.id));
    if (ctxQ.length) return { kind: 'question', q: ctxQ[0] };
    if (!st.asked.has('block_dealbreakers')) return { kind: 'block', id: 'block_dealbreakers', qs: E.qs.filter(q => q.type === 'dealbreaker') };
    if (!st.asked.has('block_priorities')) return { kind: 'block', id: 'block_priorities', qs: E.qs.filter(q => q.type === 'priority') };
    const sc = scoreAll(E, st);
    if (shouldStop(E, answers, st)) return { kind: 'done' };
    // tiebreakers: cluster with 2+ members in top 10
    if (st.adaptive >= CFG.TIEBREAK_AFTER) {
      const top10 = sc.ranked.slice(0, 10).map(r => r.job);
      const cnt = {}, inTop3 = new Set();
      top10.forEach((j, i) => { if (j.cluster) { cnt[j.cluster] = (cnt[j.cluster] || 0) + 1; if (i < 3) inTop3.add(j.cluster); } });
      for (const c of Object.keys(cnt).sort((a, b) => cnt[b] - cnt[a])) {
        if ((cnt[c] >= 2 || inTop3.has(c)) && !st.asked.has('tb_' + c)) return { kind: 'question', q: E.qById['tb_' + c] };
      }
    }
    const top = sc.ranked.slice(0, CFG.TOPK_GAIN);
    let best = null, bestG = -1;
    for (const q of E.qs) {
      if (!['likert', 'choice', 'forced'].includes(q.type) || st.asked.has(q.id) || !gateOk(st, q)) continue;
      const g = expectedGain(E, st, q, top) * (1 + 0.5 * (q.discrimination || 0));
      if (g > bestG) { bestG = g; best = q; }
    }
    if (!best || bestG < 1e-4) return { kind: 'done' };
    return { kind: 'question', q: best, gain: bestG };
  }
  function topIds(E, answers, n = 10) {
    return scoreAll(E, computeState(E, answers)).ranked.slice(0, n).map(r => r.job.id).sort().join(',');
  }
  function shouldStop(E, answers, st) {
    if (st.adaptive >= CFG.MAX_ADAPTIVE) return true;
    if (st.adaptive < CFG.MIN_ADAPTIVE) return false;
    // top-7 unchanged over the last STABLE_FOR adaptive answers
    const idx = []; answers.forEach((a, i) => { const q = E.qById[a.qid]; if (q && ['likert', 'choice', 'forced', 'tiebreak'].includes(q.type)) idx.push(i); });
    if (idx.length < CFG.STABLE_FOR + 1) return false;
    const now = topIds(E, answers);
    for (let k = 1; k <= CFG.STABLE_FOR; k++) if (topIds(E, answers.slice(0, idx[idx.length - k])) !== now) return false;
    return true;
  }

  /* ---------- consistency ---------- */
  function consistency(E, st) {
    const byId = Object.fromEntries(st.answers.map(a => [a.qid, a.opt])); const issues = []; const seen = new Set();
    for (const q of E.qs) {
      if (!q.pair || seen.has(q.id) || !(q.id in byId) || !(q.pair in byId)) continue;
      seen.add(q.id); seen.add(q.pair);
      const q2 = E.qById[q.pair]; const shared = q.dims.find(d => q2.dims.includes(d));
      if (!shared) continue;
      const v1 = q.options[byId[q.id]].effect[shared], v2 = q2.options[byId[q.pair]].effect[shared];
      if (Math.abs(v1 - v2) >= 0.67) issues.push({ dim: shared, a: q.id, b: q.pair });
    }
    return issues;
  }

  /* ---------- results ---------- */
  function vecDist(E, a, b) { let s = 0; for (const d of E.dims) s += (a.traits[d] - b.traits[d]) ** 2; return Math.sqrt(s / E.dims.length); }
  function results(E, answers, opts = {}) {
    const st = computeState(E, answers); const sc = scoreAll(E, st);
    let pool = sc.ranked;
    if (opts.filter) pool = pool.filter(r => opts.filter(r.job));
    // MMR over the top 25
    const cand = pool.slice(0, 25); const n = opts.n || 10;
    const picked = cand.splice(0, Math.min(3, n)); // best 3 always kept; diversity only reshapes slots 4..n
    while (picked.length < n && cand.length) {
      let bi = 0, bv = -Infinity;
      cand.forEach((r, i) => {
        const sim = picked.length ? Math.max(...picked.map(p => 1 - vecDist(E, r.job, p.job) * 2.2 + (p.job.cluster && p.job.cluster === r.job.cluster ? 0.15 : 0))) : 0;
        const v = CFG.MMR_LAMBDA * r.total - (1 - CFG.MMR_LAMBDA) * sim * 0.3;
        if (v > bv) { bv = v; bi = i; }
      });
      picked.push(cand.splice(bi, 1)[0]);
    }
    const issues = consistency(E, st);
    const meanConf = E.dims.reduce((s, d) => s + st.conf[d], 0) / E.dims.length;
    const DL = E.dims;
    // opts.all: after the top n, append every other role (filters still apply) in score order.
    const rest = opts.all ? pool.filter(r => !picked.includes(r)) : [];
    return {
      state: st, issues, profileConfidence: Math.max(0, meanConf - 0.04 * issues.length),
      top: picked.concat(rest).map(r => {
        const contrib = DL.map(d => ({ d, w: sc.weights[d], u: st.est[d], j: r.job.traits[d] }))
          .filter(c => c.w > 0.05);
        const why = contrib.filter(c => Math.abs(c.u - c.j) < 0.2 && Math.abs(c.u - 0.5) > 0.15)
          .sort((a, b) => b.w * Math.abs(b.u - 0.5) - a.w * Math.abs(a.u - 0.5)).slice(0, 3);
        const gaps = DL.filter(d => E.dimGroup[d] === 'skills').map(d => ({ d, gap: r.job.traits[d] - st.est[d] }))
          .filter(g => g.gap > 0.25).sort((a, b) => b.gap - a.gap).slice(0, 2);
        const friction = contrib.filter(c => ['skills', 'style'].includes(E.dimGroup[c.d]) && Math.abs(c.u - c.j) > 0.35).sort((a, b) => b.w * Math.abs(b.u - b.j) - a.w * Math.abs(a.u - a.j)).slice(0, 2);
        return { job: r.job, total: r.total, fit: r.fit, market: r.market, p: r.p, why, gaps, friction,
                 yearsShort: Math.max(0, r.job.min_years - st.ctx.years),
                 langGap: r.job.lang_req && r.job.lang_req.ja ? Math.max(0, r.job.lang_req.ja - (st.ctx.ja || 0)) : 0 };
      }),
      ranked: sc.ranked, excluded: sc.excluded,
    };
  }

  const api = { CFG, init, computeState, scoreAll, nextQuestion, results, consistency };
  if (typeof module !== 'undefined') module.exports = api; else root.Engine = api;
})(typeof window !== 'undefined' ? window : globalThis);
