# Branch C

```mermaid
flowchart TD
  n_C["C: European aDNA shows ~zero fixations from intermediate freque<br/><small>day · int:non-sequitur · fid:n/a · ext:contradicted (scoped)</small>"]
  style n_C fill:#fde2c8,stroke:#b45309
  n_C --> n_ROOT
  n_C -->|supports| n_ROOT
  n_C -->|depends-on| n_C2
  n_C -->|depends-on| n_C4
  n_C -.->|attacks| n_C5
  n_C1["C1: The 1240k capture panel is ascertained on present-day variab<br/><small>literature · int:holds · fid:accurate · ext:supported</small>"]
  style n_C1 fill:#e5e7eb,stroke:#374151
  n_C1 --> n_C
  n_C1 -.->|attacks| n_C
  n_C1 -.->|attacks| n_C6
  n_C1a["C1a: Day: panel ascertainment bias would favor detecting recent f<br/><small>day · int:holds · fid:n/a · ext:contested</small>"]
  style n_C1a fill:#fde2c8,stroke:#b45309
  n_C1a --> n_C1
  n_C1a -.->|attacks| n_C1
  n_C1a -->|supports| n_C6
  n_C2["C2: Bio-Cycle model: a generation-overlap factor d = 0.45, fitte<br/><small>day · int:non-sequitur · fid:unverifiable · ext:contested</small>"]
  style n_C2 fill:#fde2c8,stroke:#b45309,stroke-width:3px
  n_C2 --> n_C
  n_C2 -->|supports| n_C
  n_C2 -->|supports| n_A4
  n_C2 -->|depends-on| n_C2a
  n_C2 -->|depends-on| n_C2c
  n_C2a["C2a: d is derived from life tables as d = T x (integral of mortal<br/><small>day · int:holds · fid:unverifiable · ext:contested</small>"]
  style n_C2a fill:#fde2c8,stroke:#b45309,stroke-width:3px
  n_C2a --> n_C2
  n_C2a -->|supports| n_C2
  n_C2a -->|depends-on| n_A4
  n_C2b["C2b: Across six countries 1950-2023, d and k are linearly related<br/><small>day · int:non-sequitur · fid:unverifiable · ext:pending</small>"]
  style n_C2b fill:#fde2c8,stroke:#b45309
  n_C2b --> n_C2
  n_C2b -->|supports| n_C2
  n_C2b -->|supports| n_B3
  n_C2c["C2c: The constant TYR/SLC45A2 selection-coefficient ratio across <br/><small>day · int:non-sequitur · fid:n/a · ext:contradicted</small>"]
  style n_C2c fill:#fde2c8,stroke:#b45309
  n_C2c --> n_C2
  n_C2c -->|supports| n_C2
  n_C2d["C2d: Chicken TSHR requires d = 1.02 (discrete generations), human<br/><small>day · int:holds · fid:unverifiable · ext:contested</small>"]
  style n_C2d fill:#fde2c8,stroke:#b45309
  n_C2d --> n_C2
  n_C2d -->|supports| n_C2
  n_C3["C3: CCR5-delta32 under the strongest observed selection implies <br/><small>day · int:pending · fid:unverifiable · ext:pending</small>"]
  style n_C3 fill:#fde2c8,stroke:#b45309
  n_C3 --> n_C
  n_C3 -->|supports| n_A2
  n_C3 -->|supports| n_A
  n_C4["C4: Drift variance (hence Ne) varied 3.3-fold (pan-European) to <br/><small>day · int:pending · fid:pending · ext:pending</small>"]
  style n_C4 fill:#fde2c8,stroke:#b45309
  n_C4 --> n_C
  n_C4 -->|supports| n_C
  n_C4 -.->|attacks| n_C5
  n_C5["C5: Zero fixations in 240 generations is the neutral prediction <br/><small>critic · int:pending · fid:unverifiable · ext:pending</small>"]
  style n_C5 fill:#dbeafe,stroke:#1d4ed8
  n_C5 --> n_C
  n_C5 -.->|attacks| n_C
  n_C5 -->|depends-on| n_C5b
  n_C5a["C5a: Day: Ne = 10,000 comes from theta = 4 Ne mu, which presuppos<br/><small>day · int:pending · fid:n/a · ext:pending</small>"]
  style n_C5a fill:#fde2c8,stroke:#b45309
  n_C5a --> n_C5
  n_C5a -.->|attacks| n_C5
  n_C5a -->|depends-on| n_C4
  n_C5b["C5b: A temporal-method Ne from ancient genomes (8,139 over 102 ge<br/><small>critic · int:holds · fid:n/a · ext:supported</small>"]
  style n_C5b fill:#dbeafe,stroke:#1d4ed8
  n_C5b --> n_C5
  n_C5b -.->|attacks| n_C5a
  n_C5b -.->|attacks| n_C4
  n_C6["C6: Ancient DNA falsifies the constant-rate clock: 99.8% of fixa<br/><small>day · int:non-sequitur · fid:unverifiable · ext:contradicted</small>"]
  style n_C6 fill:#fde2c8,stroke:#b45309
  n_C6 --> n_C
  n_C6 -->|supports| n_C
  n_C6 -->|supports| n_B4
  n_C7["C7: Day: 'genetic drift isn't happening at all over the last 700<br/><small>day · int:non-sequitur (scoped) · fid:n/a · ext:contradicted (scoped)</small>"]
  style n_C7 fill:#fde2c8,stroke:#b45309
  n_C7 --> n_C
  n_C7 -->|depends-on| n_C
  n_C7 -->|supports| n_B2
  n_A(["A (other branch)"])
  n_A2(["A2 (other branch)"])
  n_A4(["A4 (other branch)"])
  n_B2(["B2 (other branch)"])
  n_B3(["B3 (other branch)"])
  n_B4(["B4 (other branch)"])
  n_ROOT(["ROOT (other branch)"])
```

## Scoped values

A value marked `(scoped)` above holds only within this ruled scope (`verdict_scope`); it is never read bare.

| Claim | Field | Value | Scope (verbatim) |
|---|---|---|---|
| C | external | contradicted (scoped) | `contradicted`, scoped: the inference from the blog's zero (B10; Q276) that the zero "decisively favors" MITTENS over the Modern Synthesis expectation fails against that expectation on every reading of the comparator: under the literal reading R-e (a substitution total, Q275) the mainstream model expects about zero on the zero-reported statistics (<= 4.7e-31; <= 0.36 with its strong class at s = 0.1); under R-a, R-b and the gap (s_L5 <= 0.02, which includes Day's s = 0.001 and 0.01 in the model's units, s_L5 = 2 s_Day; provisional, L5b/L5c) the required rate itself predicts zero; under R-d′ (the 15,556 as within-window crossings, the post's own sense of "fixation"; s_L5 >= 0.025 at 350 generations, s* on B10 in (0.02, 0.03] at the post's own 20 y clock and 0.03-0.05 at 25 y) the zero does exclude the comparator, but only as Day attributes it, and Q275 then fails as an attribution. Shares its root with the internal `non-sequitur`. The observation stands. Day's reported M10 is outside this scope and bites at s_L5 = 0.02 (standing, 25 y) and 0.01 (standing, const, 20 y). reading-dependent: R-e / R-a / R-b / gap -> contradicted; R-d′ -> supported against the attributed comparator; under MA-33's "neither criterion sets the field" (not used, lead ruling 2): contested |
| C7 | internal | non-sequitur (scoped) | Scope: the fixation reading governs - the count is true and the inference "so drift is not happening" is the non-sequitur at C; the strict allele-frequency drift reading is `n/a` (rhetoric, unscored) and the census reading is pending a sourced census (flips at about 8.2e5) |
| C7 | external | contradicted (scoped) | Scope: the fixation reading governs - the count itself is supported (P about 1e-17 for a fixation from p0 = 0.5 in 280 generations) and the conclusion "drift isn't happening" is contradicted by R4 C1d (F_adj 0.002-0.014 between AADR bins, 28-250 generations), with attribution to drift vs admixture, structure and composition left open at B2e; strict reading `n/a` (rhetoric), census reading pending |
