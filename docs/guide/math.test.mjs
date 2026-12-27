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
