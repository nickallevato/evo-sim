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


---
---

# Addendum 2026-12-10 (D-49 W6, roadmap F6): objects outside the 16 families

Brief: `research/checks/briefs/owner-D49-batch.md` (task W6), method of `research/checks/briefs/owner-D44-lit-search-1.md`. Same legend, tags and rules as above (S = title or URL came back in a search result and I did not open the page; F = I fetched the page; M = my memory only, a lead to verify; DOIs from memory are marked "DOI unverified"). Searched 2026-12-10 with WebSearch (general engine, about 45 searches) and WebFetch (11 attempts). Nothing here is a finding. No object, bib, claim or ledger file was edited; nothing was downloaded or executed; no paywall or bot challenge was bypassed. No quote is recorded, so no locator is needed.

**Fetch outcomes.** One page opened as F: Kryazhimskiy and Plotkin 2008 (PLOS Genetics, open access, CC BY; title, authors, DOI and the start of the abstract seen). The others were not opened: nature.com (Yoo 2025), genome.cshlp.org (Markova-Raina), Elsevier (Barton 2017) and dx.plos.org (Rands) answered with login or redirect pages; eLife (Harris and Pritchard) returned a script-load error; two PDF hosts (hahnlab.sitehost.iu.edu, petrov.stanford.edu) failed on a certificate or DNS error. Those entries stay S. PMC pages are "OA, not opened by me" as in the first section.

**Scope.** `arg_map.py objinfo --gap search` lists 73 objects. Two of them (M-416, M-807) lie inside the 16 families, leaving **71**. Sorted as follows.

- **26 arithmetic-only objects (type identity, req T1)** record sums and ratios from one source: M-007, M-008, M-013, M-015, M-016, M-017, M-102, M-213, M-401, M-806, M-910, M-914 to M-920, M-925 to M-932. No literature search is warranted for the arithmetic; the standard formulas they lean on are covered by families 1, 2 and 7 and by clusters A and E below. M-013 (definition of d) and M-806 (Dawkins's figures) are cross-referenced in cluster A.
- **45 substantive objects** in clusters A to L below (M-909 is placed under "nothing found").

---

## A. The selective turnover coefficient d, age structure and effective generation count [M-107, M-110, M-114, M-121, M-305, M-306; cross-ref M-013, M-806]

**Maths sources**
- [maths] Fisher RA. 1930. The Genetical Theory of Natural Selection (reproductive value, ch. 2). M.
- [maths] Hamilton WD. 1966. The moulding of senescence by natural selection. J Theor Biol 12:12-45. Strength of selection by age class. M (DOI unverified).
- [maths] Charlesworth B. 1994. Evolution in Age-Structured Populations, 2nd ed. Cambridge UP. The chapter on selection (dynamic aspects) gives allele-frequency change under age structure. S (chapter page at cambridge.org, `.../selection-dynamic-aspects/565F975E3B68D78BF539E6EAEE36ACB4`); paywalled. A scan is also listed at gwern.net (copyright status unknown, not used).
- [maths] Felsenstein J. 1971. Inbreeding and variance effective numbers in populations with overlapping generations. Genetics 68:581-597. S (title came back via a Waples summary); pages M.
- [maths] Hill WG. 1972. Effective size of populations with overlapping generations. Theor Popul Biol 3:278-289. M (a Waples summary quotes Hill's Ne = 4 N1 T / (Vk + 2)).
- [maths] Nunney L, Elam DR. 1994. Estimating the effective population size of conserved populations. Conserv Biol 8:175-184. S as named in a Waples summary.
- [maths] A 2022 bioRxiv paper argues reproductive-value-weighted frequency change equals the arithmetic change from selection only at the end of the process, so finite-time processes differ (https://www.biorxiv.org/content/10.1101/2022.05.31.494171.full.pdf; authors not read). S; OA preprint.
- [maths] Haldane JBS. 1924. A mathematical theory of natural and artificial selection, Part I. Trans Camb Phil Soc 23:19-41 (S: defines the selection coefficient for a dominant character). Part V (1927), Proc Camb Phil Soc 23:838-844 (S). The time-to-half-frequency figures that M-806 takes from Dawkins were not located in these results; see Haldane 1924 Part I and the compiled PDF at https://jbshaldane.org/haldane/books/1932-Causes-of-Evolution/haldane-MathematicalTheoryOfNaturalAndArtificialSelection-1924-1932.pdf (S, listed, not opened). Haldane 1924 and 1927 are also under family 7.

**Experimental or data papers**
- [exp] CCR5-delta32 (M-306): Stephens JC et al. 1998. Dating the origin of the CCR5-Delta32 AIDS-resistance allele by the coalescence of haplotypes. Am J Hum Genet 62:1507-1515. S (summary: origin about 700 years ago, range 275-1,875, from haplotype coalescence; a frequency-based model gave more than 100,000 years; the authors read the gap as recent strong selection). Pages M. OA via PMC (PMC1377146 appeared; not opened).
- [exp] Sabeti PC et al. 2005. The case for selection at CCR5-Delta32. PLoS Biol 3:e378. S as "a later reanalysis" (allele likely older than 5,000 years; does not stand out on diversity or long-range haplotype measures); title M; PMC1275522 appeared. OA, not opened.
- [exp] Galvani AP, Novembre J. 2005. The evolutionary history of the CCR5-Delta32 HIV-resistance mutation. Microbes Infect 7:302-309. S (PDF at https://faculty.eeb.ucla.edu/Novembre/GalvaniNovembreMicInf2005.pdf; review of origin, selective rise and geography).
- [exp] A reanalysis of Morral et al. microsatellite data giving about 3,000 years, credited to Slatkin: named in one search summary only. S (citation not retrieved).
- For the d fit in M-121 and M-305 (d regressed on k; d falling from 0.86 to 0.015) no external experiment exists; the quantity is Day's own. None found.

**Related research with maths**
- [rel-main] Waples RS. 2016. A paper in Heredity on Nunney's body of work on Ne and overlapping generations (https://www.nature.com/articles/hdy201629, PMC5026752; title not read, so the citation is unverified). S. It states that Hill's and Felsenstein's models assume constant size and stable age structure.
- [rel-main] Caballero A. 1994. Developments in the prediction of effective population size. Heredity 73:657-679. S (named in the same summary).
- [rel-main] The "gene-pool turnover not meaningful beyond Ne scaling" objection recorded in M-107 has no paper behind it in these results.
- [rel-ID] None found for d. The construction appears only in Day's own papers and posts.

**In bib?** Not found by grep of `bib-*.md`: Fisher 1930, Hamilton 1966, Charlesworth 1994, Felsenstein 1971, Hill 1972, Stephens 1998, Sabeti 2005, Galvani and Novembre 2005. In bib: Charlesworth2009 (Ne review), Wright1938, Haldane (several keys).
**Search record.** 2026-12-10, WebSearch. Queries: "Nunney effective population size overlapping generations age-structured Hill 1972 Felsenstein 1971 variance effective size"; "Charlesworth Evolution in Age-Structured Populations ... Hamilton 1966" (Hamilton 1966 not returned); "CCR5-delta32 allele origin age coalescence haplotypes Stephens 1998 ..."; "Haldane 1927 ... time to half frequency dominant recessive" (the half-frequency result not returned). None found for a paper deriving d as a "turnover coefficient".

---

## B. Divergence composition, T2T apes, the "mesas", and the unit of structural change [M-011, M-109, M-125, M-902, M-904, M-911, M-922]

**Maths sources** (the quantities are empirical; the maths needed is the Poisson clock and its dispersion index)
- [maths] Ohta T, Kimura M. 1971. On the constancy of the evolutionary rate of cistrons. J Mol Evol 1:18-25. M.
- [maths] Cutler DJ. 2000. Understanding the overdispersed molecular clock. Genetics 154:1403-1417. S for the claim (a model with deleterious mutations can explain observed dispersion values); citation M.
- [maths] Takahata N. 1987. On the overdispersed molecular clock. Genetics 116:169-179 (fluctuating neutral space makes the process non-Poisson). S for the idea; citation M.
- [maths] Wilke CO. 2004. Molecular clock in neutral protein evolution. BMC Genet 5:25. S (https://www.ncbi.nlm.nih.gov/pmc/articles/PMC517495/; dispersion falls toward Poisson as mu Ne rises past about 10 to 100 in simulations). OA, not opened.
- [maths] Gillespie JH. 1991. The Causes of Molecular Evolution. Oxford UP. M.

**Experimental or data papers**
- [exp] Yoo D et al. 2025. Complete sequencing of ape genomes. Nature 641:401-418. DOI 10.1038/s41586-025-08816-3. S; OA (PMC12058530). Source of the T2T alignments behind M-902, M-911 and the divergence composition in M-922. The paper's own divergence figures were not read. In bib (Yoo2025).
- [exp] Chimpanzee Sequencing and Analysis Consortium. 2005. Initial sequence of the chimpanzee genome. Nature 437:69-87. DOI 10.1038/nature04072. S (PDF copies listed at genome.gov; news summaries give about 35 million single-base differences, about 1.2% of sequence, and about 5 million larger-change sites). In bib (CSAC2005).
- [exp] Hodgkinson A, Eyre-Walker A. 2011. Variation in the mutation rate across mammalian genomes. Nat Rev Genet 12:756-766. DOI 10.1038/nrg3098. S (Crossref record). Mutation-rate variation is not fully explained by sequence context. In bib (HodgkinsonEyreWalker2011).
- [exp] A Mol Biol Evol paper on local mutation rates across primates concludes that local rates are very similar between human and apes, implying a cryptic underlying component (https://academic.oup.com/mbe/article/34/5/1100/2963012; authors and title not read). S, lead only.
- [exp] Bedford T, Hartl DL. 2008. Overdispersion of the molecular clock: temporal variation of gene-specific substitution rates in Drosophila. Mol Biol Evol 25:1631-1638. S for the title and for the finding (dispersion rises linearly with mean substitution count); volume and pages M.
- [exp] On the window size and the "more than 80 times" figure (M-902): no external paper uses the same windows. None found.

**Related research with maths**
- [rel-main] Galtier N, Duret L. 2007. Adaptation or biased gene conversion? Extending the null hypothesis of molecular evolution. Trends Genet 23:273-277. S (HAL record https://hal.archives-ouvertes.fr/halsde-00424420; argues gBGC, not selection, explains the rapidly evolving human accelerated regions). Access: open copy on HAL, not opened. Relevant to a mainstream mechanism for localised dense substitution (M-904).
- [rel-main] Duret L, Galtier N. 2009. Biased gene conversion and the evolution of mammalian genomic landscapes. Annu Rev Genomics Hum Genet 10:285-311. M (DOI unverified). Pollard KS et al. 2006. An RNA gene expressed during cortical development evolved rapidly in humans. Nature 443:167-172. M.
- [rel-main] On the share of the genome that is constrained (the "90% unconstrained" premise in M-109): Rands CM et al. 2014. 8.2% of the human genome is constrained. PLoS Genet 10(7):e1004525 (S; in bib as Rands2014). Graur D et al. 2013. On the immortality of television sets: function in the human genome according to the evolution-free gospel of ENCODE. Genome Biol Evol 5:578-590 (S for title and thesis; pages M; PMC3622293 appeared). ENCODE Project Consortium. 2012. An integrated encyclopedia of DNA elements in the human genome. Nature 489:57-74 (M; the side that reports over 80% biochemical function).
- [rel-ID] The ID or creationist literature on junk DNA and ENCODE was not searched by name. None found.
- Day's terms "relictation" (M-125), "mesa" and "sigillation" (M-904) have no published mainstream counterpart in the results. None found for the terms.

**In bib?** Yes: Yoo2025, CSAC2005, HodgkinsonEyreWalker2011, Rands2014. Not found by grep: Ohta and Kimura 1971, Cutler 2000, Takahata 1987, Wilke 2004, Bedford and Hartl 2008, Galtier and Duret 2007, Graur 2013, ENCODE 2012.
**Search record.** 2026-12-10, WebSearch. Queries: "Yoo 2025 Nature complete sequencing of ape genomes divergence structural variation human chimpanzee"; "overdispersed molecular clock index of dispersion Gillespie Ohta Kimura ..."; "Chimpanzee Sequencing and Analysis Consortium 2005 ..."; "Hodgkinson Eyre-Walker variation in the mutation rate ..."; "Galtier Duret adaptation or biased gene conversion ..."; "Rands ... Graur ...". Not found: a mainstream paper on substitution density in contiguous blocks of T2T ape genomes.

---

## C. dN/dS: ratio, sensitivity to alignment and gene set, and what it measures [M-905, M-906, M-907]

**Maths sources**
- [maths] Nei M, Gojobori T. 1986. Simple methods for estimating the numbers of synonymous and nonsynonymous nucleotide substitutions. Mol Biol Evol 3:418-426. M (DOI unverified).
- [maths] Kryazhimskiy S, Plotkin JB. 2008. The population genetics of dN/dS. PLoS Genet 4(12):e1000304. DOI 10.1371/journal.pgen.1000304. **F** (opened 2026-12-10; open access, CC BY; https://journals.plos.org/plosgenetics/article?id=10.1371/journal.pgen.1000304). A search summary says that within one population dN/dS changes little with selection strength and does not rise above 1 with adaptation, unlike across species. Bears on M-907.
- [maths] Yang Z, Bielawski JP. 2000. Statistical methods for detecting molecular adaptation. Trends Ecol Evol 15:496-503. M.

**Experimental or data papers**
- [exp] CSAC 2005 (as in B) for human-chimpanzee Ka/Ks. The search did not return the number; it must be read from the paper (S: PDF at https://www.genome.gov/Pages/Research/DIR/Chimp_Analysis.pdf).
- [exp] Markova-Raina P, Petrov D. 2011. High sensitivity to aligner and high rate of false positives in the estimates of positive selection in the 12 Drosophila genomes. Genome Res 21:863-874. S (title; a 50-55% false-positive figure for the best aligner, PRANK, from a summary; DOI 10.1101/gr.115949.110 unverified). Journal page redirected to a login screen.
- [exp] Fletcher W, Yang Z. 2010. The effect of insertions, deletions, and alignment errors on the branch-site test of positive selection. Mol Biol Evol 27(10):2257-2267. DOI 10.1093/molbev/msq115. S (simulation: alignment errors can give unacceptably many false positives). Access not checked.
- [exp] A PMC article (PMC4137709) is described in a summary as finding that the GUIDANCE alignment filter did not consistently improve positive-selection inference (authors and title not read). S, lead only.
- Direction note: these papers concern positive-selection calls (dN/dS above 1) and false positives. Whether a protein-guided aligner lowers genome-wide dN/dS (the M-906 claim) is not what they test. Candidates only.

**Related research with maths**
- [rel-main] Kryazhimskiy and Plotkin (above). Kimura 1968 (in bib) and Ohta T. 1973. Slightly deleterious mutant substitutions in evolution. Nature 246:96-98 (M): dN/dS well below 1 is what the neutral and nearly neutral theories expect for most proteins.
- [rel-ID] None found. Day's reading "1 minus 0.80 = 20% of mutations removed" is his own.

**In bib?** Not found by grep: Nei and Gojobori 1986, Kryazhimskiy and Plotkin 2008, Markova-Raina and Petrov 2011, Fletcher and Yang 2010. In bib: CSAC2005, Kimura1968.
**Search record.** 2026-12-10, WebSearch, WebFetch (one F). Queries: "Kryazhimskiy Plotkin population genetics of dN/dS PLoS Genetics 2008"; "Markova-Raina Petrov ... Fletcher Yang alignment errors positive selection"; "Fletcher Yang 2010 impact of alignment errors ...". Not found: a paper measuring how protein-guided against genome-wide alignment changes whole-genome human-chimp dN/dS.

---

## D. Protein sequence space, counts of molecules, searches and probability figures [M-402, M-407, M-408, M-412, M-414, M-417; M-401 is arithmetic]

**Maths sources**
- [maths] Eden M. 1967. Inadequacies of neo-Darwinian evolution as a scientific theory. In Moorhead PS, Kaplan MM, eds. Mathematical Challenges to the Neo-Darwinian Interpretation of Evolution. Wistar Institute Symposium Monograph 5. S (cited as "Inadequacies as a Scientific Theory", p. 11, in a Discovery Institute citation; the title as printed here is M). In bib as part of Wistar1967. A reprint PDF is listed at https://dynamics.org/Altenberg/LIBRARY/REPRINTS/Moorhead+Kaplan_Mathematical-Challenges-to-the-Neo-Darwinian-Interpretation-of-Evolution(1967)_150.pdf (hosted copy; copyright status unknown; not opened).
- [maths] Schützenberger MP. 1967. Algorithms and neo-Darwinian theory. Wistar volume, p. 75. S. In bib as part of Wistar1967. Ulam S. 1967. How to formulate mathematically problems of rate of evolution. Wistar volume, p. 21. S.
- [maths] Dembski WA, Marks RJ II. 2009. Conservation of information in search: measuring the cost of success. IEEE Trans Syst Man Cybern A 39:1051-1061. M (DOI unverified). The ID-side treatment of the "programmer supplies the fitness map" point in M-408.
- [maths] Dembski WA. 1998. The Design Inference. Cambridge UP. M.

**Experimental or data papers**
- [exp] Count of cells (M-402): Whitman WB, Coleman DC, Wiebe WJ. 1998. Prokaryotes: the unseen majority. PNAS 95:6578-6583. DOI 10.1073/pnas.95.12.6578 (M). S: the abstract gives 4-6 x 10^30 prokaryotic cells and 350-550 Pg C. OA (PMC33863), not opened.
- [exp] Milo R. 2013. What is the total number of protein molecules per cell volume? A call to rethink some published values. BioEssays 35(12):1050-1055? (volume and pages M). DOI 10.1002/bies.201300066 (S, from an aggregator URL). S: about 2-4 million proteins per cubic micron. OA via PMC3910158, not opened.
- [exp] Bar-On YM, Phillips R, Milo R. 2018. The biomass distribution on Earth. PNAS 115:6506-6511. M (DOI 10.1073/pnas.1711842115 unverified; not returned by search). OA.
- [exp] Sequence-to-function maps (M-408): Schuster P, Fontana W, Stadler PF, Hofacker IL. 1994. From sequences to shapes and back: a case study in RNA secondary structures. Proc R Soc Lond B 255:279-284. S (common structures are far rarer than sequences; sequences for a structure are scattered; neutral networks join neighbours).
- [exp] Lenski RE, Ofria C, Pennock RT, Adami C. 2003. The evolutionary origin of complex features. Nature 423:139-144. DOI 10.1038/nature01568. S (Caltech record and the lab page https://lenski.mmg.msu.edu/papers/nature2003/index.html appeared; not opened). The reference case for the evolutionary-algorithm side, and the one Day's side says depends on a programmer-supplied map.
- [exp] Operons and gene transfer (M-412, Eden's transfer count): Lawrence JG, Roth JR. 1996. Selfish operons: horizontal transfer may drive the evolution of gene clusters. Genetics 143:1843-1860 (pages M; the model S via a summary). Pal C, Hurst LD. 2004. Evidence against the selfish operon theory. Trends Genet 20:232-234 (S as named). Price MN, Huang KH, Arkin AP, Alm EJ. 2005. Operon formation is driven by co-regulation and not by horizontal gene transfer. Genome Res 15:809-819 (S; https://genome.cshlp.org/content/15/6/809). A rearrangement rate of 10^-2 to 10^-4 per generation in cultured E. coli was quoted in one summary without a source; lead only.
- There is no external source for Milton's 1 in 10^65 or Schützenberger's 10^-1000 and 10^-100 figures (M-414) beyond the Wistar volume and Day's relay. None found.

**Related research with maths**
- [rel-main] Häggström O. 2007. Intelligent design and the NFL theorems. Biol Philos 22(2):217-230. S (listed; full text not seen). Elsberry W, Shallit J. 2011. Information theory, evolutionary computation, and Dembski's complex specified information. Synthese 178:237-270. M.
- [rel-main] Rosenhouse J. 2022. Failures of Mathematical Anti-Evolutionism, ch. 4 "The Legacy of the Wistar Conference" (S: chapter listing at cambridge.org). In `bib-critics.md`.
- [rel-main] For M-417 (who built the modern synthesis): Provine WB. 1971 (2nd ed. 2001). The Origins of Theoretical Population Genetics. U Chicago Press (S: book record; Fisher, Haldane and Wright as the mathematical founders, per summaries). Mayr E, Provine WB, eds. 1980. The Evolutionary Synthesis. Harvard UP (M). Kingman JFC. 1982. The coalescent. Stoch Proc Appl 13(3):235-248, DOI 10.1016/0304-4149(82)90011-4 (S).
- [rel-ID] The Wistar contributors above. Axe 2004 and Gauger and Axe on landscape connectivity are under family 11. No further ID-authored paper was found for the "twenty questions" (M-407) or for Milton's figure.

**In bib?** Yes: Wistar1967 (Eden, Schützenberger, Ulam inside it); Rosenhouse via `bib-critics.md`. Not found by grep: Whitman 1998, Milo 2013, Bar-On 2018, Schuster 1994, Lenski 2003 as its own key, Lawrence and Roth 1996, Häggström 2007, Dembski and Marks 2009, Provine 1971, Kingman 1982.
**Search record.** 2026-12-10, WebSearch. Queries: "Milo 2013 what is the total number of protein molecules per cell volume ...; Bar-On Phillips Milo biomass ..." (Bar-On not returned); "Whitman Coleman Wiebe Prokaryotes the unseen majority ..."; "Mathematical Challenges to the Neo-Darwinian Interpretation of Evolution Wistar ..."; "Lawrence Roth selfish operon ..."; "Dembski Marks conservation of information in search Häggström ..."; "Lenski Ofria Pennock Adami ..."; "Schuster Fontana Stadler Hofacker ..."; "Provine ... Kingman coalescent 1982 history".

---

## E. Binomial genotype spread, joint probability of a named set, serial against aggregate fixation counts [M-701, M-702, M-703, M-704, M-705, M-706, M-709]

**Maths sources**
- [maths] Barton NH, Etheridge AM, Véber A. 2017. The infinitesimal model: definition, derivation, and implications. Theor Popul Biol 118:50-73. DOI 10.1016/j.tpb.2017.06.001. S; OA (CC BY per a search summary; a PDF copy is listed at https://www.zoology.ubc.ca/~mmosmond/let/pdfs/BartonEtAl2017.pdf). Within-family trait distribution is Gaussian in the many-loci limit; relevant to whether a falling coefficient of variation with more loci means a falling response (M-702).
- [maths] Sella G, Barton NH. 2019. Thinking about the evolution of complex traits in the era of genome-wide association studies. Annu Rev Genomics Hum Genet 20:461-493. DOI 10.1146/annurev-genom-083115-022316. S; OA (CC BY 4.0; ISTA research explorer https://research-explorer.ista.ac.at/record/6855).
- [maths] Pritchard JK, Pickrell JK, Coop G. 2010. The genetics of human adaptation: hard sweeps, soft sweeps, and polygenic adaptation. Curr Biol 20(4):R208-R215. DOI 10.1016/j.cub.2009.11.055. S; OA (PMC2994553). Polygenic adaptation (small frequency shifts at many loci) can drive rapid change without a sweep signature; bears on M-703 and M-704, since a pre-specified set of fixations is not the target of polygenic selection.
- [maths] Kondrashov AS. 1988. Deleterious mutations and the evolution of sexual reproduction. Nature 336:435-440. S (reference-list entry); threshold-selection model.
- The joint probability p^n against "any k of M" (M-703, M-704) is elementary binomial and Poisson-binomial probability; no paper is needed.

**Experimental or data papers.** The "Bernoulli barrier" is a mathematical claim about Day's own model; no experiment is attached. The Sella and Barton review summarises GWAS-scale data on trait architecture (S). None found beyond that.

**Related research with maths**
- [rel-main] Walsh B, Lynch M. 2018. Evolution and Selection of Quantitative Traits. Oxford UP. M.
- [rel-main] The "specified against any" move (M-704) is discussed in the critique literature cited in D (Häggström; Elsberry and Shallit). An algorithmic-information critique also appeared (arXiv https://arxiv.org/pdf/0901.0399; authors not read; S).
- [rel-ID] Sanford J. 2005. Genetic Entropy and the Mystery of the Genome. FMS Publications. M. Sanford J, Baumgardner J, Brewer W, Gibson P, ReMine W. 2007. Mendel's Accountant: a biologically realistic forward-time population genetics program. Scalable Computing: Practice and Experience 8(2):147-165 (S: journal from an ORNL record, authors from an NCI listing; an open copy is listed at https://core.ac.uk/download/351114229.pdf, not opened). A many-loci, small-effect model that claims steady fitness decline: related in subject to M-701 and M-702 but not the same model. Mainstream counterparts on mutation load: Lynch M, Gabriel W. 1990. Mutation load and the survival of small populations. Evolution 44:1725-1737 (M); Lynch M, Bürger R, Butcher D, Gabriel W. 1993. The mutational meltdown in asexual populations. J Hered 84:339-344 (S as named).
- M-705 (does a longer fixation time enter the Darwillion) and M-709 (does MITTENS 3.0 omit the Bernoulli Barrier) are textual checks of Day's papers. None found.

**In bib?** Not found by grep: Barton 2017, Sella and Barton 2019, Pritchard 2010, Kondrashov 1988, Sanford 2005, Sanford 2007, Lynch and Gabriel 1990.
**Search record.** 2026-12-10, WebSearch. Queries: "Barton Etheridge Véber the infinitesimal model ..."; "Sella Barton Thinking about the evolution of complex traits ..."; "Pritchard Pickrell Coop genetics of human adaptation ..."; "Kondrashov 1988 ... Lynch Gabriel ..."; "Sanford Genetic Entropy ... Mendel's Accountant ...".

---

## F. Sweeps, hitchhiking and the all-fixations model [M-018, M-019, M-901]

**Maths sources**
- [maths] Smith JM, Haigh J. 1974. The hitch-hiking effect of a favourable gene. Genet Res 23:23-35. M (not returned by the search).
- [maths] Charlesworth B, Morgan MT, Charlesworth D. 1993. The effect of deleterious mutations on neutral molecular variation. Genetics 134(4):1289-1303. S (background selection; the reduction is an exponential function of the genomic deleterious mutation rate). PMC1205596 appeared; OA, not opened.
- [maths] Gillespie JH. 2000. Genetic drift in an infinite population: the pseudohitchhiking model. Genetics 155:909-919. M.
- [maths] Kaplan, Hudson, Langley 1989 and Stephan, Wiehe, Lenz 1992: see family 2.

**Experimental or data papers**
- [exp] Hernandez RD et al. 2011. Classic selective sweeps were rare in recent human evolution. Science 331:920-924. S (diversity dips of about 30% around human-specific substitutions; read by the authors as classic sweeps not dominant; DOI 10.1126/science.1198878 unverified).
- [exp] A 2014 Mol Biol Evol follow-up (PMC4245817; authors not read) cites Hernandez with "but see Enard et al. 2014". Enard D, Messer PW, Petrov DA. 2014. Genome-wide signals of positive selection in human evolution. Genome Res 24:885-895. M.
- [exp] Kern AD, Hahn MW. 2018. The neutral theory in light of natural selection. Mol Biol Evol 35(6):1366-1371. S (PDF listed at hahnlab.sitehost.iu.edu; fetch failed). Argues selection at linked sites undermines the neutral prediction.
- [exp] Jensen JD et al. 2019. The importance of the neutral theory in 1968 and 50 years on: a response to Kern and Hahn 2018. Evolution 73(1):111-114. S for existence (named in summary); DOI M.

**Related research with maths**
- [rel-main] Pritchard et al. 2010 (cluster E) is the polygenic alternative to sweeps. Garud NR et al. 2015 (soft sweeps in Drosophila, PLoS Genet 11:e1005004) and Berg and Coop 2014 (polygenic adaptation): M, not returned.
- [rel-main] Phung TN, Huber CD, Lohmueller KE. 2016. Determining the effect of natural selection on linked neutral divergence across species. PLoS Genet 12(8):e1006199. In bib (Phung2016).
- [rel-ID] None found. Day's "every fixation rides a sweep" (M-019) is his model; no ID-authored paper was located.
- M-901 (ROOT as a universal over mechanisms): the mechanisms it names have mainstream sources above (gBGC in B; hitchhiking and background selection here; incomplete lineage sorting in G).

**In bib?** Yes: Phung2016. Not found by grep: Smith and Haigh 1974, Charlesworth 1993, Gillespie 2000, Hernandez 2011, Enard 2014, Kern and Hahn 2018, Jensen 2019.
**Search record.** 2026-12-10, WebSearch. Queries: "Hernandez 2011 classic selective sweeps ... Garud ..." (Garud not returned); "Charlesworth Morgan Charlesworth 1993 ... Smith Haigh 1974 ..." (Smith and Haigh not returned); "Kern Hahn The neutral theory in light of natural selection ...".

---

## G. Ancestral Ne, start state, circularity of Ne = 10,000, and "neutral theory as retreat" [M-202, M-211, M-218, M-220; M-114 is in A]

**Maths sources**
- [maths] Kingman JFC. 1982. The coalescent. Stoch Proc Appl 13(3):235-248. DOI 10.1016/0304-4149(82)90011-4. S.
- [maths] Wakeley J. 2009. Coalescent Theory: An Introduction. Roberts and Co. M (a search for the theta-to-ancestral-Ne step returned nothing).
- [maths] Kimura 1968 (in bib): k = mu under neutrality. King JL, Jukes TH. 1969. Non-Darwinian evolution. Science 164:788-798. M (not returned).
- [maths] Li H, Durbin R. 2011. Inference of human population history from individual whole-genome sequences. Nature 475:493-496. DOI 10.1038/nature10231. S. PSMC infers Ne history from the distribution of coalescence times in one diploid genome and is reliable only beyond about 20,000 years. It is a route to ancestral Ne that does not assume k = mu, but it assumes a mutation rate and generation time. OA copy PMC3154645, not opened.

**Experimental or data papers**
- [exp] Hobolth A et al. 2007. Genomic relationships and speciation times of human, chimpanzee, and gorilla inferred from a coalescent hidden Markov model. PLoS Genet 3:e7. In bib (Hobolth2007). A later paper is quoted in a search result as giving an ancestral human-chimpanzee Ne of 2-10 times the present human Ne.
- [exp] Mailund T et al. 2011. Estimating divergence time and ancestral effective population size of Bornean and Sumatran orangutan subspecies using a coalescent hidden Markov model. PLoS Genet 7:e1001319 (DOI 10.1371/journal.pgen.1001319 S; title M). Mailund T et al. 2012. A new isolation with migration model along complete genomes infers very different divergence processes among closely related great ape species. PLoS Genet 8:e1003125 (M; PMC3527290 appeared, not checked).
- [exp] Schiffels and Durbin 2014 (in bib, Schiffels2014) and Schrago 2014 (in bib, Schrago2014): ancestral Ne on the human lineage.
- The start-state question (M-202: empty against full at the split): the coalescent papers are the mainstream treatment of standing ancestral variation (incomplete lineage sorting in about 1% of the genome is quoted in one result, PMC3044849, not read). A paper stating the start state of a pipeline-style model: none found.

**Related research with maths**
- [rel-main] Kern and Hahn 2018 and Jensen et al. 2019 (cluster F) debate whether neutral theory is a null or in retreat; Ohta 1973 (cluster C) is the nearly neutral extension. For the history behind "post-hoc retreat" (M-220): Provine 1971 (cluster D) and Kimura 1983 (in bib).
- [rel-ID] None found. M-218 (which terms of the MITTENS-style bound limit total k) is Day's own retraction of 2026-05-07; its maths is families 2, 3 and 8.

**In bib?** Yes: Hobolth2007, Schiffels2014, Schrago2014, Kimura1968, Kimura1983. Not found by grep: Kingman 1982, Li and Durbin 2011, Mailund 2011 and 2012, King and Jukes 1969, Wakeley 2009.
**Search record.** 2026-12-10, WebSearch. Queries: "Hobolth coalescent hidden Markov model human chimpanzee gorilla ancestral effective population size ... Mailund ..."; "Li Durbin 2011 inference of human population history ... PSMC"; "Kingman 1982 coalescent ... Wakeley ..." (Wakeley part not returned).

---

## H. Ancient-DNA frequency series: temporal Ne and what the panel counts [M-307, M-308]

**Maths sources**
- [maths] Waples RS. 1989. A generalized approach for estimating effective population size from temporal changes in allele frequency. Genetics 121:379-391. M (not returned).
- [maths] Nei M, Tajima F. 1981. Genetic drift and estimation of effective population size. Genetics 98:625-640. M. Jorde PE, Ryman N. 2007. Unbiased estimator for genetic drift and effective population size. Genetics 177:927-935. M (not returned).
- [maths] Fournier R et al. 2023. Haplotype-based inference of recent effective population size in modern and ancient DNA samples (HapNe). Nat Commun, DOI 10.1038/s41467-023-43522-6 (S for DOI and title; volume and pages not read). OA (PMC10692198), not opened.
- [maths] Huang, Carmi and Ringbauer. 2025. Estimating effective population size trajectories from time-series identity-by-descent segments (TTNE). Genetics, DOI 10.1093/genetics/iyae212 (S; author names from a summary). OA preprint at bioRxiv 10.1101/2024.05.06.592728.

**Experimental or data papers**
- [exp] Mathieson I et al. 2015. Genome-wide patterns of selection in 230 ancient Eurasians. Nature 528:499-503. DOI 10.1038/nature16152. In bib (Mathieson2015). S: the 1240k capture reagent (more than 1.2 million SNPs) was developed for it; a bioRxiv result says the panel had produced more than 70% of genome-wide ancient human data as of October 2022. This is the family of panel behind the "1,211,499" and "1,143,671" site counts in M-308.
- [exp] Allentoft ME et al. 2015. Population genomics of Bronze Age Eurasia. Nature 522:167-172. M (not confirmed to use the 1240k panel).
- [exp] A Zenodo record (https://zenodo.org/records/18320599, "Published January 10, 2026") came back for a query on drift variance in 17,629 ancient European genomes at about 890,000 putatively neutral loci in 500-year bins. Authorship was not read and the match to M-307 or M-308 is unconfirmed. S, not opened; a lead, not a source.
- [exp] Mathieson and Terhorst 2022 (in bib, MathiesonTerhorst2022) tests selection directly in Bronze Age Britain.

**Related research with maths.** [rel-main] Ancient-DNA selection scans are under family 13; the temporal-Ne estimators above are the standard route to a drift variance. [rel-ID] None found.

**In bib?** Yes: Mathieson2015, MathiesonTerhorst2022. Not found by grep: Waples 1989, Jorde and Ryman 2007, Nei and Tajima 1981, HapNe, TTNE, Allentoft 2015.
**Search record.** 2026-12-10, WebSearch. Queries: "Waples 1989 temporal method ... Jorde Ryman 2007 ... ancient DNA temporal Ne" (the two named papers not returned); "Mathieson 2015 ... Allentoft ... 1240k".

---

## I. Averaging a rate over a stochastic process, and whether standard models match real populations [M-101, M-117]

**Maths sources**
- [maths] Gingerich PD. 1983. Rates of evolution: effects of time and temporal scaling. Science 222:159-161. S (rates decline systematically with the length of the interval over which they are measured; DOI 10.1126/science.222.4620.159 unverified).
- [maths] Gingerich PD. 2001. Rates of evolution on the time scale of the evolutionary process. Genetica 112-113:127-144. S (stationary scaling; about 0.2 standard deviations per generation as a conservative generational rate; PDF listed at deepblue.lib.umich.edu, not opened).
- [maths] Haldane JBS. 1949. Suggestions as to quantitative measurement of rates of evolution. Evolution 3:51-56. M.

**Experimental or data papers**
- [exp] Hendry AP, Kinnison MT. 1999. The pace of modern life: measuring rates of contemporary microevolution. Evolution 53:1637-1653. S (haldanes against darwins; correlated but not the same).
- [exp] For M-117, drift experiments: Buri P. 1956. Gene frequency in small populations of mutant Drosophila. Evolution 10:367-402. S (citation as quoted in several secondary sources; about 107 vials of 16 flies for 19 generations; one secondary source says bw75 was lost in 30 and fixed in 28 vials by generation 19; effective size about 9). The primary paper was not read and sources disagree on 105 against 107 populations. JSTOR (paywalled); a lecture handout is at https://www.staff.uni-mainz.de/birkner/SMPB13/folien_Buri-Experiment1956_25.4.2013.pdf (secondary, not opened).
- The M-117 claim names "pedigree studies, fruit flies, rats, humans". Only the fruit-fly experiment was matched. None found for rats or human pedigrees in this pass.

**Related research with maths**
- [rel-main] A 2025 perspective on rate-time relationships cites Gingerich 1983 and Hendry and Kinnison 1999 (https://www.zoology.ubc.ca/~otto/veg/Readings/DeLisle2025.pdf; authors inferred from the file name; not read). S, lead only.
- [rel-ID] None found. The averaging objection (an observed X over Y is a mean, not a bound) is argued in the critics' and Day's own material; no ID-authored paper on rate scaling was located.

**In bib?** Not found by grep: Gingerich 1983 and 2001, Hendry and Kinnison 1999, Buri 1956, Haldane 1949.
**Search record.** 2026-12-10, WebSearch. Queries: "Gingerich 1983 rates of evolution ... Hendry Kinnison 1999 ..."; "Buri 1956 convergence of genetic drift Drosophila melanogaster ...".

---

## J. Founder-event hazard of recessive homozygotes [M-501]

**Maths sources.** The analytic figure (0.06 x 0.39 = 2.34%) is binomial arithmetic on carrier frequency; no paper is needed. Wright-Fisher founder simulation: Wright 1931 (family 1).

**Experimental or data papers**
- [exp] Lohmueller KE et al. 2008. Proportionally more deleterious genetic variation in European than in African populations. Nature 451:994-997. DOI 10.1038/nature06611 (S, from an IDEAS record URL). A news summary quotes Lohmueller saying the title can mislead, since the two groups carry similar numbers of deleterious SNPs per genome. Lohmueller appears in the bib only as a co-author of other entries (Kim2017, Huber2017, Phung2016).
- [exp] Peischl S, Dupanloup I, Kirkpatrick M, Excoffier L. 2013. On the accumulation of deleterious mutations during range expansions. Mol Ecol 22(24):5972-5982. S (arXiv 1306.1652 is OA); expansion load can persist for thousands of generations. DOI M.
- No paper on constitutional mismatch repair deficiency (CMMRD) in founder populations was searched. None found.

**Related research with maths.** [rel-main] The two papers above and Lynch and Gabriel 1990 (cluster E). [rel-ID] Sanford 2005 and Mendel's Accountant (cluster E) treat accumulation of load; no ID paper on founder hazards was located.

**Search record.** 2026-12-10, WebSearch. Query: "Lohmueller 2008 ... Peischl Dupanloup Kirkpatrick Excoffier ...".

---

## K. Constancy of the mutation spectrum between the LTEE and humans [M-935]

**Maths sources.** None needed (a comparison of spectra).

**Experimental or data papers**
- [exp] Wielgoss S, Barrick JE, Tenaillon O, et al. 2011. Mutation rate inferred from synonymous substitutions in a long-term evolution experiment with Escherichia coli. G3 1(3):183-186. DOI 10.1534/g3.111.000406. S (19 genomes at 40,000 generations; 8.9 x 10^-11 per base pair per generation; significant bias towards AT). OA via PMC3246271, not opened. Not in bib; Barrick2009, Good2017 and Tenaillon2016 are.
- [exp] Harris K, Pritchard JK. 2017. Rapid evolution of the human mutation spectrum. eLife 6:e24284. DOI 10.7554/eLife.24284 (S; almost every great ape species and continental group shows a distinct spectrum; TCC to TTC elevated in Europeans; a possible burst about 15,000 to 2,000 years ago). OA (eLife; PMC5435464); the fetch failed. Not in bib (HarrisNielsen2013 is a different paper).
- [exp] Tenaillon 2016 (in bib) is the 50,000-generation source and uses synonymous changes as a proxy for the point-mutation rate (per a Wielgoss follow-up summary).

**Related research with maths.** [rel-main] none beyond the above. [rel-ID] none found.

**Search record.** 2026-12-10, WebSearch. Queries: "Harris Pritchard rapid evolution of the human mutation spectrum ... Wielgoss ..."; "Wielgoss Barrick Tenaillon Cruveiller Lenski mutation rate inferred ...".

---

## L. External biology claims, and between-group distance to apes [M-933, M-934; both open objects]

Both objects come from December 2026 material in the repository; their content is not restated here.

**M-934 (new genetic information by duplication, horizontal transfer, exon shuffling, de novo genes; evo-devo).**
- [exp] Tautz D, Domazet-Lošo T. 2011. The evolutionary origin of orphan genes. Nat Rev Genet 12:692-702. DOI 10.1038/nrg3053 (S; key points: orphan genes occur in all genomes; de novo origin from non-coding regions is an important mechanism; pages M). Paywalled or a green copy; later de novo reviews appeared on PMC (PMC9233646, PMC4383367, PMC6542195; not opened).
- [maths] Ohno S. 1970. Evolution by Gene Duplication. Springer. M. Gilbert W. 1978. Why genes in pieces? Nature 271:501. M. Neither was returned by the search.
- [rel-ID] The reposting's claim is an ID-side critique of those mechanisms; the ID literature on them (Behe 2007, Axe) was not searched here; see families 10 and 11.

**M-933 (fixation counts as a distance between human groups and a chimpanzee).**
- [exp] The search found Reich-lab material, not one clean source: a D-statistic paper reporting excess mismatching to chimpanzee in non-Africans compared with Africans (3.3 < |Z| < 9.4 in one snippet), the SGDP SNP paper at https://reich.hms.harvard.edu/sites/reich.hms.harvard.edu/files/inline-files/SGDP_SNP_paper_Nature%281%29_0.pdf, and a statement that mutations accumulated about 5% faster in non-Africans since divergence. S; the exact papers (probably Mallick et al. 2016, Nature 538:201-206, DOI 10.1038/nature18964, M) and their numbers must be read before use. A lead, not a verdict.
- [rel-ID] None found.

**Search record.** 2026-12-10, WebSearch. Queries: "Tautz Domazet-Lošo ... Ohno ... Gilbert"; "Africans versus non-Africans equally distant from chimpanzee genome divergence human populations ...".

---

## Objects with nothing found, or needing no paper

- **No paper located (Day-specific constructs or textual checks):** M-125 (relictation), M-904 (sigillation; mesas to mechanism), M-911 (share of divergence inside mesas), M-902 (only general clock-dispersion literature, see B), M-218 (Day's own bound and its retraction), M-705 and M-709 (textual checks of Day's papers), M-107, M-121 and M-305 (the d construction and its regression), M-414 (Milton and Schützenberger figures: only the Wistar volume), M-501 (CMMRD founder hazard), M-933 (no single paper), M-018 and M-019 beyond the general sweep papers in F.
- **Not a literature question:** M-909 (evidential weight of endorsements and credentials); no search run. M-417 is a history question; see D.
- **Arithmetic-only (26):** see Scope; no search run.
- **Not searched for lack of budget:** ID or creationist literature for M-402 and M-407 beyond the Wistar volume; the rats and human-pedigree parts of M-117; CMMRD.

## Papers most needed but not opened (fetch list for the owner)

1. Yoo et al. 2025 (Nature 641): needed to tie M-922, M-902 and M-911 to the paper's own divergence figures. OA per PMC12058530; nature.com and PMC blocked or redirected my fetch tool.
2. Kryazhimskiy and Plotkin 2008 is open (F): read the full text for M-907. Then Markova-Raina and Petrov 2011 and Fletcher and Yang 2010 for M-906.
3. Buri 1956, Gingerich 1983 and Stephens 1998: the primary papers behind M-117, M-101 and M-306.
4. Barton, Etheridge and Véber 2017 and Sella and Barton 2019 (both CC BY) for M-701 and M-702.
5. Waples 1989 and Jorde and Ryman 2007 for M-307.
6. Harris and Pritchard 2017 and Wielgoss 2011 for M-935.
7. Milo 2013, Whitman 1998 and Bar-On 2018 for M-402's biosphere inputs.

_Lead spot check (2026-12-11, seed 53): 4 DOIs resolved on Crossref with matching title, year and volume/pages (Kryazhimskiy-Plotkin 2008, Harris-Pritchard 2017, Fournier 2023, Yoo 2025): 4/4._
