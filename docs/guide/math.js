/*
 * docs/guide/math.js: the formulas behind the three-calculation page.
 *
 * Plain script, no build step. In the browser it sets window.GuideMath;
 * in Node (`node --test docs/guide/math.test.mjs`) it is loaded as CommonJS.
 *
 * Every number carries a scope: "per-lineage" (the human line alone, since the
 * split) or "two-lineage" (human plus chimp, the pairwise count between the two
 * genomes). compare() refuses to set numbers of different scope side by side.
 *
 * Sources: ids are the audit's own (Q.. = docs/research/sources/quotes-day.md,
 * PS-.. = quotes-critics.md, parameters.yaml keys, math-map objects M-...).
 */
(function (root) {
  'use strict';

  var PER = 'per-lineage';
  var TWO = 'two-lineage';

  function scoped(value, scope, what) {
    return { value: value, scope: scope, what: what };
  }

  /** Generations since the split: T = years / years per generation. */
  function generations(years, genYears) {
    if (!(years > 0) || !(genYears > 0)) throw new RangeError('years and years per generation must be > 0');
    return years / genYears;
  }

  /**
   * Calculation 1, one after another (M-001, Day's MITTENS 3.0):
   * changes that fit = T / G_f, set against changes needed on one lineage.
   */
  function sequential(p) {
    var T = generations(p.years, p.genYears);
    if (!(p.Gf > 0)) throw new RangeError('G_f must be > 0');
    var fits = scoped(T / p.Gf, PER, 'changes that fit, one after another');
    var needed = scoped(p.required, PER, 'changes needed on the human lineage');
    return { T: T, fits: fits, needed: needed, ratio: compare(needed, fits) };
  }

  /**
   * Calculation 2, neutral build-up on both lineages (M-219):
   * since the split 2 mu L T, plus ancestral variation 4 N_anc mu L.
   * Both terms are pairwise (two-lineage), as is the observed count.
   */
  function neutral(p) {
    var T = generations(p.years, p.genYears);
    var sinceSplit = 2 * p.mu * p.L * T;
    var ancestral = 4 * p.Nanc * p.mu * p.L;
    var total = scoped(sinceSplit + ancestral, TWO, 'expected single-letter differences');
    var observed = scoped(p.observed, TWO, 'observed single-letter differences');
    return {
      T: T,
      sinceSplit: scoped(sinceSplit, TWO, 'built up since the split, both lineages'),
      ancestral: scoped(ancestral, TWO, 'already varying in the ancestor (contested)'),
      total: total,
      observed: observed,
      ratio: compare(observed, total)
    };
  }

  /**
   * Calculation 3, selection budget (M-801, Haldane via Nunney 2003):
   * selected changes that fit = T / C, set against share x changes needed,
   * both on one lineage.
   */
  function haldane(p) {
    var T = generations(p.years, p.genYears);
    if (!(p.C > 0)) throw new RangeError('C must be > 0');
    if (!(p.share >= 0 && p.share <= 1)) throw new RangeError('share must be between 0 and 1');
    var fits = scoped(T / p.C, PER, 'selected changes that fit');
    var needed = scoped(p.share * p.required, PER, 'changes that need selection');
    return { T: T, fits: fits, needed: needed, ratio: compare(needed, fits) };
  }

  /** a.value / b.value, only when both have the same scope. */
  function compare(a, b) {
    if (!a || !b || !a.scope || !b.scope) throw new TypeError('compare() needs two scoped numbers');
    if (a.scope !== b.scope) {
      throw new Error('scope mismatch: ' + a.what + ' is ' + a.scope + ', ' + b.what + ' is ' + b.scope);
    }
    return a.value / b.value;
  }

  /*
   * Inputs. Each value names whose it is and where it comes from.
   * kind: "sourced" | "assumption" | "contested" | "same" (critics use Day's value).
   */
  var INPUTS = {
    years: {
      label: 'Years since the split',
      day: { value: 6.3e6, src: 'Day, MITTENS 3.0 (Zenodo 23003785 p.11, Q18)' },
      critics: { value: 6.3e6, kind: 'same', src: "Nesslig20 uses Day's 6.3 million (PS-02)" },
      note: 'Published estimates run from about 5.5 to 8 million years (Yoo 2025; Langergraber 2012).'
    },
    genYears: {
      label: 'Years per generation',
      day: { value: 25, src: 'Day, MITTENS 3.0 (Zenodo 23003785 p.11, Q18)' },
      critics: { value: 25, kind: 'same', src: "Nesslig20 uses Day's 25 (PS-02)" },
      note: 'Day has also used 20, 22 and 29 elsewhere (parameters.yaml generation_time_years).'
    },
    mu: {
      label: 'Mutation rate (per letter per generation)',
      day: { value: 1.2e-8, src: 'Day and Athos (Zenodo 22903977 p.3, claim B6a)' },
      critics: { value: 1.2e-8, kind: 'same', src: 'Pedigree rate, Kong 2012 (parameters.yaml mutation.mu_per_site_per_gen.pedigree_human); both sides use it' },
      note: 'Other pedigree estimates run about 1.0 to 1.4e-8 (Keightley 2012).'
    },
    Nanc: {
      label: 'Ancestral population size (N_anc)',
      contested: true,
      day: { value: 1e4, kind: 'contested', src: 'Day and Athos use 10,000, the modern human figure (Zenodo 22903977 p.3, claim B6a)' },
      critics: { value: 1.32e5, kind: 'contested', src: 'Yoo 2025, human-chimp-gorilla ancestor (parameters.yaml population.Ne_ancestral_hc.yoo_2025_HCG), cited against Day at B6a' },
      note: "No agreed value. Hobolth 2007 gives 65,000 (35,000 to 95,000); Yoo 2025 gives 132,000 to 198,000, but that figure depends on Yoo's own mutation rate, which the audit has not yet rescaled (open item)."
    },
    share: {
      label: 'Share of changes that need selection',
      day: { value: 1, src: "Day divides all the required changes by Haldane's count (Zenodo 18168236, Q48; object M-802)" },
      critics: { value: 0.02, kind: 'assumption', src: "Assumption: 2%, Day's own ceiling on the adaptive part of the genome (Q122). Critics say the limit counts selected changes only (Nesslig20, PS-04) but give no share" },
      note: 'Nobody on either side has given a measured whole-genome share. This slider is the open question.'
    },
    Gf: {
      label: 'Generations per change (G_f)',
      day: { value: 1322, src: 'Day, from the bacterial long-term experiment: 60,000 / 45.4 (Zenodo 23003785 p.6, Q58)' },
      critics: { value: 1322, kind: 'same', src: 'Critics give no value: they reject carrying a bacterial rate over to humans (objects M-103, M-713). The button leaves it unchanged' },
      note: "Day's other readings of the same experiment give 909 to 1,587 (parameters.yaml ltee.gens_per_fixation)."
    },
    C: {
      label: "Haldane's number (generations per selected change)",
      day: { value: 300, src: 'Day citing Haldane 1957 (Zenodo 18168236, Q47)' },
      critics: { value: 300, kind: 'same', src: 'The arithmetic 30 / 0.10 = 300 is accepted (Nesslig20; Nunney 2003 p.186; object M-801)' },
      note: "Nunney 2003's simulations give about 6 to 500 generations, depending on population size and mutation supply."
    },
    L: {
      label: 'Genome length (letters)',
      choices: [
        { value: 3.2e9, src: 'Day, MITTENS 3.0 (Zenodo 23003785 s6.4 p.11, Q135)' },
        { value: 3.0e9, src: 'Day and Athos (Zenodo 22903977 p.3)' }
      ],
      day: { value: 3.2e9, src: 'Day, MITTENS 3.0 (Zenodo 23003785 s6.4 p.11, Q135)' },
      critics: { value: 3.2e9, kind: 'same', src: 'same as Day' }
    },
    required: {
      label: 'What counts as a change',
      choices: [
        { value: 2.05e8, src: 'All differences, 205 million per lineage (Day, Zenodo 23003785 p.1 and p.11, Q14, Q15)' },
        { value: 1.75e7, src: 'Single-letter changes only, 17.5 million per lineage (Day, Zenodo 23003785 p.12, Q16)' }
      ],
      day: { value: 2.05e8, src: 'Day, MITTENS 3.0 headline (Q14)' },
      critics: { value: 1.75e7, kind: 'sourced', src: "Day's own single-letter figure (Q16); critics object that the 410 million mixes letters with whole stretches (Neukamm via Nesslig20, PS-05)" }
    }
  };

  /** Observed single-letter differences between one human and one chimp genome (two-lineage). */
  var OBSERVED = {
    value: 3.5e7,
    src: 'Chimpanzee Sequencing Consortium 2005 (parameters.yaml divergence.snv_differences_total); Day uses the same 35 million (Q15)',
    note: 'Counted on the aligned part of the genome (about 2.4 to 2.85 billion letters), not all 3.2 billion; it also includes differences still varying within each species.'
  };

  function preset(side) {
    var out = {};
    Object.keys(INPUTS).forEach(function (k) { out[k] = INPUTS[k][side].value; });
    return out;
  }

  /** Compact number formatting for labels: 1,075,435 / 19.4 million / 0.000000012. */
  function fmt(x, digits) {
    if (!isFinite(x)) return String(x);
    var a = Math.abs(x);
    if (a >= 1e6) {
      var m = x / 1e6;
      return (m >= 100 ? Math.round(m).toLocaleString('en-US') : m.toFixed(digits == null ? 1 : digits)) + ' million';
    }
    if (a >= 1000) return Math.round(x).toLocaleString('en-US');
    if (a >= 10) return x.toFixed(digits == null ? 0 : digits);
    if (a >= 0.1) return x.toFixed(digits == null ? 1 : digits);
    if (a === 0) return '0';
    return x.toExponential(1);
  }

  var api = {
    PER: PER, TWO: TWO,
    generations: generations,
    sequential: sequential,
    neutral: neutral,
    haldane: haldane,
    compare: compare,
    scoped: scoped,
    INPUTS: INPUTS,
    OBSERVED: OBSERVED,
    preset: preset,
    fmt: fmt
  };
  root.GuideMath = api;
  if (typeof module === 'object' && module.exports) module.exports = api;
})(typeof globalThis !== 'undefined' ? globalThis : this);
