# Cut certificates — first source-conformance census

This independently implements the selected paper’s graph constructions and known preprocessing. It does not claim a new graph-cut theorem, a defect in author software, lower minima than a correct exact algorithm, or better image segmentation.

## Complete table domain

All25unary tables in{-2,-1,0,1,2}^2 are regular and accepted. Among81pair tables in{-1,0,1}^4,50are regular in the original encoding and31more become regular after a recorded variable flip. All81are accepted with exact original-energy recovery.

Among6561ternary tables in{-1,0,1}^8,635are regular without flips,1560more are accepted after a recorded nonzero flip, and4366are refused by this finite flip-and-regularity route. A refusal is not a claim that no other optimizer can solve the energy. The original encoding need not be graph-representable when its inverted encoding is; the inverse label map is part of the certificate.

Across all6667table cases,2301are accepted and4366refused. Every accepted table preserves its complete original truth table after minimizing auxiliary cut labels, including signed constants; every decoded minimizer attains the independently enumerated original optimum. Variable flipping is already discussed by the source and is not our discovery.

## Factorization cohort

All576crafted four-variable factorizations preserve the same aggregate energy as their regular base. An incomplete per-factor regularity gate refuses all576, while the paper’s correct regrouping construction accepts and minimizes every one exactly. Each needs one transfer step. This demonstrates why an aggregate-aware interface matters; it is a reproduction of a source insight, not an advantage over the authors’ complete method or an estimate of natural model prevalence.

## Certificate validation

The separate checker enumerates the full cohort and every relevant small graph cut:182950brute cut evaluations and27150assignment-wise graph identities, including576factor cases and all576transfer records. It independently checks projection witnesses, minimal flip masks, offsets, cut costs, original minima and regrouping energy/progress. Correct source construction and the certificate route agree; the useful addition is inspectable provenance and a reusable review interface.

## Our trace bug and correction

After the first census passed, code inspection identified that intermediate factor-table snapshots shared mutable references. A separate two-transfer fixture failed independent replay, preserved inqa/trace-snapshot-first-attempt.log. Copying snapshots fixes that diagnostic artifact. The frozen576factor cases each use one transfer and were unaffected. Original executed source is archived underexecution-source/with hashes; the first result archives are preserved. Fresh corrected execution matches all four first scientific bodies exactly (archive payloads,manifest,summary). No outcome rerun overwrote the original.

## Remaining work and limits

The interactive certificate desk projects all 7,243 saved cases. It adds bounded exact-table lookup, assignment-wise auxiliary minimization, cut/offset inspection, factor comparison and JSON export. The actual shipped browser math module checks all 27,150 accepted assignment identities. Publication evidence is tracked separately from scientific results. This is a finite integer conformance and utility study, not author-code execution, a natural image experiment, a clinical validation or a performance improvement. Current faculty-role descriptions differ across official/personal pages; advising/recruiting availability is not established. No outreach sent.
