// Tests for docs/guide/math.js. Run: node --test docs/guide/math.test.mjs (no packages).
import test from 'node:test';
import assert from 'node:assert/strict';
import M from './math.js';

const near = (got, want, tol = 1e-9) =>
  assert.ok(Math.abs(got - want) <= tol * Math.max(1, Math.abs(want)), `got ${got}, want ${want}`);

const DAY = { years: 6.3e6, genYears: 25, Gf: 1322, required: 205e6 };
const N = (Nanc, extra = {}) => M.neutral({ years: 6.3e6, genYears: 25, mu: 1.2e-8, Nanc, ...extra });

test('generations at Day inputs: T = 252,000', () => {
  near(M.generations(6.3e6, 25), 252000);
});

test('pace in bacteria at Day inputs: 190.6 fit, shortfall about 1,075,000', () => {
  const r = M.sequential(DAY);
  near(r.fits.value, 252000 / 1322);
  assert.equal(r.fits.value.toFixed(1), '190.6');
  assert.ok(Math.abs(r.ratio - 1075000) < 1000, `shortfall ${r.ratio}`); // 1,075,435
  assert.equal(r.fits.scope, M.PER);
  assert.equal(r.needed.scope, M.PER);
});

test("Day's single-letter concession reproduces his 191 and 91,600 (Q16, Q17)", () => {
  const r = M.sequential({ ...DAY, required: 17.5e6 });
  assert.equal(Math.round(r.fits.value), 191);
  assert.ok(Math.abs(r.ratio - 91600) < 300, `shortfall ${r.ratio}`); // 91,806; Day rounds fits to 191
});

test('selection budget at C = 300: 840 fit (this page\'s T / 300, not a figure Day printed; B2-06)', () => {
  const r = M.haldane({ years: 6.3e6, genYears: 25, C: 300, share: 1, required: 205e6 });
  near(r.fits.value, 840);
  near(r.needed.value, 205e6);
  assert.equal(r.fits.scope, M.PER);
  assert.equal(r.needed.scope, M.PER);
});

test('share needing selection scales only the needed side', () => {
  const r = M.haldane({ years: 6.3e6, genYears: 25, C: 300, share: 0.02, required: 205e6 });
  near(r.needed.value, 4.1e6);
  near(r.fits.value, 840);
});

test('break-even share (B2-04): 0.0048% of 17.5 million at Day\'s time and C = 300', () => {
  const r = M.haldane({ years: 6.3e6, genYears: 25, C: 300, share: 1, required: 17.5e6 });
  near(r.breakEven, 840 / 17.5e6);
  assert.equal(M.pct(r.breakEven), '0.0048%');
  const at = M.haldane({ years: 6.3e6, genYears: 25, C: 300, share: r.breakEven, required: 17.5e6 });
  near(at.ratio, 1);
  // the guide's share slider reaches it: its floor is 0.0001% (1e-6)
  assert.ok(r.breakEven > 1e-6);
  assert.equal(M.pct(M.haldane({ years: 6.3e6, genYears: 25, C: 300, share: 1, required: 205e6 }).breakEven), '0.00041%');
});

test('neutral build-up per letter (B2-01): Day\'s inputs give 0.653%, observed is 1.88x expected', () => {
  const r = N(1e4);
  near(r.sinceSplit.value, 2 * 1.2e-8 * 252000); // 0.006048
  near(r.ancestral.value, 4 * 1e4 * 1.2e-8); // 0.00048
  near(r.total.value, 0.006528);
  assert.equal((r.total.value * 100).toFixed(3), '0.653');
  assert.equal(r.ratio.toFixed(2), '1.88');
  for (const x of [r.sinceSplit, r.ancestral, r.total, r.observed]) assert.equal(x.scope, M.TWO);
  near(r.observed.value, 0.0123);
});

test("Yoo's two ancestral sizes, per letter: 132,000 gives 1.238%, 198,000 gives 1.555%", () => {
  assert.equal((N(1.32e5).total.value * 100).toFixed(3), '1.238');
  assert.equal((N(1.98e5).total.value * 100).toFixed(3), '1.555');
});

test("Day and Athos's ancestral term reproduces: 1.44 million at N 10,000 over 3 billion letters (claim B6a)", () => {
  near(N(1e4).ancestral.value * 3e9, 1.44e6);
});

test('observed count is on about 2.85 billion compared letters, not 3.2 billion', () => {
  const L = M.comparedLetters();
  assert.ok(L > 2.84e9 && L < 2.86e9, `${L}`);
});

test('never compare a per-lineage number with a two-lineage number', () => {
  const per = M.sequential(DAY).fits;
  const two = N(1e4).total;
  assert.throws(() => M.compare(per, two), /scope mismatch/);
  assert.throws(() => M.compare(two, per), /scope mismatch/);
  assert.throws(() => M.compare(per, 5), TypeError);
});

test('bad inputs are refused', () => {
  assert.throws(() => M.generations(0, 25), RangeError);
  assert.throws(() => M.sequential({ ...DAY, Gf: 0 }), RangeError);
  assert.throws(() => M.haldane({ years: 1, genYears: 1, C: 300, share: 1.5, required: 1 }), RangeError);
  assert.throws(() => N(1e4, { observed: 35e6 }), RangeError); // a count, not a fraction
});

test('every input names a source for both sides; audit readings are marked ours (B2-03)', () => {
  for (const [k, v] of Object.entries(M.INPUTS)) {
    for (const side of ['day', 'critics']) {
      assert.ok(typeof v[side].value === 'number' && v[side].value > 0, `${k}.${side}.value`);
      assert.ok(v[side].src && v[side].src.length > 5, `${k}.${side}.src`);
    }
  }
  assert.equal(M.INPUTS.L, undefined, 'genome length is no longer an input (B2-01)');
  for (const k of ['Nanc', 'Gf', 'share']) assert.equal(M.INPUTS[k].contested, true, k);
  assert.equal(M.INPUTS.Nanc.critics.kind, 'ours');
  assert.equal(M.INPUTS.mu.critics.kind, 'ours');
  assert.ok(M.INPUTS.mu.critics.src.includes('PS-01') && M.INPUTS.mu.critics.src.includes('37.8 million'));
  assert.deepEqual(M.INPUTS.Nanc.alternatives.map((a) => a.value), [6.5e4, 1.32e5, 1.98e5]);
  assert.equal(M.INPUTS.share.critics.kind, 'assumption');
  assert.ok(M.OBSERVED.src.includes('2005'));
});

test("Day's preset reproduces his printed numbers: 252,000 generations, 190.6 fit, ancestral term", () => {
  const p = M.preset('day');
  near(M.generations(p.years, p.genYears), 252000); // Q18
  near(M.sequential(p).fits.value, 252000 / 1322); // Q14
  near(N(p.Nanc).ancestral.value * 3e9, 1.44e6); // B6a
  // Day's own Haldane result is 487 against 20 million (Q48, M-802); the page's 840 is its own construction.
  near(M.haldane(p).fits.value, 840);
});

test('number formatting', () => {
  assert.equal(M.fmt(1075435.2), '1.1 million');
  assert.equal(M.fmt(205e6), '205 million');
  assert.equal(M.fmt(19353600), '19.4 million');
  assert.equal(M.fmt(840), '840');
  assert.equal(M.fmt(190.62, 1), '190.6');
  assert.equal(M.fmt(252000), '252,000');
  assert.equal(M.pct(1), '100%');
  assert.equal(M.pct(0.02), '2%');
});

// ---- The walk-through scene (scene.html). Figures checked in FIX-BUILD-4 (research/checks/results/FIX-BUILD-4.md)
// and REVIEW-BUILD-4-combined.md (B4-..). Scene defaults: 6.3 My, 25 years, 76.8 per baby, 65,000 ancestors.
const S = (o = {}) => ({ years: 6.3e6, genYears: 25, mu: M.muFromBaby(76.8), Nanc: 65e3, finished: false, ...o });
const BOTH = [false, true];
const pc0 = (x) => Math.round(x * 100) + '%';
const sceneM = (v) => (v >= 1e6 ? (v / 1e6).toFixed(1).replace('.0', '') + ' million' : Math.round(v).toLocaleString('en-US'));

test('scene rate: 76.8 per baby over 6.4 billion letters is 1.2e-8, 34 per generation on 2.85 billion', () => {
  near(M.muFromBaby(76.8), 1.2e-8);
  near(M.babyFromMu(1.2e-8), 76.8);
  assert.equal(Math.round(M.jar(S()).perGeneration), 34); // "about 34 a generation" (B4-16)
});

test('the line: 35 million found today, at most 30.2 million finished, 4.84 million unfinished (CSAC 2005; FIX-BUILD-4 §2)', () => {
  near(M.finishedCount(), 0.0106 * M.comparedLetters());
  near(M.unfinishedCount(), 35e6 - 0.0106 * 35e6 / 0.0123);
  assert.equal(sceneM(M.unfinishedCount()), '4.8 million');
  assert.equal(sceneM(M.jar(S({ finished: true })).line.value), '30.2 million');
  assert.equal(M.jar(S()).line.value, 35e6);
});

test('LAG = P / (2 mu L) is 70,833 generations at 1.2e-8 (B4-01)', () => {
  assert.equal(Math.round(M.lag(1.2e-8)), 70833);
  assert.equal(M.jar(S()).lag, 0);
  near(M.jar(S({ finished: true })).lag, M.lag(1.2e-8));
});

test('scene default, every difference: 26.1 million expected, 75% of 35 million; story Part 3 gives 17.2 million by chance', () => {
  const j = M.jar(S());
  assert.equal(sceneM(j.total.value), '26.1 million');
  assert.equal(pc0(j.fill), '75%');
  assert.equal(sceneM(2 * j.newEach.value), '17.2 million'); // Part 3, "Chance alone gives 17.2 million"
  assert.equal(sceneM(j.ancestral.value), '8.9 million');
});

test('finished only at 65,000: 21.3 million, 70.5% (B4-01; FIX-BUILD-4 §1, §2)', () => {
  const j = M.jar(S({ finished: true }));
  assert.equal(sceneM(j.total.value), '21.3 million');
  assert.equal((j.fill * 100).toFixed(1), '70.5');
  assert.equal(pc0(j.fill), '70%');
  assert.equal(sceneM(2 * j.pending.value), '4.8 million'); // "◌ 4.8 million unfinished"
});

test('finished-only fills at 10,000 / 65,000 / 132,000 / 198,000 ancestors: 45.5 / 70.5 / 100.8 / 130.7% (FIX-BUILD-4 §2)', () => {
  const got = [1e4, 65e3, 132e3, 198e3].map((n) => (M.jar(S({ Nanc: n, finished: true })).fill * 100).toFixed(1));
  assert.deepEqual(got, ['45.5', '70.5', '100.8', '130.7']);
  assert.equal((M.jar(S({ Nanc: 206e3, finished: true })).fill * 100).toFixed(1), '134.3'); // converted Yoo
});

test('identity: the bead gap is the same in both modes, and fill_finished = (A - P) / (S - P) (FIX-BUILD-4 §2)', () => {
  for (const n of [1e4, 65e3, 132e3, 198e3]) {
    for (const years of [5.5e6, 6.3e6, 8e6]) {
      const a = M.jar(S({ Nanc: n, years })), f = M.jar(S({ Nanc: n, years, finished: true }));
      near(f.gap, a.gap, 1e-12);
      const P = M.unfinishedCount();
      near(f.fill, (a.total.value - P) / (35e6 - P));
    }
  }
  assert.equal(sceneM(M.jar(S()).gap), '8.9 million'); // "the gap stays 8.9 million" (B4-04)
});

test("Day's own comparison: his 4 x 10,000 lag off the prediction only gives 67% (66.7%) at 65,000 (B4-04)", () => {
  assert.equal(M.DAY_LAG, 40000);
  const d = M.dayComparison(S());
  assert.equal((d.fill * 100).toFixed(1), '66.7');
  assert.equal(pc0(d.fill), '67%');
  assert.equal(d.total.scope, M.TWO);
});

test('the jar during the walk: new and unfinished parts add to the whole at every point', () => {
  for (const fin of BOTH) {
    for (const at of [0, 0.1, 0.25, 0.5, 1]) {
      const j = M.jar(S({ finished: fin, at }));
      near(j.newEach.value + j.pending.value, j.perGeneration * j.T * at);
    }
  }
  near(M.jar(S({ finished: true, at: 0.2 })).newEach.value, 0); // 50,400 generations < LAG: nothing finished yet
});

test('Make it work, critics, way 1: 130,000 ancestors fill the jar in both modes (B4-01; FIX-BUILD-4 §1)', () => {
  for (const finished of BOTH) {
    const n = M.solveJar(S({ finished }), 'Nanc');
    assert.equal(Math.round(n / 1e3) * 1e3, 130000);
    near(M.jar(S({ finished, Nanc: n })).fill, 1);
  }
});

test('Make it work, critics, way 2: the same longer time fills the jar in both modes, 9.6 million years', () => {
  const y = BOTH.map((finished) => M.solveJar(S({ finished }), 'years'));
  near(y[0], y[1]);
  assert.equal((y[0] / 1e6).toFixed(1), '9.6');
  for (const finished of BOTH) near(M.jar(S({ finished, years: y[0] })).fill, 1);
});

test('Make it work, critics, way 3: faster mutation, 103 per baby in both modes (B4-01; FIX-BUILD-4 §1)', () => {
  for (const finished of BOTH) {
    const mu = M.solveJar(S({ finished }), 'mu');
    assert.equal(M.babyFromMu(mu).toFixed(0), '103');
    near(M.jar(S({ finished, mu })).fill, 1);
  }
});

test("Make it work, critics, way 4: published limits (95,000 ancestors, 8 million years) give 99.5% and 99.4% (B4-23; FIX-BUILD-4 §1)", () => {
  const f = BOTH.map((finished) => (M.jar(S({ finished, years: 8e6, Nanc: 95e3 })).fill * 100).toFixed(1));
  assert.deepEqual(f, ['99.5', '99.4']);
});

test("Day side, scene default: 191 changes at 1 per 1,322 generations against 205 million (Q14, Q18)", () => {
  const r = M.sequential({ years: 6.3e6, genYears: 25, Gf: 1322, required: 205e6 });
  assert.equal(Math.round(r.fits.value), 191);
  assert.equal(Math.floor(r.fits.value + 0.4), 191); // story Part 1 at the end of the walk
  assert.equal(M.INPUTS.Gf.day.value, 1322);
  assert.equal(M.INPUTS.required.day.value, 205e6);
});

test('Make it work, Day side: the pace or the time that fits each count', () => {
  const d = { years: 6.3e6, genYears: 25, Gf: 1322 };
  const pace = M.solveSequential({ ...d, required: 205e6 }, 'Gf');
  assert.equal(Math.round(1 / pace), 813); // "this needs 813" per generation (B4-05)
  near(M.sequential({ ...d, Gf: pace, required: 205e6 }).ratio, 1);
  assert.equal(Math.round(1 / M.solveSequential({ ...d, required: 17.5e6 }, 'Gf')), 69);
  const years = M.solveSequential({ ...d, required: 205e6 }, 'years');
  assert.equal((years / 1e12).toFixed(1), '6.8'); // 6.8 trillion years
  near(M.sequential({ ...d, years, required: 205e6 }).ratio, 1);
});

test('the scene default ancestors is 65,000 (Hobolth); 132,000 is named as the gorilla ancestor; Yoo converted x1.042 (B4-09, B4-19)', () => {
  assert.equal(M.INPUTS.Nanc.critics.value, 6.5e4);
  assert.ok(M.INPUTS.Nanc.alternatives[1].src.includes('gorilla'));
  assert.ok(M.INPUTS.Nanc.note.includes('137,500') && M.INPUTS.Nanc.note.includes('206,000'));
  assert.ok(!M.INPUTS.Nanc.note.includes('has not recorded'));
  assert.equal(Math.round(1.32e5 * 1.042 / 500) * 500, 137500);
  assert.equal(Math.round(1.98e5 * 1.042 / 1000) * 1000, 206000);
});

test('scene counts keep their scope: one side is per-lineage, the jar and its line are two-lineage', () => {
  const j = M.jar(S({ finished: true }));
  for (const x of [j.newEach, j.pending]) assert.equal(x.scope, M.PER);
  for (const x of [j.ancestral, j.total, j.line]) assert.equal(x.scope, M.TWO);
  assert.throws(() => M.compare(j.newEach, j.line), /scope mismatch/);
  assert.throws(() => M.solveJar(S(), 'C'), /unknown input/);
});

test('the key under the headline: parts are shares of the line and add up to it (B4-02, B4-20)', () => {
  const f = M.jar(S({ finished: true })), share = (v) => ((v / f.line.value) * 100).toFixed(1);
  assert.deepEqual([share(f.ancestral.value), share(f.newEach.value)], ['29.4', '20.5']); // 29.4 + 20.5 + 20.5 beside 70%
  const a = M.jar(S()), r = (v) => Math.round((v / a.line.value) * 100);
  assert.deepEqual([r(a.ancestral.value), r(a.newEach.value)], [25, 25]); // 25 + 25 + 25 = 75%
  assert.equal(r(a.ancestral.value) + 2 * r(a.newEach.value), r(a.total.value));
});

// ---- Build item 3a step 4b (BUILD-7; owner, D-78): the eight approved scene items. ----
test('ancestor chips come from math.js: Day, Hobolth, McVicker, Yoo converted x1.042; slider top 220,000 (B4-09; FIX-BUILD-4 §3)', () => {
  const c = M.ANCESTOR_CHIPS;
  assert.deepEqual(c.map((a) => a.value), [1e4, 6.5e4, 9.9e4, 2.06e5, 1.375e5]);
  for (const a of c) assert.ok(a.story && a.title && a.src.length > 20, `chip ${a.value} names its source`);
  assert.equal(c.find((a) => a.older).value, 137500);
  for (const a of c.filter((x) => x.printed)) assert.ok(Math.abs(a.printed * M.YOO_RESCALE / a.value - 1) < 0.003, `${a.printed} -> ${a.value}`);
  const mc = c[2];
  assert.equal(mc.story + ': ' + mc.value.toLocaleString('en-US'), '2009 study, with selection: 99,000');
  assert.deepEqual(mc.range, [74000, 140000]);
  assert.ok(mc.src.includes('e1000471') && mc.src.includes('Table 1'));
  assert.equal(M.ANCESTOR_MAX, 220000);
  assert.ok(c.every((a) => a.value <= M.ANCESTOR_MAX && a.value >= 1000));
  assert.deepEqual(M.INPUTS.Nanc.alternatives.map((a) => a.value), [6.5e4, 1.32e5, 1.98e5]); // index.html unchanged
});

test('fills at the new chips and the slider top, both modes: 99,000 / 137,500 / 206,000 / 220,000 (FIX-BUILD-4 §2, §3)', () => {
  const at = (n, finished) => (M.jar(S({ Nanc: n, finished })).fill * 100).toFixed(1);
  assert.deepEqual([99e3, 137.5e3, 206e3, 220e3].map((n) => at(n, false)), ['87.8', '102.8', '129.6', '135.0']);
  assert.deepEqual([99e3, 137.5e3, 206e3, 220e3].map((n) => at(n, true)), ['85.8', '103.3', '134.3', '140.6']);
  // the lab's verdict shows whole per cents: 88% / 86%, 130% / 134%, 135% / 141%
  assert.deepEqual([99e3, 206e3, 220e3].flatMap((n) => BOTH.map((f) => pc0(M.jar(S({ Nanc: n, finished: f })).fill))), ['88%', '86%', '130%', '134%', '135%', '141%']);
  // story Part 4 bands (every difference): 99,000 "Not full", 137,500 "It fits, with the wrong ancestor", 206,000 "Too many"
  const band = (n) => { const f = M.jar(S({ Nanc: n })).fill; return f < 0.93 ? 'not full' : f < 1.07 ? 'fits' : 'too many'; };
  assert.deepEqual([99e3, 137.5e3, 132e3, 206e3, 220e3].map(band), ['not full', 'fits', 'fits', 'too many', 'too many']);
  // the gap is the same in both modes at each (identity, FIX-BUILD-4 §2)
  for (const n of [99e3, 137.5e3, 206e3, 220e3]) near(M.jar(S({ Nanc: n, finished: true })).gap, M.jar(S({ Nanc: n })).gap, 1e-12);
});

test('the "Day: 1,322" pace chip sets exactly 1,322: 191 fit of 205 million (B4-21)', () => {
  const v = M.INPUTS.Gf.day.value;
  assert.equal('Day: ' + v.toLocaleString('en-US'), 'Day: 1,322');
  const r = M.sequential({ years: 6.3e6, genYears: 25, Gf: v, required: 205e6 });
  assert.equal(sceneM(r.fits.value), '191');
  // the lab's pace slider (scene.html K.day) cannot land on 1,322 by hand: its neighbours are 1,307 and 1,327
  const to = (x) => Math.round(5000 * Math.exp(-x * Math.log(5e6) / 1000));
  const x0 = Math.floor(1000 * Math.log(5000 / v) / Math.log(5e6));
  assert.deepEqual([to(x0 + 1), to(x0)], [1307, 1327]);
});
