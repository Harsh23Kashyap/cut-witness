# Ramin Zabih — source and interpretation

Full13pages/962layoutlines of Kolmogorov/Zabih2004TPAMI read, including F2/F3constructive results, regularity necessity, regroupingproof, graph-cutconstruction summary, NP-hardness and additivity appendices, references. All16tables and graphconstructionFigures2/3 visually inspected fromPDFpages5–10and12. SelectedPDF hash/acquisition recorded. No claim of comprehensive later-literature review or latest-code execution.

Identity checks found no Zabih match in original294 or current register. CornellTech primary profile says professor; personal profile lists Google/onleave; A&S indexed page says ProfEmeritus and direct webtool retrieval failed. Preserve those descriptions; do not infer recruiting/advising availability or resolve the discrepancy by choosing the favorable title. Research can proceed, no outreach.

The primary graphcuts software URL currently returns only a title in HTML, without a code link. Author code not acquired, not proof that none exists. Independent source-formula implementation required if proceeding.

F2: the pair table has to satisfyE00+E11<=E01+E10; arbitrary signed unary values/constants are allowed, but cut capacities must be nonnegative. Pair tableA,B,C,D becomesconstantA plusunaries(0,C-A),(0,D-C),directedge(0->1 costB+C-A-D). Omitting energy offsets invalidates returned values even if minimizers agree.

F3: regularity is the condition over all two-variable projections. An aggregate may be regular while its individual triple factors are not. The paper already proves constructive regrouping; refusing every irregular factor before considering the aggregate is an intentionally incomplete control, not the authors’ algorithm. Keep a correct full-source regrouping control.

For each regular ternary table, the parity functionalP selects the source/sink orientation of a single auxiliary-node construction. Verify all original assignments after minimizing auxiliary labels, not just one final optimum. The paper’s graph representability definition allows an additive constant; certificates must expose it.

Variable flips are already discussed in footnote5. A lossless label inversion is not a new optimization discovery. Rejection after the finite flip/regularity route says only that this route found no representation, not that an arbitrary energy cannot be solved by another method. General regularity is necessary for fixed-label graph representability, with sufficiency proved here forF2/F3, not all higher-order functions.

Planned utility extension: an inspectable certificate covering input checks, label decoding, regrouping, energy offsets, graph edges/capacities and mincut. Its independently checkable evidence must supplement the correct source construction, not claim stronger energy minima than an already exact method. No image-quality, clinical, hardware-speed or new-general-algorithm claim.
