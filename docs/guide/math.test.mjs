// Tests for docs/guide/math.js. Run: node --test docs/guide/math.test.mjs (no packages).
import test from 'node:test';
import assert from 'node:assert/strict';
import M from './math.js';

const near = (got, want, tol = 1e-9) =>
  assert.ok(Math.abs(got - want) <= tol * Math.max(1, Math.abs(want)), `got ${got}, want ${want}`);

const DAY = { years: 6.3e6, genYears: 25, Gf: 1322, required: 205e6 };

test('generations at Day inputs: T = 252,000', () => {
  near(M.generations(6.3e6, 25), 252000);
});

test('one after another at Day inputs: 190.6 fit, shortfall about 1,075,000', () => {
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
  assert.ok(Math.abs(r.ratio - 91600) < 300, `shortfall ${r.ratio}`);
});

test('selection budget at C = 300: 840 fit', () => {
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

test('neutral build-up: 19,353,600 since the split, N_anc 100,000 adds 15,360,000', () => {
  const r = M.neutral({ years: 6.3e6, genYears: 25, mu: 1.2e-8, L: 3.2e9, Nanc: 1e5, observed: 35e6 });
  near(r.sinceSplit.value, 19353600);
  near(r.ancestral.value, 15360000);
  near(r.total.value, 19353600 + 15360000);
  for (const x of [r.sinceSplit, r.ancestral, r.total, r.observed]) assert.equal(x.scope, M.TWO);
});

test("Day and Athos's ancestral term reproduces: 1.44 million at N 10,000, L 3e9 (claim B6a)", () => {
  const r = M.neutral({ years: 6.3e6, genYears: 25, mu: 1.2e-8, L: 3e9, Nanc: 1e4, observed: 35e6 });
  near(r.ancestral.value, 1.44e6);
});

test('never compare a per-lineage number with a two-lineage number', () => {
  const per = M.sequential(DAY).fits;
  const two = M.neutral({ years: 6.3e6, genYears: 25, mu: 1.2e-8, L: 3.2e9, Nanc: 1e4, observed: 35e6 }).total;
  assert.throws(() => M.compare(per, two), /scope mismatch/);
  assert.throws(() => M.compare(two, per), /scope mismatch/);
  assert.throws(() => M.compare(per, 5), TypeError);
});

test('bad inputs are refused', () => {
  assert.throws(() => M.generations(0, 25), RangeError);
  assert.throws(() => M.sequential({ ...DAY, Gf: 0 }), RangeError);
  assert.throws(() => M.haldane({ years: 1, genYears: 1, C: 300, share: 1.5, required: 1 }), RangeError);
});

test('every input names a source for both sides; N_anc is contested on both', () => {
  for (const [k, v] of Object.entries(M.INPUTS)) {
    for (const side of ['day', 'critics']) {
      assert.ok(typeof v[side].value === 'number' && v[side].value > 0, `${k}.${side}.value`);
      assert.ok(v[side].src && v[side].src.length > 5, `${k}.${side}.src`);
    }
  }
  assert.equal(M.INPUTS.Nanc.contested, true);
  assert.equal(M.INPUTS.Nanc.day.kind, 'contested');
  assert.equal(M.INPUTS.Nanc.critics.kind, 'contested');
  assert.equal(M.INPUTS.share.critics.kind, 'assumption');
  assert.ok(M.OBSERVED.src.includes('2005'));
});

test("Day's preset reproduces his three headline numbers", () => {
  const p = M.preset('day');
  near(M.sequential(p).fits.value, 252000 / 1322);
  near(M.haldane(p).fits.value, 840);
  near(M.neutral({ ...p, observed: M.OBSERVED.value }).ancestral.value, 4 * 1e4 * 1.2e-8 * 3.2e9);
});

test('number formatting', () => {
  assert.equal(M.fmt(1075435.2), '1.1 million');
  assert.equal(M.fmt(205e6), '205 million');
  assert.equal(M.fmt(19353600), '19.4 million');
  assert.equal(M.fmt(840), '840');
  assert.equal(M.fmt(190.62, 1), '190.6');
  assert.equal(M.fmt(252000), '252,000');
});
