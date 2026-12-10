# Literature candidates for the 16 math families (D-44, search only)

Brief: `research/checks/briefs/owner-D44-lit-search-1.md`. Searched 2026-12-10. Nothing here is a finding. Every entry is a **candidate** for the math team to confirm and turn into a `literature:` field card by card (`docs/research/math/WORKLIST.md`). No object, bib, claim or ledger file was edited. No full text was downloaded; nothing fetched was executed; no paywall or bot challenge was bypassed. No quote is recorded, so no locator is needed.

## Legend

Each candidate line starts with a role tag and ends with an evidence tag and an access note.

- Role tags: `[maths]` derivation or model source; `[exp]` experiment or data paper; `[rel-main]` related research with maths, mainstream; `[rel-ID]` related research with maths, ID or creationist authors (hard rule 1: scrutiny equal on both sides; the ID entries are listed with the same fields, and none is endorsed or dismissed here).
- Evidence tag: **S** = the title, citation or URL came back in a web-search result of 2026-12-10 and I did not open the page (details come from a search-engine summary, so volume, pages and DOI need checking); **F** = I fetched the page text on 2026-12-10; **M** = from my own memory only (a lead; verify before use; DOIs given only where I am fairly sure, marked "DOI unverified").
- Access: `OA` = a free full-text URL appeared in the search results; `paywalled` = publisher page only; `OA but bot-blocked` = free copy exists but my fetch hit a bot challenge (PMC returned a verification screen to WebFetch on 2026-12-10, so every PMC link below is "OA, not opened by me"); `access unknown` = not checked.
- "In bib?" was checked by grep of `docs/research/sources/bib-*.md` on 2026-12-10. Keys quoted are from `bib-literature.md` unless stated.
- Material after June 2026: the only item that may fall after the knowledge cutoff is Akbari et al., Nature 2026 (family 13). I could not fetch it (the PDF exceeded the fetch size limit), so only its existence as listed in a search result is recorded.

---

## 1. Neutral fixation probability and time: 1/(2N), 4Ne, its variance [M-203, M-606, M-209]

**Maths sources**
- [maths] Kimura M. 1962. On the probability of fixation of mutant genes in a population. Genetics 47(6):713-719. DOI 10.1093/genetics/47.6.713. Single new mutant, p = 1/(2N). S; OA (PDF copy at https://www.zoology.ubc.ca/~mmosmond/let/pdfs/Kimura_1962.pdf; PMC id seen only in a Wikipedia list, unverified).
- [maths] Kimura M, Ohta T. 1969. The average number of generations until fixation of a mutant gene in a finite population. Genetics 61(3):763-771. PubMed 17248440. Mean time about 4Ne for a neutral allele (a 2012 Genetics paper credits it for this). S; OA (PMC1212xxx not confirmed).
- [maths] Kimura M. 1970. The length of time required for a selectively neutral mutant to reach fixation through random frequency drift in a finite population. Genet Res 15(1):131-133. Distribution of the fixation time (search summary: in units of 4Ne generations, mean 1 and sd 0.538). Cambridge id S0016672300001439. S; paywalled or OA unknown.
- [maths] Narain P. 1970. Variance of the neutral fixation time, diffusion approach (named in a later note; full citation not retrieved). S; access unknown.
- [maths] A Genet Res paper titled "The average number and the variance of generations at particular gene frequency in the course of fixation of a mutant gene in a finite population" (Cambridge id S0016672300014324; authors and year not read). S; access unknown.
- [maths] Kimura M, Ohta T. 1969. The average number of generations until extinction of an individual mutant gene in a finite population. Genetics 63:701-709. M (DOI unverified).
- [maths] Wright S. 1931. Evolution in Mendelian populations. Genetics 16:97-159. Source of the 1/(2N) drift setup. M.
- [maths] Kimura M. 1983. The Neutral Theory of Molecular Evolution. Cambridge UP; Crow JF, Kimura M. 1970. An Introduction to Population Genetics Theory. Both in bib.

**Experimental or data papers.** The quantity is a theoretical expectation; the closest tests are allele-age and time-to-fixation counts in lab populations (for example the LTEE papers under family 9) and allele-age work. None found specific to the neutral 4Ne mean or its variance in this search.

**Related research with maths**
- [rel-main] Waxman D. 2012 (Genetics; title not read; cited in results for the 4Ne mean under constant size). S.
- [rel-main] Chalub FACC. 2022. Solution of the neutral Kimura equation with two integral constraints. arXiv:2208.00148. In bib (Chalub2022).
- [rel-main] Kimura 1970 sd about 0.538 x 4Ne is the variance source for M-209 if it is a per-allele variance; check against the object.
- [rel-ID] None found.

**In bib?** Yes: Kimura1962, KimuraOhta1969, Kimura1983, CrowKimura1970, Chalub2022. Not in bib: Kimura 1970 (Genet Res), Narain 1970, Wright 1931.
**Search record.** 2026-12-10, WebSearch (general engine). Queries: "Kimura Ohta 1969 average number of generations until fixation ... variance of fixation time"; "Kimura 1962 probability of fixation of mutant genes Genetics 47:713 PMC"; "Kimura 1970 distribution of fixation time neutral allele variance; Narain 1970 ...". ID side: none found (no ID-authored query run for this family).

---

## 2. Beneficial fixation probability and sweep time: about 2s, (2/s) ln(2Ns), overlapping generations [M-601, M-602, M-105, M-411, M-708]

**Maths sources**
- [maths] Haldane JBS. 1927. A mathematical theory of natural and artificial selection, Part V (selection and mutation). Proc Camb Phil Soc 23(7):838-844; the 2s fixation result is usually credited to the branching-process paper of the same series, Math Proc Camb Phil Soc 23:607-615 (a Wikipedia table lists "23:607-615"; I could not confirm which Part). DOI unverified. S; paywalled.
- [maths] Kimura 1962 (as family 1; also gives 2s for small s and large N).
- [maths] Fisher RA. 1922/1930 (branching-process background). M.
- [maths] Maynard Smith J, Haigh J. 1974. The hitch-hiking effect of a favourable gene. Genet Res 23(1):23-35. DOI 10.1017/S0016672300014634 (from the Cambridge identifier). S; PDF copy at https://www.stat.purdue.edu/~doerge/BIOINFORM.D/FALL15/HitchHiking.pdf (class-hosted; check licence before relying).
- [maths] Kaplan NL, Hudson RR, Langley CH. 1989. The "hitchhiking effect" revisited. Genetics 123:887-899. M.
- [maths] Stephan W, Wiehe THE, Lenz MW. 1992. The effect of strongly selected substitutions on neutral polymorphism: analytical results based on diffusion theory. Theor Popul Biol 41:237-254. M. A Duke lecture-note source (https://sites.math.duke.edu/~rtd/JS/ds0402.pdf, S) says the sweep duration there is written (2/s) ln(2N-1); it did not show ln(2Ns). So the (2/s) ln(2Ns) form in the object must be checked against the original; do not assume it is in Stephan et al.
- [maths] Durrett R, Schweinsberg J. 2004. Approximating selective sweeps. Theor Popul Biol 66:129-138 (inferred from the file name "ds0402" only). M.
- [maths] Otto SP, Whitlock MC. 1997. The probability of fixation in populations of changing size. Genetics 146:723-733. PMC1208011 appeared among results (not verified). S; OA but not opened.
- [maths] Overlapping generations: Moran PAP. 1962. The Statistical Processes of Evolutionary Theory. Oxford. M. Also Waxman D. 2011. A unified treatment of the probability of fixation when population size and the strength of selection change over time. Genetics 188:907 (M); Uecker H, Hermisson J. 2011. On the fixation process of a beneficial mutation in a variable environment. Genetics 188:915 (M).
- [maths] Hermisson J, Pennings PS. 2005 (soft sweeps); Messer PW, Petrov DA. 2013. In bib.

**Experimental or data papers**
- [exp] Sweep-time and fixation-probability tests: Barrick 2009, Tenaillon 2016, Good 2017 (all in bib; LTEE). Also Lang GI et al. 2013 Nature 500:571 on 40 yeast populations (M).
- [exp] Gerrish PJ, Lenski RE. 1998 (clonal interference changes the realised fixation probability; see family 8).

**Related research with maths**
- [rel-main] A 2019 bioRxiv preprint (https://www.biorxiv.org/content/biorxiv/early/2019/07/16/704577.full.pdf; authors and title not read) argues Haldane's 2s is better read as an establishment probability than as a fixation probability. S. Relevant to the wording of M-601.
- [rel-main] A Genet Res 2008 paper "Fixation probability of beneficial mutations in a fluctuating population" (Cambridge id S0016672300000013; authors not read). S; OA unknown.
- [rel-main] Gerrish and Lenski 1998 (see family 8); Weissman and Barton 2012 (family 8).
- [rel-ID] None found specific to the 2s derivation. ID-side use of 2s comes through the waiting-time work in family 10 (Behe, Durrett and Schmidt exchange; Hössjer 2021).

**In bib?** Yes: HermissonPennings2005, MesserPetrov2013, Kimura1962, Barrick2009, Tenaillon2016, Good2017. Not in bib: Haldane 1927, Maynard Smith and Haigh 1974, Kaplan et al. 1989, Stephan et al. 1992, Otto and Whitlock 1997, Moran 1962, Waxman 2011, Uecker and Hermisson 2011.
**Search record.** 2026-12-10, WebSearch. Queries: "Haldane 1927 mathematical theory ... fixation probability 2s"; "sweep duration (2/s) ln(2Ns) selective sweep time ... Stephan Wiehe Lenz 1992"; "Maynard Smith Haigh 1974 hitch-hiking ..."; "fixation probability overlapping generations Moran model beneficial mutation 2s Ne/N Otto Whitlock 1997 ...". The ln(2Ns) form: not found in any result.

---

## 3. Substitution rate k = mu: finite windows, transients after size change, fluctuating census [M-201, M-204, M-208, M-210, M-111]

**Maths sources**
- [maths] Kimura M. 1968. Evolutionary rate at the molecular level. Nature 217:624-626. DOI 10.1038/217624a0. In bib.
- [maths] Kimura 1983 (book), Kimura and Ohta 1969 (as above). In bib.
- [maths] Ohta T. 1972. Population size and rate of evolution. J Mol Evol 1:305-314. Appears in a PMC reference list (S); DOI unverified; access unknown.
- [maths] Kimura M, Ohta T. 1971. Protein polymorphism as a phase of molecular evolution. Nature 229:467-469. S (title seen); M for pages.
- [maths] Gillespie JH. 1991. The Causes of Molecular Evolution. Oxford UP. Not found in search; M.
- [maths] Balloux F, Lehmann L. 2012. Substitution rates at neutral genes depend on population size under fluctuating demography and overlapping generations. Evolution 66(2):605-611. DOI 10.1111/j.1558-5646.2011.01458.x. OA copy at https://serval.unil.ch/notice/serval:BIB_2B87D605B70D and https://core.ac.uk/download/33149249.pdf (core PDF may be the Lehmann 2014 text; not verified). S.
- [maths] Lehmann L. 2014. Stochastic demography and the neutral substitution rate in class-structured populations. Genetics 197(1):351-360. PMC4012492. Neutral rate equals an effective mutation rate; reduces to mu with a uniform mutation rate. S; OA, not opened.
- [maths] de Koning APJ, De Sanctis B. (author list not fully read). The rate of molecular evolution when mutation may not be weak. bioRxiv 259507 (2018), no published version found. https://www.biorxiv.org/content/10.1101/259507v2.full.pdf. Recurrent mutation makes the clock rate depend on population size when theta is large. S; OA preprint.

**Experimental or data papers**
- [exp] The plague-lineage simulations that motivated Balloux and Lehmann (cited as "Acceleration of the molecular clock at apparently strictly neutral genes during episodes of population expansion of the plague"; authors not read). S.
- [exp] Time dependency of molecular rate estimates: Ho SYW et al. 2005. MBE 22:1561. M. Moorjani 2016, Hwang and Green 2004, Phung 2016 (in bib) bear on rate variation.
- [exp] Lanfear R, Kokko H, Eyre-Walker A. 2014. Population size and the rate of evolution. Trends Ecol Evol 29:33-41. M (review with data).

**Related research with maths**
- [rel-main] Goldstein-type biophysical model finding that population-size changes in either direction give transient substitution-rate increases (PMC3787666 appeared in results; author and title not confirmed). S; OA, not opened.
- [rel-main] Draghi JA, Parsons TL, Plotkin JB. 2011. Genetics (title not read): epistasis among neutral mutations in an adapting asexual population raises the rate above Kimura's value; draghi_parsons_plotkin_2011.pdf at https://draghi.biol.vt.edu/. S; OA.
- [rel-main] Allen et al. 2015 (PMC4342344): asymmetric spatial structure can make K differ from u. Title not read. S.
- [rel-main] Razeto-Barry 2012 (in bib).
- [rel-ID] None found.

**In bib?** Yes: Kimura1968, Kimura1983, KimuraOhta1969, BallouxLehmann2012, Razeto2012, Moorjani2016, Phung2016. Not in bib: Lehmann 2014, Ohta 1972, Kimura and Ohta 1971, Gillespie 1991, de Koning and De Sanctis, Draghi 2011, Lanfear 2014.
**Search record.** 2026-12-10, WebSearch. Queries: "substitution rate equals mutation rate neutral theory population size changes transient ..."; "Balloux Lehmann 2012 ..."; "Ohta 1972 substitutional load ...; Gillespie 1991 ..."; "Lehmann 2014 Genetics ..."; "de Koning Gu Pollock neutral molecular clock ...". Gillespie 1991 not located. ID side: none found.

---

## 4. Ne from census and offspring variance Vk; Ne/N ratios [M-205, M-206, M-217]

**Maths sources**
- [maths] Wright S. 1931 (Genetics 16:97) and 1938 (Science 87:430; in bib as Wright1938). M.
- [maths] Kimura M, Crow JF. 1963. The measurement of effective population number. Evolution 17:279-288 (a search result gave 279-292; check). Variance effective size with mean and variance of progeny number. S.
- [maths] Crow JF, Kimura M. 1970 (book; p. 362 for the bisexual constant-size form per a mitochondrial-Ne paper, S). In bib. I could not confirm the exact form Ne = (4N-2)/(Vk+2) in any result.
- [maths] Crow JF, Denniston C. 1988 (inbreeding versus variance Ne; named in results). S.
- [maths] Felsenstein J. 1971. Inbreeding and variance effective numbers in populations with overlapping generations. Genetics 68:581-597. M. Hill WG. 1972. Effective size of populations with overlapping generations. Theor Popul Biol 3:278-289. M.
- [maths] Sjödin P, Kaj I, Krone S, Lascoux M, Nordborg M. 2005. On the meaning and existence of an effective population size. Genetics 169:1061-1070. M (not located).
- [maths] Charlesworth B. 2009 (Nat Rev Genet 10:195). In bib.

**Experimental or data papers**
- [exp] Frankham R. 1995. Ne/N ratios in wildlife: a review. Genet Res 66:95-107. 192 estimates, 102 species (per a later summary, S). In bib. OA PDF listed (cambridge.org content view, not opened).
- [exp] Palstra FP, Fraser DJ. 2012. Effective/census population size ratio estimation: a compendium and appraisal. Ecol Evol 2:2357 (journal and pages M; title S). S; OA reported.
- [exp] Palstra FP, Ruzzante DE. 2008. Genetic estimates of contemporary effective population size. Mol Ecol 17:3428. M (not located).
- [exp] Waples RS. 2016. Life-history traits and effective population size in species with overlapping generations revisited: the importance of adult mortality. Heredity 117:241-250. https://www.nature.com/articles/hdy201629 (S, OA copy listed).
- [exp] Clarke et al. 2024 and Waples 2024 (The Ne/N ratio in applied conservation), both Evolutionary Applications; titles/authors only from a secondary summary; PMC11078298. S.
- [exp] Human Ne: Takahata 1993 (in bib), Tenesa 2007, Browning 2015 etc. (in bib).

**Related research with maths**
- [rel-main] Nunney L. 1993. The influence of mating system and overlapping generations on effective population size. Evolution 47:1329-1341. M (cited as basis for the life-history Ne/N tradition, S).
- [rel-main] Eldon and Wakeley 2006 and Hedgecock and Pudovkin 2011 (family 5) show Ne/N can be far below 0.5 under skewed offspring distributions.
- [rel-ID] None found. (Day's use of Ne/N of 0.01 comes up under family 15, M-120.)

**In bib?** Yes: Frankham1995, Wright1938, CrowKimura1970, Charlesworth2009, Takahata1993, Tenesa2007, Browning2015. Not in bib: Kimura and Crow 1963, Felsenstein 1971, Hill 1972, Nunney 1993, Sjödin 2005, Palstra and Fraser 2012, Palstra and Ruzzante 2008, Waples 2016, Clarke 2024.
**Search record.** 2026-12-10, WebSearch. Queries: "effective population size variance in offspring number Ne = (4N-2)/(Vk+2) Crow Kimura Wright 1931 ..."; "Palstra Fraser 2012 ... Palstra Ruzzante 2008 ..."; "Waples 2022 Ne/N ratio review; Nunney 1993 ...; Hill 1972". Waples 2022 not found.

---

## 5. Sweepstakes reproduction, Cannings and multiple-merger models [M-216, M-507]

**Maths sources**
- [maths] Cannings C. 1974. The latent roots of certain Markov chains arising in genetics: a new approach, I. Haploid models. Adv Appl Prob 6:260-290. In bib (DOI marked unconfirmed there).
- [maths] Eldon B, Wakeley J. 2006. Coalescent processes when the distribution of offspring number among individuals is highly skewed. Genetics 172(4):2621-2633. PMC1456405 (appeared in results; not opened). Five limit processes; fitted to Pacific oyster data. S; OA.
- [maths] Pitman J. 1999. Coalescents with multiple collisions. Ann Probab 27:1870-1902; Sagitov S. 1999. J Appl Probab 36:1116-1125; Möhle M, Sagitov S. 2001. Ann Probab 29:1547-1562; Schweinsberg J. 2003. Stoch Proc Appl 106:107-139. All M.
- [maths] Sjödin et al. 2005 (family 4). M.

**Experimental or data papers**
- [exp] Hedgecock D, Pudovkin AI. 2011. Sweepstakes reproductive success in highly fecund marine fish and shellfish: a review and commentary. Bull Mar Sci 87(4):971-1002. S; access unknown.
- [exp] Hedgecock D. 1994 (proposed sweepstakes model; cited in a result). S.
- [exp] Eldon and Wakeley 2006 fit (about 8% of the population replaced by one parent's offspring, per a search summary). S.
- [exp] Árnason E et al. 2023 (Mol Ecol; sweepstakes reproduction in Atlantic cod). M.

**Related research with maths**
- [rel-main] Eldon B, Wakeley J. 2008 (linkage disequilibrium) and 2009 (FST under skewed offspring distribution; wakeleylab.oeb.harvard.edu pages). S.
- [rel-main] arXiv:2601.09537 and arXiv:1203.4950v2 appeared in results (titles not read). S; OA arXiv; content unknown.
- [rel-ID] None found.

**In bib?** Yes: Cannings1974. Not in bib: Eldon and Wakeley 2006, Hedgecock and Pudovkin 2011, Pitman 1999, Sagitov 1999, Möhle and Sagitov 2001, Schweinsberg 2003.
**Search record.** 2026-12-10, WebSearch. Queries: "sweepstakes reproduction multiple merger coalescent Eldon Wakeley 2006 ..."; "Hedgecock Pudovkin 2011 ...; Cannings model Ne Sjödin ...". Sjödin 2005 not returned.

---

## 6. Divergence = 2 mu T + theta_anc; Jukes-Cantor [M-219, M-912, M-921]

**Maths sources**
- [maths] Jukes TH, Cantor CR. 1969. Evolution of protein molecules. In: Munro HN (ed), Mammalian Protein Metabolism, Academic Press, pp 21-132. Correction d = -(3/4) ln(1 - (4/3)p) shown in an MIT lecture note. S; access unknown (book chapter).
- [maths] Hudson RR, Kreitman M, Aguadé M. 1987. A test of neutral molecular evolution based on nucleotide data (HKA). Genetics 116:153-159. M.
- [maths] Nei M, Li WH. 1979. Mathematical model for studying genetic variation in terms of restriction endonucleases. PNAS 76:5269-5273 (net divergence). M.
- [maths] Takahata N, Nei M. 1985. Gene genealogy and variance of interpopulational nucleotide differences. Genetics 110:325-344. M.
- [maths] Edwards SV, Beerli P. 2000. Perspective: gene divergence, population divergence, and the variance in coalescence time in phylogeographic studies. Evolution 54:1839-1854. M.
- [maths] Gillespie JH, Langley CH. 1979 (divergence versus polymorphism; the search did not return it, and I have no reliable citation). Not found.

**Experimental or data papers**
- [exp] Human-chimpanzee-gorilla divergence and ancestral Ne: CSAC2005, Scally2012, PradoMartinez2013, Hobolth2007, Yoo2025, Schrago2014 (all in bib).
- [exp] Scally A, Durbin R. 2012 (family 12) for the calibration issue.

**Related research with maths**
- [rel-main] Phung2016, DuretArndt2008, McVicker2009 (linked selection and divergence; in bib).
- [rel-ID] None found.

**In bib?** Yes (data side only; see above). Jukes-Cantor has a mention in `bib-critics.md` (grep hit; no bib-literature key). Not in bib: Jukes and Cantor 1969, HKA 1987, Nei and Li 1979, Takahata and Nei 1985, Edwards and Beerli 2000.
**Search record.** 2026-12-10, WebSearch. Query: "Jukes Cantor 1969 evolution of protein molecules; divergence time ancestral polymorphism coalescence Gillespie Langley 1979 divergence 2 mu T + theta". Result covered only Jukes-Cantor; the 2muT + theta form: not located in a fetched page, so all coalescent citations above are M leads.

---

## 7. Haldane's cost of selection, substitution load, Nunney 2003 [M-801, M-802, M-803, M-804, M-807]

**Maths sources**
- [maths] Haldane JBS. 1957. The cost of natural selection. J Genet 55:511-524. DOI 10.1007/BF02984069. In bib. Gives about 30 selective deaths per substitution and one substitution per 300 generations (a search summary of secondary sources, S).
- [maths] Nunney L. 2003. The cost of natural selection revisited. Ann Zool Fennici 40:185-194. OA PDF: http://www.sekj.org/PDF/anz40-free/anz40-185.pdf (listed in a Wikipedia reference list, F) and https://www.sekj.org/PDF/anzf40/anzf40-185.pdf (S). No DOI. In bib.
- [maths] Kimura M. 1968 (Nature 217:624); Kimura M, Maruyama T. 1969. The substitutional load in a finite population. Heredity 24:101-114, DOI 10.1038/hdy.1969.10. In bib.
- [maths] Van Valen L. 1963. Haldane's dilemma, evolutionary rates, and heterosis. Am Nat 97(894):185-190 (Wikipedia prints "47", which looks like an error; check). DOI 10.1086/282267. F (reference list of the Wikipedia article, 2026-12-10); paywalled.
- [maths] Felsenstein J. 1971. On the biological significance of the cost of gene substitution. Am Nat 105(941):1-11. DOI 10.1086/282698. F (Wikipedia reference list); paywalled.
- [maths] Matheson J, Exposito-Alonso M, Masel J. 2025. Substitution load revisited: a high proportion of deaths can be selective. Genetics 229(4):iyaf011. DOI 10.1093/genetics/iyaf011. PMC12005247. PMID 39862233. F (citation text from the Wikipedia reference list); OA but bot-blocked (WebFetch to PMC returned a verification screen). Most recent mainstream re-derivation; high priority for the cost-theory dispute.
- [maths] Sved JA, Reed TE, Bodmer WF. 1967. The number of balanced polymorphisms that can be maintained in a natural population. Genetics 55:469-481. M. Brues AM. 1964. The cost of evolution vs. the cost of not evolving. Evolution 18:379-383. M. Maynard Smith J. 1968. "Haldane's dilemma" and the rate of evolution. Nature 219:1114-1116. M.
- [maths] ReMine WJ. 2005. Cost theory and the cost of substitution: a clarification. J Creation 19(1):113-125. In bib (ReMine2005). Free copy: https://creation.com/cost-theory-and-the-cost-of-substitution-a-clarification (S). [rel-ID in side terms; listed here because it is the maths source of the cost-theory dispute].

**Experimental or data papers**
- [exp] No experiment measures "cost" as such. Data on the rate of adaptive substitution (the other side of the ledger): Eyre-Walker A. 2006. The genomic rate of adaptive evolution. Trends Ecol Evol 21:569-575 (M); Smith NGC, Eyre-Walker A. 2002. Nature 415:1022-1024 (M); Galtier 2016 (in bib); Nielsen2005 and Bakewell2007 (in bib).
- [exp] LTEE substitution counts (family 9) as the observed rate.

**Related research with maths**
- [rel-main] Nunney 2003 summary (S, Panda's Thumb 2008-02: https://www.pandasthumb.org/archives/2008/02/nunney-the-cost.html): cost smaller than Haldane's when M > 1/2, rising sharply below 1/2; "real but revised". Treat the blog as a secondary, partisan source.
- [rel-main] Darlington (cost overestimated; named in a result, citation not retrieved). TalkOrigins CB121: https://talkorigins.org/indexcc/CB/CB121.html. S.
- [rel-main] Wikipedia "Haldane's dilemma" (F, reference list read 2026-12-10) is a quick index of the mainstream literature above.
- [rel-ID] ReMine WJ. 1993. The Biotic Message. St Paul Science. M. ReMine's side of the Nunney exchange: Panda's Thumb "ReMine Strikes Back" https://www.pandasthumb.org/archives/2008/02/remine-strikes.html (S; blog, partisan from the critics' side).
- [rel-ID] Sanford JC. 2005, 2008. Genetic Entropy and the Mystery of the Genome. FMS Publications. M (book; not located in this search).
- [rel-ID] A 2026 reader should note ReMine 2005 is in a creationist journal; Nunney 2003 is the only mainstream peer-reviewed "revisit" found before Matheson 2025.

**In bib?** Yes: Haldane1957, Nunney2003, ReMine2005, KimuraMaruyama1969, Kimura1968. Not in bib: Van Valen 1963, Felsenstein 1971, Matheson 2025, Sved 1967, Brues 1964, Maynard Smith 1968, ReMine 1993, Sanford 2005.
**Search record.** 2026-12-10, WebSearch + WebFetch. Queries: "Nunney 2003 cost of natural selection revisited ...; Haldane's dilemma Walter ReMine ... Sanford ..."; "ReMine Journal of Creation cost of substitution Haldane's dilemma response ..."; "rate of adaptation upper limit per generation substitutions Kimura 1968 ...". WebFetch of https://en.wikipedia.org/wiki/Haldane%27s_dilemma succeeded (reference list). WebFetch of PMC12005247 hit a bot challenge. Maruyama substitutional-load papers and Felsenstein 1971 full text: not found.

---

## 8. Clonal interference, Hill-Robertson, parallel sweeps, adaptation-rate limits [M-604, M-106, M-808, M-505, M-605]

**Maths sources**
- [maths] Hill WG, Robertson A. 1966. The effect of linkage on limits to artificial selection. Genet Res 8(3):269-294. S; OA unknown.
- [maths] Felsenstein J. 1974. The evolutionary advantage of recombination. Genetics 78(2):737-756. S; OA (Genetics archive, not opened).
- [maths] Gerrish PJ, Lenski RE. 1998. The fate of competing beneficial mutations in an asexual population. Genetica 102/103:127-144. https://lenski.mmg.msu.edu/lenski/pdf/1998, Genetica, Gerrish & Lenski.pdf (S; OA lab copy) and Springer chapter page. Derives fixation probability, substitution rate and mean selection coefficient under clonal interference.
- [maths] Barton NH. 1995. Linkage and the limits to natural selection. Genetics 140:821-841. M. Orr HA. 2000. The rate of adaptation in asexuals. Genetics 155:961-968. M (named in a result). Kim Y, Orr HA. 2005. Adaptation in sexuals vs. asexuals: clonal interference and the Fisher-Muller model. Genetics 171:1377-1386. M (not located).
- [maths] Weissman DB, Barton NH. 2012. Limits to the rate of adaptive substitution in sexual populations. PLoS Genet 8(6):e1002740. PubMed 22685419. S; OA (PLoS).
- [maths] Desai MM, Fisher DS. 2007 (in bib). Good BH, Rouzine IM, Balick DJ, Hallatschek O, Desai MM. 2012. Distribution of fixed beneficial mutations and the rate of adaptation in asexual populations. PNAS 109(13):4950-4955. PMC3323973. S; OA, not opened. Wilke CO. 2004. The speed of adaptation in large asexual populations. Genetics 167:2045-2053 (arXiv q-bio/0402009 appeared; S). Rouzine IM, Wakeley J, Coffin JM. 2003. PNAS 100:587-592. M.

**Experimental or data papers**
- [exp] Good2017, Tenaillon2016, Barrick2009 (in bib). Lang GI et al. 2013. Nature 500:571-574 (40 yeast populations; M). Levy SF et al. 2015. Nature 519:181-186 (M). Wiser MJ, Ribeck N, Lenski RE. 2013. Long-term dynamics of adaptation in asexual populations. Science 342(6164):1364-1367. DOI conflict between two records (10.1126/science.1243357 vs 10.1126/science.1242335; verify). S; OA copy listed (MSU directory PDF).

**Related research with maths**
- [rel-main] Wikipedia "Hill-Robertson effect" (S) as an index. Weissman and Barton 2012 (above) is the mainstream limit-to-adaptation-rate paper most relevant to M-808.
- [rel-ID] Sanford J, Baumgardner J, Brewer W, Gibson P, ReMine W. 2007. Mendel's Accountant: a biologically realistic forward-time population genetics program. Scalable Computing: Practice and Experience 8(2):147-165. S. ID-side simulation of selection and mutation accumulation; interference among sites is not its focus. Open copies at https://core.ac.uk/download/351114229.pdf and /351114275.pdf (ICC proceedings, S) and https://mendelsaccount.sourceforge.net/ (S).
- [rel-ID] Mainstream peer-reviewed critique of Mendel's Accountant or of the genetic-entropy simulations: none found in this search (only forum and advocacy pages). Do not read that as evidence of absence.
- [rel-ID] Defender and critic pages: https://creation.com/mendels-accountant-review (S, advocacy); Avida versus Mendel discussion at https://discourse.peacefulscience.org/t/avida-and-genetic-entropy/8504 (S, forum, critic side).

**In bib?** Yes: DesaiFisher2007, Good2017, Tenaillon2016, Barrick2009. Not in bib: Hill and Robertson 1966, Felsenstein 1974, Gerrish and Lenski 1998, Weissman and Barton 2012, Good 2012, Wilke 2004, Kim and Orr 2005, Orr 2000, Wiser 2013, Sanford 2007.
**Search record.** 2026-12-10, WebSearch. Queries: "Gerrish Lenski 1998 ... clonal interference"; "Hill Robertson 1966 ...; Felsenstein 1974 ...; Weissman Barton 2012 ..."; "Good Rouzine Balick Hallatschek Desai 2012 ...; Kim Orr 2005 ..."; "Sanford Baumgardner Brewer Gibson ReMine 2007 Mendel's Accountant ...". Kim and Orr 2005: not returned.

---

## 9. LTEE mutation and fixation counts and their counting rules [M-122, M-503, M-504, M-502, M-003]

**Maths sources**
- [maths] Counting rules are in the data papers' methods and supplements: Tenaillon 2016 (and its Methods), Good 2017 and its Supplementary Information (in bib as Good2017-SI; the HMM in section 5.2 is the fixation call). Barrick 2009 (in bib).
- [maths] Sniegowski PD, Gerrish PJ, Lenski RE. 1997. Evolution of high mutation rates in experimental populations of E. coli. Nature 387:703-705 (mutator background; named in a result, S).

**Experimental or data papers**
- [exp] Barrick JE et al. 2009. Nature 461:1243-1247 (DOI 10.1038/nature08480). Tenaillon O et al. 2016. Nature 536:165-170 (DOI 10.1038/nature18959; https://www.doi.org/10.1038/NATURE18959 and PMC5607360 appeared; S). Good BH et al. 2017. Nature 551:45-50 (DOI 10.1038/nature24287; https://www.nature.com/articles/nature24287, S). All in bib.
- [exp] Wiser et al. 2013 (family 8). Wielgoss S et al. 2011. Mutation rate inferred from synonymous substitutions in a long-term evolution experiment with E. coli. G3 1:183-186. M. Woods R et al. 2006. PNAS 103:9107-9112 (pykF parallelism; M, relevant to M-122). Blount ZD et al. 2012. Nature 489:513-518. M.
- [exp] LTEE spreadsheets and Dryad data deposits: not located in this search; the object cites "LTEE spreadsheets" (the math team should record the exact URL).

**Related research with maths**
- [rel-ID] Behe MJ. 2010. Experimental evolution, loss-of-function mutations, and "the first rule of adaptive evolution". Q Rev Biol 85(4):419-445. DOI 10.1086/656902 (from the Crossref identifier in a result). S; paywalled. Behe MJ. 2007. The Edge of Evolution. Free Press. M. Behe MJ. 2019. Darwin Devolves. HarperOne. M.
- [rel-main] Response to Behe 2010: Coyne (https://whyevolutionistrue.com/2010/12/12/behes-new-paper/) and Braterman (https://pandasthumb.org/archives/2010/12/behes-review-in.html), both blogs, S. One summary says Coyne considers Behe's tally of the lab results broadly accurate but disputes extension to nature. A "Lents et al." review of Darwin Devolves is cited in a result (citation not retrieved). S.
- [rel-ID] Behe's reply: Behe blog posts (goodreads author blog mirror, S); Discovery Institute posts (advocacy).

**In bib?** Yes: Barrick2009, Tenaillon2016, Good2017, Good2017-SI. `bib-critics.md` and `bib-day.md` may mention Behe or Good (grep hits on "Behe", "Good"); I did not read them. Not in bib-literature: Wiser 2013, Sniegowski 1997, Wielgoss 2011, Woods 2006, Blount 2012, Behe 2010, 2007, 2019.
**Search record.** 2026-12-10, WebSearch. Queries: "Lenski long-term evolution experiment mutation accumulation 40,000 generations hypermutator fixations Barrick 2009 ... Wiser ..."; "Wiser Ribeck Lenski 2013 ..."; "Behe 2010 Experimental evolution ... first rule of adaptive evolution ...". The LTEE spreadsheets: not located.

---

## 10. Waiting time for coordinated or multiple mutations [M-413, M-406, M-409, M-410]

**Maths sources**
- [maths] Durrett R, Schmidt D. 2008. Waiting for two mutations: with applications to regulatory sequence evolution and the limits of Darwinian evolution. Genetics 180(3):1501-1509. DOI 10.1534/genetics.107.082610. OA: https://pmc.ncbi.nlm.nih.gov/articles/PMC2581952 (S). Their stated figures: a few million years in Drosophila, over 100 million years in humans (search summary, S).
- [maths] Durrett R, Schmidt D. 2007. Waiting for regulatory sequences to appear. Ann Appl Probab 17(1):1-32. DOI 10.1214/105051606000000619; arXiv:math/0702883; Duke copies sites.math.duke.edu/~rtd/wait2/wait2.pdf (S). In bib.
- [maths] Behe MJ, Snoke DW. 2004. Protein Sci 13(10):2651-2664. DOI 10.1110/ps.04802904. In bib. Behe MJ, Snoke DW. 2005. A response to Michael Lynch. Protein Sci 14:2226-2227. M.
- [maths] Behe MJ. 2009. Waiting longer for two mutations. Genetics 181:819-820 (Behe's reply to Durrett and Schmidt; PMC2644969 or PMC2644970 appeared; S, page numbers M). Durrett R, Schmidt D. 2009. Reply to Behe (Genetics; the result says the square-root factor is the main difference from Behe's calculation; S).
- [maths] Lynch M. 2010. PNAS 107(40):16577-16582. DOI 10.1073/pnas.1010836107. In bib.
- [maths] Hössjer O, Bechly G, Gauger A. 2021. On the waiting time until coordinated mutations get fixed in regulatory sequences. J Theor Biol 524:110657. DOI 10.1016/j.jtbi.2021.110657. In bib. A pdf copy at https://bechly.lima-city.de/Hössjer_et_al_2021.pdf (author-side host; S).
- [maths] Hössjer O, Bechly G, Gauger A. 2018. Phase-type distribution approximations of the waiting time until coordinated mutations get fixed in a population (SPAS 2017 volume, Springer): https://link.springer.com/chapter/10.1007/978-3-030-02825-1_12 (S; paywalled).
- [maths] Iwasa Y, Michor F, Nowak MA. 2004. Stochastic tunnels in evolutionary dynamics. Genetics 166:1571-1579. M. Weissman DB, Desai MM, Fisher DS, Feldman MW. 2009. The rate at which asexual populations cross fitness valleys. Theor Popul Biol 75:286-300. M. Carter AJR, Wagner GP. 2002. Proc R Soc B 269:953-960. M. Stone JR, Wray GA. 2001. MBE 18:1764-1770. M. Rosenhouse J. 2022. Failures of Mathematical Anti-Evolutionism. Cambridge UP (in `bib-critics.md` as RO-1 via Felsenstein; S).
- [maths] arXiv:0802.3485 "The waiting time for m mutations" appeared in results (authors not read). S; OA.

**Experimental or data papers**
- [exp] Gauger AK, Axe DD. 2011. The evolutionary accessibility of new enzyme functions: a case study from the biotin pathway. BIO-Complexity 2011(1):1-17. Kbl2 to BioF2 conversion; the authors' estimate was seven or more mutations (per a Discovery Institute and blog summary, S). Critic: Todd Wood blog (https://toddcwood.blogspot.com/2011/04/protein-evolution-in-bio-complexity.html, S). Open access journal (BIO-Complexity site; not opened).
- [exp] Remarkable diversity in the enzymes catalyzing the last step in synthesis of the pimelate moiety of biotin (PMC3494674; authors not read) appeared as a related mainstream data paper. S.
- [exp] Axe DD. 2010. The limits of complex adaptation: an analysis based on a simple model of structured bacterial populations. BIO-Complexity 2010(4). M. Gauger AK et al. 2010. BIO-Complexity 2010(2). M. Reeves MD, Gauger AK, Axe DD. 2014. BIO-Complexity (title not retrieved). S (named in a result).
- [exp] Sanford J, Brewer W, Smith F, Baumgardner J. 2015. The waiting time problem in a model hominin population. Theor Biol Med Model 12:18. DOI 10.1186/s12976-015-0016-z; PMC4573302; PubMed 26376851. Reports an average of 84 million years to establish a two-nucleotide string under their settings (S). OA. No author named Gibson (a brief or object may list him; check).

**Related research with maths**
- [rel-main] Critics (named only in an ID-side post): Moran 2016, Rasmussen 2021, Stern-Cardinale 2022, Farina 2022. I did not locate these. S.
- [rel-main] Zach Hancock talk "Waiting-time? No Problem." (bib-critics TH-1; YouTube).
- [rel-main] Panda's Thumb post "Adaptation can be difficult", Dec 2025: https://pandasthumb.org/archives/2025/12/adaptation-can-be-difficult.html (S; reviews the Hössjer et al. paper in detail per the result; not opened).
- [rel-ID] Discovery Institute defence posts: https://scienceandculture.com/2021/08/in-mainstream-journal-id-theorists-on-waiting-times-for-coordinated-mutations/ and https://scienceandculture.com/2022/09/fossil-friday-walking-whales-and-why-all-critiques-of-the-waiting-time-problem-fail/ (advocacy; S). The 2015 Sanford et al. waiting-time dispute: one result flags disagreement over whether waiting time is measured to first occurrence or to fixation; no specific rebuttal found.
- [rel-ID] Both sides' papers here are in reputable journals (Genetics, PNAS, J Theor Biol, TBMM). Neither side's maths is endorsed here.

**In bib?** Yes: DurrettSchmidt2007, DurrettSchmidt2008, BeheSnoke2004, Lynch2010, Hossjer2021. Not in bib: Behe 2009 and 2005, Durrett and Schmidt 2009 reply, Hössjer 2018, Gauger and Axe 2011, Axe 2010, Sanford 2015, Iwasa 2004, Weissman 2009, Carter and Wagner 2002, Stone and Wray 2001.
**Search record.** 2026-12-10, WebSearch. Queries: "Behe 2007 Waiting for two mutations; Durrett Schmidt 2008; Behe Snoke 2004; Carter Sanford 2012 ...; Axe 2010 Gauger Axe 2011 ..."; "Gauger Axe 2011 ... biotin pathway BIO-Complexity"; "Hössjer Bechly Gauger Behe Dembski Montañez ... waiting time"; "Sanford Brewer Smith Baumgardner Gibson 'The waiting time problem in a model hominin population' ... critique"; "Hössjer Gauger phase-type distribution ...". Behe 2007: not located. A Carter and Sanford 2012 paper (H1N1 mutation accumulation, TBMM 9:42, PMC3507676, S) appeared; it is a mutation-accumulation data paper from the ID side, not a waiting-time paper.

---

## 11. Protein function rarity and fitness-landscape connectivity [M-415, M-416, M-405]

**Maths sources**
- [maths] Axe DD. 2004. Estimating the prevalence of protein sequences adopting functional enzyme folds. J Mol Biol 341(5):1295-1315. DOI 10.1016/j.jmb.2004.06.058. In bib. PubMed 15321723. S. A result gives "1 in 10^64" for signature-consistent sequences and a lower figure for a domain-sized fold; treat these as unverified search-summary numbers.
- [maths] Taylor SV et al. 2001 PNAS 98:10596; Keefe AD, Szostak JW. 2001 Nature 410:715. In bib.
- [maths] Reidhaar-Olson JF, Sauer RT. 1990. Proteins 7:306-316; Bowie JU et al. 1990. Science 247:1306-1310 (substitution tolerance). M.
- [maths] Tian P, Best RB. 2017. How many protein sequences fold to a given structure? A coevolutionary analysis. Biophys J 113(8):1719-1730. PMC5647607 (appeared; S). Estimates sequence capacity from coevolution models. A secondary summary says it reports probabilities from 1 in 10^24 to 1 in 10^126 for ten domains; I did not verify that. In `bib-critics.md`/`bib-day.md` a "Tian" grep hit exists (not read).
- [maths] Weinreich DM, Delaney NF, DePristo MA, Hartl DL. 2006. Darwinian evolution can follow only very few mutational paths to fitter proteins. Science 312(5770):111-114. OA lab copy https://www.brown.edu/Research/Weinreich/WeinreichPublications/Weinreich_etal2006.pdf (S). 102 of 120 trajectories inaccessible (summary, S).
- [maths] Bloom JD, Arnold FH. 2009. In the light of directed evolution: pathways of adaptive protein evolution. PNAS 106(S1):9995-10000. M (not located).

**Experimental or data papers**
- [exp] Hayashi Y et al. 2006. Experimental rugged fitness landscape in protein sequence space. PLoS ONE 1:e96. PMC1762315. S; OA.
- [exp] Weinreich 2006 (above is experimental); reanalysis PMC2643001 (S; found highly repeatable even with assumptions relaxed; authors not read).
- [exp] Sarkisyan KS et al. 2016. Local fitness landscape of the green fluorescent protein. Nature 533:397-401. M. Hietpas RT, Jensen JD, Bolon DNA. 2011. PNAS 108:7896-7901. M.
- [exp] Povolotskaya IS, Kondrashov FA. 2010. Sequence space and the ongoing expansion of the protein universe. Nature 465:922-926. M.
- [exp] Axe DD. 2000. Extreme functional sensitivity to conservative amino acid changes on enzyme exteriors. J Mol Biol 301:585-595. M.

**Related research with maths**
- [rel-main] Critiques of Axe: Panda's Thumb "Axe (2004) and the evolution of enzyme function" (https://pandasthumb.org/archives/2007/01/92-second-st-fa.html; blog, S); peacefulscience threads (forum, S); Kojonen EVR. 2021 (draws on a chorismate mutase estimate of about 1 in 10^23, per a result; S); Venema 2018 (cited as saying functional proteins are not rare; S, citation not retrieved).
- [rel-ID] Axe 2010 and Gauger and Axe 2011 (family 10). Discovery Institute defence: https://scienceandculture.com/2023/11/defending-douglas-axe-on-the-rarity-of-protein-folds/ and /2018/03/adam-and-the-genome-and-doug-axes-research-on-the-evolution-of-new-protein-folds/ (advocacy; S). Tian and Best 2017 is cited by the ID side as support and by the other side for different ranges; report both when carded.

**In bib?** Yes: Axe2004, Taylor2001, KeefeSzostak2001. Not in bib-literature: Weinreich 2006, Hayashi 2006, Tian and Best 2017 (possible mention elsewhere), Bloom and Arnold 2009, Reidhaar-Olson 1990, Bowie 1990, Sarkisyan 2016, Povolotskaya 2010, Kojonen 2021.
**Search record.** 2026-12-10, WebSearch. Queries: "Axe 2004 critique prevalence of functional protein folds Taylor 2001 Keefe Szostak 2001 ..."; "Weinreich ... 2006 ...; Hayashi 2006 ..."; "Tian Best 2017 ...; Bloom Arnold 2009 ...". Bloom and Arnold 2009 and Reidhaar-Olson 1990: not located.

---

## 12. Human per-site mutation rate and generation time [M-923, M-108]

**Maths sources**
- [maths] The per-site rate is a data quantity (see experiments). The conversion mu_year = mu_gen / t_gen is standard; a Scally and Durbin style formulation appeared in a result (S).
- [maths] Scally A, Durbin R. 2012. Revising the human mutation rate: implications for understanding human evolution. Nat Rev Genet 13:745-753. https://www.nature.com/articles/489343a (Nature news item, S). A course-hosted PDF appeared (https://wiki.helsinki.fi/..., S; check licence). Direct measurement about half the fossil-calibrated rate (S).

**Experimental or data papers**
- [exp] Kong A et al. 2012 Nature 488:471-475 (DOI 10.1038/nature11396; 78 Icelandic trios per M-923). Jónsson H et al. 2017 Nature 549:519-522. Both in bib.
- [exp] Nachman MW, Crowell SL. 2000. Estimate of the mutation rate per nucleotide in humans. Genetics 156:297-304. M (named in M-923).
- [exp] Roach JC et al. 2010 Science 328:636; Conrad DF et al. 2011 Nat Genet 43:712 (pedigree rates about 1.10 and 1.17 x 10^-8; numbers from a result, S; the underlying papers M).
- [exp] Besenbacher S et al. 2019. Direct estimation of mutations in great apes reconciles phylogenetic dating. Nat Ecol Evol 3:286-292. M. Rahbari R et al. 2016. Nat Genet 48:126. M. Halldorsson BV et al. 2019. Science 363:eaau1043. M.
- [exp] Bergeron 2023, Moorjani 2016, Yoo 2025, Langergraber 2012 (all in bib).
- [exp] Generation time: The Sci Adv paper that surfaced (a result names Wang et al. as first author; full author list not read) is "Human generation times across the past 250,000 years", Sci Adv 9(1):eabm7047, PubMed 36608127, PMC9821931 (authors not read; average 26.9 y, male 30.7, female 23.2 per a summary, S). OA.

**Related research with maths**
- [rel-main] Gao Z et al. (mutation-spectrum generation-time work, 2019 and 2023) named in my query but not returned. Moorjani 2016 (slowdown). Not located.
- [rel-main] A 2015 ancestral-recombination-density estimate of 1.61 x 10^-8 per base per generation (cited in a result; source not retrieved). S.
- [rel-ID] None found specific to the per-site rate. ID-side use is the genome-wide per-individual rate (about 100 mutations per person), for example Kondrashov AS. 2002. Direct estimates of human per nucleotide mutation rates at 20 loci causing Mendelian diseases. Hum Mutat 21:12-27 (M; mainstream, but the number used on both sides).

**In bib?** Yes: Kong2012, Jonsson2017, Moorjani2016, Bergeron2023, Langergraber2012, Yoo2025, Keightley2012. Not in bib: Scally and Durbin 2012 (Scally2012 is the gorilla paper), Nachman and Crowell 2000, Roach 2010, Conrad 2011, Besenbacher 2019, the Sci Adv 2023 generation-time paper, Rahbari 2016, Halldorsson 2019.
**Search record.** 2026-12-10, WebSearch. Queries: "human germline mutation rate per generation 1.2e-8 pedigree vs phylogenetic rate Scally Durbin 2012 ..."; "Gao Keinan Ogutu ... Wang 2023 ... generation interval ..."; "Scally Durbin 2012 'Revising the human mutation rate ...' Nature Reviews Genetics 13:745". The 1.2 x 10^-8 figure itself was not confirmed from a fetched page here.

---

## 13. Selection scans in ancient DNA: power, panel ascertainment [M-301, M-302, M-303]

**Maths sources**
- [maths] Mathieson I, McVean G. 2013. Estimating selection coefficients in spatially structured populations from time series data of allele frequencies. Genetics 193:973-984. M (cited in a method paper PMC9808619, S).
- [maths] Schraiber JG, Evans SN, Slatkin M. 2016. Bayesian inference of natural selection from allele frequency time series. Genetics 203:493-511. M.
- [maths] Akbari A, Barton AR, Gazal S, et al. Pervasive findings of directional selection realize the promise of ancient DNA to elucidate human adaptation. bioRxiv, posted September 2024 (PMC11419161, S; OA preprint). Published as Akbari et al., Nature (2026; PDF at https://reich.hms.harvard.edu/sites/reich.hms.harvard.edu/files/inline-files/2026_Akbari_Nature_selection_0.pdf, S; the fetch exceeded the size limit on 2026-12-10, so I did not read it). Trend test over 15,836 West Eurasians (10,016 new); press coverage reports 479 alleles under strong selection (S; press, not verified). Material possibly after the knowledge cutoff: fetch before any claim.
- [maths] Mathieson I, Terhorst J. 2022 (Genome Res 32:2057). In bib.

**Experimental or data papers**
- [exp] Mathieson2015 (230 ancient Eurasians), Irving-Pease2024, Allentoft2024, Mallick2024 (AADR), Fu2015, Haak2015, Davy2023, Childebayeva2022 (all in bib). Lazaridis I et al. 2016 Nature 536:419-424 (1240k capture panel; M). Field Y et al. 2016. Detection of human adaptation during the past 2000 years. Science 354:760-764. M.

**Related research with maths**
- [rel-main] Critiques of ancient-DNA selection scans: PMC11938207 critiques Klunk et al.'s Black Death immune-gene scan for ad hoc filtering and missing multiple-testing correction (authors not read; S). A 2024 genotype-identity-scan paper (PMC10168228, S) notes ancient DNA is affected by missingness, ascertainment bias, damage and random allele calling. Berg JJ et al. 2019. eLife (reduced polygenic-adaptation signal for height in UK Biobank); Sohail M et al. 2019. eLife. Both M. Ancient-capture ascertainment bias specifically: none found as a dedicated paper.
- [rel-ID] None found.

**In bib?** Yes: Mathieson2015, IrvingPease2024, Mallick2024, Fu2015, Haak2015, Allentoft2024, MathiesonTerhorst2022 and the other ancient-DNA keys in the list. Akbari: only as co-author in Ringbauer2024 (grep). Not in bib: Akbari 2024/2026, Mathieson and McVean 2013, Schraiber 2016, Lazaridis 2016, Field 2016, Berg 2019, Sohail 2019.
**Search record.** 2026-12-10, WebSearch and one failed WebFetch. Queries: "power of ancient DNA selection scans time series allele frequency Mathieson McVean 2013 ... 1240k"; "Akbari 2024 pervasive findings of directional selection ...". 1240k capture ascertainment: no dedicated paper found.

---

## 14. Fixation in structured populations under gene flow [M-126]

**Maths sources**
- [maths] Maruyama T. 1970. On the fixation probability of mutant genes in a subdivided population. Genet Res 15(2):221-225. DOI 10.1017/S0016672300001543. In bib. Also Maruyama 1974 (in bib).
- [maths] Barton NH. 1993. The probability of fixation of a favoured allele in a subdivided population. Genet Res 62:149-157. OA PDF listed at Cambridge (S). Shows the 2s invariance fails with local extinction and recolonisation; fixation probability reduced by at most half under many-deme colonisation (S, abstract summary).
- [maths] Slatkin M. 1981. Fixation probabilities and fixation times in a subdivided population. Evolution 35:477-488. S (title); M (pages).
- [maths] Whitlock MC. 2003. Fixation probability and time in subdivided populations. Genetics 164:767-779. S (reference list only); M.
- [maths] Nagylaki T. 1982. Geographical invariance in population genetics. J Theor Biol 99:159-172. M. Whitlock MC, Barton NH. 1997. The effective size of a subdivided population. Genetics 146:427-441. M. Cherry JL. 2003. Genetics 164:789-795. M. Whitlock MC, Gomulkiewicz R. 2005. Genetics 171:1407-1417. M.
- [maths] Lieberman E, Hauert C, Nowak MA. 2005. Evolutionary dynamics on graphs. Nature 433:312-316. DOI 10.1038/nature03204. S; PubMed 15662424.

**Experimental or data papers**
- [exp] None found specific to the fixation probability under gene flow. Observed structure and Ne data: Schiffels2014, Terhorst2017 and others in bib (Ne trajectories), not fixation measurements.

**Related research with maths**
- [rel-main] arXiv:1810.02687 "Fixation probability and fixation time in structured populations"; arXiv:1407.2580 "Universality of fixation probabilities in randomly structured populations"; PMC6478818 "Population structure determines the tradeoff between fixation probability and fixation time"; PMC8429422 "Fixation probabilities in network structured meta-populations". All S; OA; authors not read.
- [rel-ID] None found. Day's gene-flow claim (M-126) is not backed by an ID-authored paper in this search.

**In bib?** Yes: Maruyama1970, Maruyama1974. Not in bib: Barton 1993, Slatkin 1981, Whitlock 2003, Nagylaki 1982, Whitlock and Barton 1997, Lieberman 2005.
**Search record.** 2026-12-10, WebSearch. Queries: "fixation probability structured population island model gene flow Maruyama 1970 Slatkin 1981 ... Barton 1993 ..."; "Lieberman Hauert Nowak 2005 ...; Whitlock 2003 ...". Maruyama 1970 and Slatkin 1981 were reported second-hand only.

---

## 15. Selection-visibility threshold and the DFE in humans [M-120]

**Maths sources**
- [maths] Kimura 1962/1983 (selection visible when 2Ns exceeds about 1; fixation formulas). In bib.
- [maths] Ohta T. 1973. Slightly deleterious mutant substitutions in evolution. Nature 246:96-98. M. Ohta T. 1992. The nearly neutral theory of molecular evolution. Annu Rev Ecol Syst 23:263-286. M (not located).
- [maths] Charlesworth 2009, 2013 (in bib).

**Experimental or data papers**
- [exp] Eyre-Walker A, Keightley PD. 2007. The distribution of fitness effects of new mutations. Nat Rev Genet 8:610-618. DOI 10.1038/nrg2146. S; OA copy listed (math.arizona.edu PDF; check licence).
- [exp] Boyko AR et al. 2008. Assessing the evolutionary impact of amino acid mutations in the human genome. PLoS Genet 4:e1000083. PMC2377339. S; OA. Reported: 27-29% neutral or nearly neutral, 30-42% moderately deleterious (summary, S). Eyre-Walker 2006, Keightley and Eyre-Walker 2007, Kim 2017, Tataru 2017, Huber 2017, Zeng 2021, Rands 2014, Zoonomia 2023, Enard 2016, Galtier 2016, Uricchio 2019 (all in bib).

**Related research with maths**
- [rel-main] Lesecque 2012, Lynch 2016, Charlesworth 2013, Kondrashov 1995 (mutation-load paradox; in bib). A 2019 great-ape comparison reported Ne as a strong predictor of the strength of negative selection (PMC6827385; S; authors not read).
- [rel-ID] Gibson P, Baumgardner JR, Brewer WH, Sanford JC. 2013. Can purifying natural selection preserve biological information? In: Marks RJ et al. (eds), Biological Information: New Perspectives, World Scientific. M. Sanford J, Baumgardner J, Brewer W. 2013. Selection threshold severely constrains capture of beneficial mutations (same volume). M. Neither was located in this search. Both bear on the threshold question from the genetic-entropy side.
- [rel-main] A mainstream critique of the genetic-entropy simulations: none found in this search.

**In bib?** Yes: Boyko2008, Galtier2016, Kim2017, Tataru2017, EyreWalker2006, KeightleyEyreWalker2007, Huber2017, Zeng2021, Rands2014, Zoonomia2023, Lesecque2012, Lynch2016, Charlesworth2013, Kondrashov1995, Uricchio2019, Enard2016. Not in bib: Ohta 1973, Ohta 1992, Eyre-Walker and Keightley 2007, Gibson et al. 2013, Sanford et al. 2013.
**Search record.** 2026-12-10, WebSearch. Queries: "distribution of fitness effects humans strongly deleterious Ns threshold nearly neutral Ohta 1973 ... Boyko 2008 ..."; "Eyre-Walker Keightley 2007 ...; Ohta 1992 ...". The explicit |s| > 1/(2Ne) criterion in M-120: no page located.

---

## 16. Rate-limit arguments against evolution (Haldane's dilemma and its descendants) [M-001, M-711]

**Maths sources**
- [maths] Haldane 1957, Nunney 2003, Kimura 1968, Van Valen 1963, Felsenstein 1971, Matheson 2025, Kimura and Maruyama 1969 (family 7 for the citations and statuses).
- [maths] Day-side formula F_max = (t_div x d)/(g_len x G_f) and its Duffy variant: no external derivation located. The structure is a rate division (divergence time over generation length, times a fixation throughput measured in the LTEE).
- [maths] Hössjer, Bechly, Gauger 2021 and Durrett and Schmidt 2008 (family 10) supply the waiting-time side of the same case.

**Experimental or data papers**
- [exp] LTEE throughput: Barrick 2009, Tenaillon 2016, Good 2017 (family 9). Adaptive-substitution rate in primates and humans: Eyre-Walker 2006 (M), Galtier 2016 (in bib), Nielsen 2005 and Bakewell 2007 (in bib).

**Related research with maths**
- [rel-main] Wikipedia "Haldane's dilemma" (F; reference list read) indexes the mainstream literature. Matheson 2025 argues adaptive evolution can explain a significant fraction of substitutions and re-derives a limit on selective deaths (F via Wikipedia; PMC bot-blocked). Kimura's neutral-theory reply (1968) is the founding mainstream response.
- [rel-main] Rosenhouse J. 2022. Failures of Mathematical Anti-Evolutionism. Cambridge UP (in `bib-critics.md`; see RO-1). Wistar 1967 symposium (in bib).
- [rel-ID] ReMine 1993 and 2005; Sanford 2005; Wistar 1967 contributors (Eden, Schützenberger, Murray; see Wistar1967 in bib). George C. Williams is quoted on ReMine's site as saying the Haldane problem was never solved (secondary quote on an advocacy page; the primary source, Williams 1992, was not located; not recorded as a quote). 
- [rel-ID] Hössjer 2021 and Sanford 2015 give the ID-authored waiting-time versions.

**In bib?** Yes: Haldane1957, Nunney2003, ReMine2005, Kimura1968 (via the KimuraResponse row), KimuraMaruyama1969, Wistar1967, Hossjer2021. Not in bib: Van Valen 1963, Felsenstein 1971, Matheson 2025, Williams 1992, Rosenhouse 2022 as a literature key.
**Search record.** 2026-12-10, WebSearch and WebFetch (Wikipedia). Queries: as family 7, plus "rate of adaptation upper limit per generation substitutions Kimura 1968 genetic load ...". The Day-side formula has no external source in these results.

---

## Summary of what the math team should fetch first (not open access or not opened)

1. Matheson, Exposito-Alonso, Masel 2025 (PMC12005247): OA but bot-blocked to my fetch tool; most recent mainstream paper on the cost of selection.
2. Akbari et al. 2026 Nature: PDF too large for the fetch tool; check the date and numbers before any use (possible post-cutoff).
3. Haldane 1927 (Proc Camb Phil Soc): paywalled; the exact 2s derivation page.
4. Stephan, Wiehe, Lenz 1992 and Kaplan, Hudson, Langley 1989: to settle (2/s) ln(2Ns) versus ln(2N).
5. Kimura and Ohta 1969 and Kimura 1970 (Genet Res): the variance of neutral fixation time.
6. Jukes and Cantor 1969 chapter and Gillespie and Langley 1979 (not located): the divergence formula.
7. Behe 2007 (Edge of Evolution) and Behe 2009 (Genetics letter): not located as full text.
8. Van Valen 1963 and Felsenstein 1971 (Am Nat): paywalled.
