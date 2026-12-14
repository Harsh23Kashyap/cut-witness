# Cut Witness

A small energy function is easier to trust when its representation is inspectable. Cut Witness lets you select an assignment, inspect the corresponding minimum-auxiliary cut, and verify that cut cost plus offset equals the original energy. It also shows the boundary where this route refuses an input.

[Open the certificate desk](https://harsh23kashyap.github.io/cut-witness/).

This is an independent formula-based implementation of Vladimir Kolmogorov and Ramin Zabih, [*What Energy Functions Can Be Minimized via Graph Cuts?*, TPAMI 26(2), 147–159 (2004)](https://www.cs.cornell.edu/people/vnk/papers/KZ-PAMI-graph_cuts.pdf). The construction, variable flips and regrouping come from the paper; they are not new algorithms proposed here. No author implementation was acquired from the linked software page.

## Study

The prospectively fixed census contains all 25 unary tables over {−2,−1,0,1,2}, all 81 pairwise tables over {−1,0,1}, and all 6,561 ternary tables over {−1,0,1}. Of 6,667 tables, 2,301 are certified after the permitted flip search, with zero accepted assignment or minimum mismatches; 4,366 are explicitly refused by this route.

A separate 576-case authored cohort redistributes cancelling pair terms across four three-variable factors. All 576 fail an intentionally incomplete per-factor gate and pass the paper’s full regrouping construction. This does not improve on the correct source baseline or estimate prevalence in real models.

The independent checker enumerates 182,950 graph cuts and 27,150 assignment identities. The shipped browser math module separately reproduces all 27,150 accepted identities. See [the protocol](PROTOCOL.md), [findings](FINDINGS.md), and [first saved results](results/summary.json).

## Use it locally

Python 3.12+ and Node 24 were used for release checks. No Python dependencies are required.

```sh
python3 verify_release.py
python3 -m http.server 8000 --directory site
```

Open http://localhost:8000. Choose a case family, inspect assignments, compare the original and regrouped factors, read edge capacities, and export a JSON certificate. You can enter your own table within the explicit finite census domains; the application retrieves its exact saved certificate. It does not solve unrestricted new inputs. All cases remain available, including refusals.

`verify_release.py` verifies sealed files and archived original execution source, runs the independent checker and multi-transfer regression, checks the complete site projection and browser arithmetic, then executes the corrected runner in a temporary empty directory and compares every scientific result body. Original archives are never overwritten. Gzip containers may differ across Python platforms; fresh reproduction compares uncompressed scientific bodies, while the committed original archives retain their original hashes. Timing metadata is excluded from scientific equality.

## Preserved failure and correction

After the first census passed, a separate multi-transfer regression exposed shared mutable references in our intermediate diagnostic snapshots. The fix copies each snapshot. The 576 frozen factor examples each use one transfer and were unaffected; fresh corrected execution reproduced all four original scientific bodies exactly. [SOURCE_EXECUTION.json](SOURCE_EXECUTION.json) records the pre-execution commit and archived original code. The public failure log replaces only the local absolute checkout prefix with `<project>`; the original private log is retained. This is our implementation correction, not an upstream bug claim.

## Limits

These are small authored integer conformance tests, not a natural-image benchmark, clinical evaluation, quality gain, performance gain, or new graph-cut theorem. Refusal is not global unsolvability. The paper’s pairwise/three-variable sufficiency must not be generalized to arbitrary higher-order functions. The application’s auxiliary enumeration is feasible because the saved graphs are small. Manual spoken-screen-reader, operating-system reduced-motion, 200% browser zoom and external usability review remain unverified; responsive native checks are not substitutes for those audits.

The paper PDF is linked rather than redistributed. Code and authored examples are MIT licensed; credit for the graph construction remains with the source authors.
