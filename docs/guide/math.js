/*
 * docs/guide/math.js: the formulas behind the three-calculation guide.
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
   * Calculation 1, at the pace measured in bacteria (M-001, Day's MITTENS 3.0):
   * changes that fit = T / G_f, set against changes needed on one lineage.
   */
  function sequential(p) {
    var T = generations(p.years, p.genYears);
    if (!(p.Gf > 0)) throw new RangeError('G_f must be > 0');
    var fits = scoped(T / p.Gf, PER, 'changes that fit at this pace');
    var needed = scoped(p.required, PER, 'changes needed on the human lineage');
    return { T: T, fits: fits, needed: needed, ratio: compare(needed, fits) };
  }

  /**
   * Calculation 2, neutral build-up on both lineages (M-219), PER LETTER
   * (review B2-01): since the split 2 mu T, plus ancestral variation 4 N_anc mu.
   * Both terms are pairwise (two-lineage) fractions of letters, as is the
   * observed 1.23%, so genome length drops out of the comparison.
   * p.observed is the observed fraction (default OBSERVED.fraction).
   */
  function neutral(p) {
    var T = generations(p.years, p.genYears);
    if (!(p.mu > 0) || !(p.Nanc >= 0)) throw new RangeError('mu must be > 0 and N_anc >= 0');
    var obs = p.observed == null ? OBSERVED.fraction : p.observed;
    if (!(obs > 0 && obs < 1)) throw new RangeError('observed must be a fraction of letters');
    var sinceSplit = 2 * p.mu * T;
    var ancestral = 4 * p.Nanc * p.mu;
    var total = scoped(sinceSplit + ancestral, TWO, 'expected differences per letter');
    var observed = scoped(obs, TWO, 'observed differences per letter');
    return {
      T: T,
      sinceSplit: scoped(sinceSplit, TWO, 'built up since the split, both lineages, per letter'),
      ancestral: scoped(ancestral, TWO, 'already varying in the ancestor (contested), per letter'),
      total: total,
      observed: observed,
      ratio: compare(observed, total)
    };
  }

  /**
   * Calculation 3, selection budget (M-801, Haldane via Nunney 2003):
   * selected changes that fit = T / C, set against share x changes needed,
   * both on one lineage. breakEven is the share at which the budget just
   * covers the need (review B2-04).
   */
  function haldane(p) {
    var T = generations(p.years, p.genYears);
    if (!(p.C > 0)) throw new RangeError('C must be > 0');
    if (!(p.share >= 0 && p.share <= 1)) throw new RangeError('share must be between 0 and 1');
    var fits = scoped(T / p.C, PER, 'selected changes that fit');
    var needed = scoped(p.share * p.required, PER, 'changes that need selection');
    var all = scoped(p.required, PER, 'changes needed on the human lineage');
    return { T: T, fits: fits, needed: needed, ratio: compare(needed, fits), breakEven: Math.min(1, compare(fits, all)) };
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
   * kind (critics' side): "same" (Day's value, both use it) | "sourced" |
   * "ours" (the audit's own reading, not a critic's published value, B2-03) |
   * "assumption" (no source; an assumption of this page).
   */
  var INPUTS = {
    years: {
      label: 'Time since the split',
      day: { value: 6.3e6, src: 'Day, MITTENS 3.0 (Zenodo 23003785 p.11, Q18)' },
      critics: { value: 6.3e6, kind: 'same', src: "Nesslig20 uses Day's 6.3 million (PS-02)" },
      note: "Published estimates run from about 5.5 to 8 million years (Yoo 2025; Langergraber 2012). 6.3 million is Yoo's upper figure (parameters.yaml t_div_years.yoo_2025). Day has also used 9 million (2019, t_div_years.day_2019) and, in a 2026-05-07 revision, 250,000 to 1.3 million (t_div_years.day_2026_05_07_revision); both unverified."
    },
    genYears: {
      label: 'Years per generation',
      day: { value: 25, src: 'Day, MITTENS 3.0 (Zenodo 23003785 p.11, Q18)' },
      critics: { value: 25, kind: 'same', src: "Nesslig20 uses Day's 25 (PS-02)" },
      note: 'Day has also used 20, 22, 29 and 32.5 elsewhere (parameters.yaml generation_time_years; the 32.5 has no verbatim quote yet).'
    },
    mu: {
      label: 'Mutation rate',
      day: { value: 1.2e-8, src: 'Day and Athos (Zenodo 22903977 p.3, claim B6a)' },
      critics: { value: 1.2e-8, kind: 'ours', src: "Our reading, not a critic's figure: the pedigree rate of Kong 2012 (parameters.yaml mutation.mu_per_site_per_gen.pedigree_human). Nesslig20 used 75 new mutations per generation (PS-01), which is about 2.3e-8 per letter if read over 3.2 billion letters; the audit reads 75 as a count over both copies of the genome, which gives about 1.2e-8. Nesslig20's own sum is 2 x 75 x 252,000 = 37.8 million (PS-02)" },
      note: 'Measured from parents and children ("pedigree" rate). Other such estimates run about 1.0 to 1.4e-8 (Keightley 2012).'
    },
    Nanc: {
      label: 'Ancestral population',
      contested: true,
      day: { value: 1e4, kind: 'contested', src: 'Day and Athos use 10,000, the modern human figure (Zenodo 22903977 p.3, claim B6a)' },
      critics: { value: 1.32e5, kind: 'ours', src: "Our reading, not a critic's figure: the lower of Yoo 2025's two values, 132,000 for the human-chimp-gorilla ancestor (parameters.yaml population.Ne_ancestral_hc.yoo_2025_HCG). Critics say variation already in the ancestor counts (Mansfield, claim B6; Camestros, claim B6b) but give no ancestral size, and none has worked this term out from Yoo's numbers in print (claim B6a)" },
      alternatives: [
        { value: 6.5e4, src: 'Hobolth 2007: 65,000 (35,000 to 95,000), reproduced in the M-219 record' },
        { value: 1.32e5, src: 'Yoo 2025: 132,000, human-chimp-gorilla ancestor (population.Ne_ancestral_hc.yoo_2025_HCG)' },
        { value: 1.98e5, src: 'Yoo 2025: 198,000, human-chimp-bonobo ancestor (population.Ne_ancestral_hc.yoo_2025_HCB)' }
      ],
      note: "No agreed value. Yoo's figures were worked out with Yoo's own mutation rate, which the audit has not recorded, so they are not converted to the rate used here, and the direction of that error is unknown. Using them also mixes Yoo's population with Kong's rate and Day's 6.3 million years."
    },
    share: {
      label: 'Share that needed selection',
      contested: true,
      day: { value: 1, src: "Day divides all the required changes by Haldane's count (Zenodo 18168236, Q48; object M-802)" },
      critics: { value: 0.02, kind: 'assumption', src: "Our assumption: 2%, Day's own ceiling on the adaptive part of the genome (Q122). That is a share of the genome, not of the differences, so it is only a stand-in. Critics say the limit counts selected changes only (Nesslig20, PS-04) but give no share" },
      note: 'Nobody on either side has given a measured whole-genome share.'
    },
    Gf: {
      label: 'Generations per change',
      contested: true,
      day: { value: 1322, src: 'Day, from the long-term bacterial experiment: 60,000 generations / 45.4 changes (Zenodo 23003785 p.6, Q58)' },
      critics: { value: 1322, kind: 'same', src: 'Critics give no value: they reject carrying a bacterial pace over to humans (objects M-103, M-713). The button leaves it unchanged' },
      note: "Day's other readings of the same experiment give 909 to 1,587 (parameters.yaml ltee.gens_per_fixation); he has also used 1,600 (2019, unverified) and, on his blog, 4,615 (ltee.gens_per_fixation.day_ns_only_parallel_max)."
    },
    C: {
      label: "Haldane's number",
      day: { value: 300, src: 'Day citing Haldane 1957 (Zenodo 18168236, Q47)' },
      critics: { value: 300, kind: 'same', src: 'The arithmetic 30 / 0.10 = 300 is accepted (Nesslig20; Nunney 2003 p.186; object M-801)' },
      note: "Generations per selected change. Nunney 2003's simulations give about 6 to 210 with plenty of new mutations (fewer than 300: the critics' side), and about 470 to 500 with few (more than 300: Day's side) (M-801 record)."
    },
    required: {
      label: 'What counts as a change',
      choices: [
        { value: 2.05e8, src: 'All differences, letters and whole stretches: 205 million per lineage (Day, Zenodo 23003785 p.1 and p.11, Q14, Q15)' },
        { value: 1.75e7, src: 'Single letters only: 17.5 million per lineage (Day, Zenodo 23003785 p.12, Q16)' }
      ],
      day: { value: 2.05e8, src: 'Day, MITTENS 3.0 headline (Q14)' },
      critics: { value: 1.75e7, kind: 'sourced', src: "Day's own single-letter figure (Q16); critics object that the 410 million mixes letters with whole stretches (Neukamm via Nesslig20, PS-05)" },
      note: 'The counts compare one human genome with one chimp genome, so not every difference is fixed in either species: fixed differences are 1.06% of letters or less, against 1.23% in all (CSAC 2005, parameters.yaml divergence.snv_divergence_fraction.csac_2005_fixed_max; Nesslig20, PS-03).'
    }
  };

  /** Observed single-letter differences between one human and one chimp genome (two-lineage). */
  var OBSERVED = {
    fraction: 0.0123,
    count: 3.5e7,
    src: 'Chimpanzee Sequencing Consortium 2005: 1.23% of the letters compared (parameters.yaml divergence.snv_divergence_fraction.csac_2005_total), 35 million differences (divergence.snv_differences_total); Day uses the same 35 million (Q15)',
    note: 'Counted on the part of the two genomes that lines up letter for letter, about 2.85 billion letters (35 million / 1.23%), not all 3.2 billion.'
  };

  /** Letters compared in the observed count: 35 million / 1.23%, about 2.85 billion. */
  function comparedLetters() { return OBSERVED.count / OBSERVED.fraction; }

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

  /** A share as a per cent with two significant figures: 100%, 2%, 0.0048%. */
  function pct(share) {
    var p = share * 100;
    if (p >= 10) return Math.round(p) + '%';
    var s = Number(p.toPrecision(2));
    return s.toLocaleString('en-US', { maximumSignificantDigits: 2 }) + '%';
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
    comparedLetters: comparedLetters,
    preset: preset,
    fmt: fmt,
    pct: pct
  };
  root.GuideMath = api;
  if (typeof module === 'object' && module.exports) module.exports = api;
})(typeof globalThis !== 'undefined' ? globalThis : this);
