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

  /*
   * The walk-through scene (scene.html) counts differences, not fractions, on
   * the letters compared (comparedLetters(), about 2.85 billion). One set of
   * formulas for both of its modes (FIX-BUILD-4 §2; review B4-01):
   *   every difference: expected = 2 mu L T + 4 N_anc mu L, line = 35 million;
   *   finished only:    expected = 2 mu L (T - LAG) + 4 N_anc mu L, line = 1.06% of L,
   * where LAG = P / (2 mu L) and P = (1.23% - 1.06%) of L, about 4.84 million, is
   * today's variation still inside the one-copy count (CSAC 2005; M-010, M-201).
   * The same P comes off both sides, so the gap (line - expected) is the same in
   * both modes whenever T > LAG, and fill_finished = (A - P) / (S - P).
   */

  /** Letters in both copies of one genome, used to turn new changes per baby into a rate per letter. */
  var LETTERS_PER_BABY = 6.4e9;
  function muFromBaby(baby) { return baby / LETTERS_PER_BABY; }
  function babyFromMu(mu) { return mu * LETTERS_PER_BABY; }

  /** Finished (fixed) differences: at most 1.06% of the compared letters (CSAC 2005; M-010). */
  var FIXED_MAX = 0.0106;
  function finishedCount() { return FIXED_MAX * comparedLetters(); }
  /** P: differences in today's count that have not finished spreading, 4.84 million. */
  function unfinishedCount() { return OBSERVED.count - finishedCount(); }
  /** LAG: generations the unfinished ones stand for, P / (2 mu L); 70,833 at 1.2e-8. */
  function lag(mu) {
    if (!(mu > 0)) throw new RangeError('mu must be > 0');
    return unfinishedCount() / (2 * mu * comparedLetters());
  }
  /** Day and Athos's own lag: 4 x 10,000 generations for a change to finish (claim B6a; M-203). */
  var DAY_LAG = 4 * 1e4;

  /**
   * The scene's jar. p: years, genYears, mu, Nanc, finished (bool), at (share of
   * the time walked, 0..1, default 1). newEach and pending are per-lineage counts;
   * ancestral, total and line are two-lineage counts.
   */
  function jar(p) {
    var T = generations(p.years, p.genYears);
    if (!(p.mu > 0) || !(p.Nanc >= 0)) throw new RangeError('mu must be > 0 and N_anc >= 0');
    var u = p.at == null ? 1 : p.at;
    var muL = p.mu * comparedLetters(), t = T * u, lagG = p.finished ? lag(p.mu) : 0;
    var newEach = scoped(muL * Math.max(0, t - lagG), PER, 'new differences finished on one side');
    var pending = scoped(muL * Math.min(t, lagG), PER, 'new differences not yet finished on one side');
    var ancestral = scoped(4 * p.Nanc * muL, TWO, 'already varying in the ancestor (contested)');
    var total = scoped(2 * newEach.value + ancestral.value, TWO, 'expected differences, both sides');
    var line = scoped(p.finished ? finishedCount() : OBSERVED.count, TWO,
      p.finished ? 'finished differences found today, at most' : 'differences found today');
    return {
      T: T, lag: lagG, perGeneration: muL,
      newEach: newEach, pending: pending, ancestral: ancestral, total: total, line: line,
      fill: compare(total, line), gap: line.value - total.value
    };
  }

  /**
   * Day's own comparison (review B4-04): his 4 x 10,000-generation lag taken off
   * the prediction only, against all 35 million. 66.7% at 65,000 ancestors.
   */
  function dayComparison(p) {
    var T = generations(p.years, p.genYears), muL = p.mu * comparedLetters();
    var total = scoped(2 * muL * Math.max(0, T - DAY_LAG) + 4 * p.Nanc * muL, TWO, 'expected, less Day\'s lag');
    var line = scoped(OBSERVED.count, TWO, 'differences found today');
    return { total: total, line: line, fill: compare(total, line) };
  }

  /**
   * "Make it work", critics' side: the one input that fills the jar exactly,
   * the others held. what: 'Nanc' | 'years' | 'mu'. Exact in both modes (B4-01):
   * the answer is the same with and without "finished only" while T > LAG.
   */
  function solveJar(p, what) {
    var L = comparedLetters(), T = generations(p.years, p.genYears);
    if (what === 'Nanc') {
      var j = jar(Object.assign({}, p, { Nanc: 0 }));
      return (j.line.value - j.total.value) / (4 * p.mu * L);
    }
    if (what === 'years') {
      var inh = jar(p).ancestral.value, line = jar(p).line.value;
      return ((line - inh) / (2 * p.mu * L) + (p.finished ? lag(p.mu) : 0)) * p.genYears;
    }
    if (what === 'mu') return OBSERVED.count / (L * (2 * T + 4 * p.Nanc));
    throw new Error('solveJar: unknown input ' + what);
  }

  /** "Make it work", Day's side: the pace (Gf) or the years that fit p.required. */
  function solveSequential(p, what) {
    var T = generations(p.years, p.genYears);
    if (what === 'Gf') return T / p.required;
    if (what === 'years') return p.required * p.Gf * p.genYears;
    throw new Error('solveSequential: unknown input ' + what);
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
      critics: { value: 6.5e4, kind: 'ours', src: "Our reading, not a critic's figure: Hobolth 2007's 65,000 (35,000 to 95,000) for the human-chimp ancestor, reproduced in the M-219 record (review B4-19). Critics say variation already in the ancestor counts (Mansfield, claim B6; Camestros, claim B6b) but give no ancestral size, and none has worked this term out from a study's numbers in print (claim B6a)" },
      alternatives: [
        { value: 6.5e4, src: 'Hobolth 2007: 65,000 (35,000 to 95,000), human-chimp ancestor, with its own split time (4.1 million years), reproduced in the M-219 record' },
        { value: 1.32e5, src: 'Yoo 2025: 132,000, the human-chimp-gorilla ancestor, older and shared with gorillas (population.Ne_ancestral_hc.yoo_2025_HCG); 137,500 at this page\'s mutation rate' },
        { value: 1.98e5, src: 'Yoo 2025: 198,000, the human-chimp-bonobo ancestor, our ancestor with chimps (population.Ne_ancestral_hc.yoo_2025_HCB); 206,000 at this page\'s mutation rate' }
      ],
      note: "No agreed value. Yoo's figures were worked out with Yoo's rate of 1.25e-8 per letter; at this page's 1.2e-8 they become 137,500 and 206,000 (x1.042, parameters.yaml population.Ne_ancestral_hc.yoo_2025_mu_rescaling; review B4-09). Hobolth's 65,000 comes with its own 4.1 million-year split, and its rate has not been checked. Using any of them mixes a study's population with Kong's rate and Day's 6.3 million years."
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

  /*
   * The scene's ancestor chips (FIX-BUILD-4 §3 and §4; owner, D-78), in the order
   * the story dial shows them. Yoo 2025's values are converted to this page's
   * 1.2e-8 per letter (x YOO_RESCALE, parameters.yaml
   * population.Ne_ancestral_hc.yoo_2025_mu_rescaling; review B4-09). McVicker 2009
   * is not rescaled: its rate is not comparable (Table 1 legend; FIX-BUILD-4 §3).
   * Kept apart from INPUTS.Nanc.alternatives, which index.html prints.
   */
  var YOO_RESCALE = 1.042;
  var ANCESTOR_CHIPS = [
    { value: 1e4, story: 'Day', title: 'Day’s figure',
      src: 'Day and Athos use 10,000, the modern human figure (Zenodo 22903977 p.3, claim B6a)' },
    { value: 6.5e4, story: '2007 study', title: 'A 2007 study (Hobolth), with its own split time',
      src: 'Hobolth 2007: 65,000 (35,000 to 95,000), human-chimp ancestor, with its own split time (4.1 million years), reproduced in the M-219 record' },
    { value: 9.9e4, range: [7.4e4, 1.4e5], story: '2009 study, with selection',
      title: 'A 2009 study (McVicker) that also models selection: 99,000 (74,000 to 140,000), with its own split time (240,000 generations)',
      src: 'McVicker, Gordon, Davis and Green 2009, PLoS Genet 5(5):e1000471, Table 1, row N_hc, autosomes: 9.9x10^4 (90% C.I. 7.4x10^4 to 1.4x10^5), neutral ancestral size; split fixed at 240,000 generations (FIX-BUILD-4 §3; gaps.md GAP-06)' },
    { value: 2.06e5, printed: 1.98e5, story: '2025 study',
      title: 'A 2025 study (Yoo): our ancestor with chimps; 198,000 as printed, 206,000 at this page’s mutation rate',
      src: 'Yoo 2025: 198,000, the human-chimp-bonobo ancestor (population.Ne_ancestral_hc.yoo_2025_HCB), x1.042 to this page\'s rate' },
    { value: 1.375e5, printed: 1.32e5, older: true, story: 'Older, with gorillas',
      title: 'The same 2025 study: the older ancestor, shared with gorillas too; 132,000 as printed, 137,500 at this page’s mutation rate',
      src: 'Yoo 2025: 132,000, the human-chimp-gorilla ancestor (population.Ne_ancestral_hc.yoo_2025_HCG), x1.042 to this page\'s rate' }
  ];
  /** The ancestor slider's top (review B4-09): above the converted 206,000. */
  var ANCESTOR_MAX = 2.2e5;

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
    LETTERS_PER_BABY: LETTERS_PER_BABY,
    muFromBaby: muFromBaby,
    babyFromMu: babyFromMu,
    FIXED_MAX: FIXED_MAX,
    finishedCount: finishedCount,
    unfinishedCount: unfinishedCount,
    lag: lag,
    DAY_LAG: DAY_LAG,
    jar: jar,
    dayComparison: dayComparison,
    solveJar: solveJar,
    solveSequential: solveSequential,
    YOO_RESCALE: YOO_RESCALE,
    ANCESTOR_CHIPS: ANCESTOR_CHIPS,
    ANCESTOR_MAX: ANCESTOR_MAX,
    preset: preset,
    fmt: fmt,
    pct: pct
  };
  root.GuideMath = api;
  if (typeof module === 'object' && module.exports) module.exports = api;
})(typeof globalThis !== 'undefined' ? globalThis : this);
