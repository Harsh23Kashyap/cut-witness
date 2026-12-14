# Cut certificates — prospective source-conformance and preprocessing study

## Objective and honest comparison
Implement the selected2004 paper’s unary, pairwise and regular ternary graph constructions, plus its F3 regrouping. Add an inspectable preprocessing/mincut certificate with variable-flip provenance and independently checkable energy preservation. Correct source construction is the exact baseline. Neither regrouping nor variable flipping is claimed novel. The practical addition is a portable review/certificate interface; no claim of lower minima than a correct exact algorithm.

No author implementation was acquired; this is formula-based. Fullpaper and all tables read/visually checked as logged. Role/title qualifications remain in acquisition metadata. No model/GPU, private images, clinical data, emails or paid resources.

## Fixed cohorts before outcomes

1. Unary: all25tables in{-2,-1,0,1,2}^2.
2. Pairwise: all81tables in{-1,0,1}^4, ordered00,01,10,11.
3. Ternary: all6561tables in{-1,0,1}^8, ordered000,001,010,011,100,101,110,111.

For each pair/ternary table, classify regularity using every two-variable projection. Search variable-flip masks in ascending integer order; first mask making the table regular is selected. If none exists, return an explicit refusal/witness, without clamping capacities or changing table values. Report unflipped regular, flip-regularizable, and unrepresented-by-this-route counts separately. Unary needs no flip. Compare all accepted minima and all original-assignment energy identities to independently enumerated original energies; ties are allowed and must not be interpreted as different quality.

4. Factorization cohort: n=4, allfour triple scopes(0,1,2),(0,1,3),(0,2,3),(1,2,3). Base factor on each scope is-w times the indicatorallthree1, with each of thefour weights independently chosenfrom{1,3}:16base weightvectors. For each of6variablepairs and eachshift in{-3,-2,-1,1,2,3}, addshift*indicator(pairboth1) to the lexicographically first containing triple and subtract the same function from the other containing triple. These576crafted factorizations leave the aggregate unchanged and regular. Fixed unary tables[(−1,2),(0,−2),(3,1),(−2,−2)] apply to thefour variables.

Report per-factor naive gate acceptance, full aggregate regularity, regrouping steps, energy-preservation failures and graph/minimum agreement. The naive gate is an incomplete authored control, not the paper’s method. Correct source regrouping and the certificate route should tie on exact minima. These are deliberately crafted invariance tests, not a prevalence sample or image benchmark.

## Algorithm and certificate
Use exact Python integers. For regularF1/F2/F3 terms implement source Section8 constructions, including constants. ForF3regrouping use lexicographically first offending triple/pair; for every other triple containing that pair compute maxprojectionfunctional overits third-bitcontexts, with the offending triple receiving the negative sum. Subtract the corresponding pairboth1 function from each factor. Assert the global truth table unchanged and the count of irregular projections strictly decreases. No arbitrary iteration cap replacing the stated progress condition; stop on invariant failure.

Use a deterministic integer maxflow implementation with a residual reachable-set cut. Certificate includes original table/factors, selectedflipmask, transformed/regroupedterms, each transfer/progress record, nonnegative graph edges, offset, flowvalue,cutlabels and decodedoriginal labels. For each accepted input check every original assignment: originalenergy equals offset plus minimum auxiliary cutcost. The decodedcut label must achieve the independently enumerated original minimum. Do not demand identical labels when ties exist.

For rejected inputs store every attempted flip’s first violating pair/context witness and original brute minimum for research comparison only; the productionroute refuses rather than implying the original energy is globally unsolvable. No approximate repair/clamping branch.

## Endpoints and validation
Primary: full-domain coverage; exact accepted-minimum agreement; exact assignment-wise graph representation; full factorization energy invariance. Report all refusal/flip/regrouping/tie counts with denominators. No significance test or natural-data gain claim.

Independent checker must enumerate the explicit cohort separately, verify regularity/witnesses/flipminimality without trusting the runner’s classification, enumerate every assignment and every auxiliarycut as feasible, validate all graph/offset identities and original minima, and verify each regrouping transfer/progress. Graph maxflow is checked against brute cut minima on the small graphs. A fresh empty-directory run must match every scientific body; observational timingmetadata separate.

Commit protocol and runner before first outcomes. First-results path refuses overwrite. Unexpected runtime/check failure stops scoring; preserve FIRST_FAILURE. No changing the domain/order/tie rules after seeing counts without a separately labelled amendment. Larger image tasks, label-quality benchmarks and upstream-code runs remain unperformed unless separately specified.

## Application boundary
An interactive energy/cut desk will inspect original and transformed terms, projections, witness/refusal, graph edges, offset and decoded labels, with finite step-through regrouping and JSON certificate export. Authored examples and custom inputs must be labelled; bounded preflight is not a global guarantee for arbitrary higher-order functions. No clinical/segmentation-accuracy claim.
