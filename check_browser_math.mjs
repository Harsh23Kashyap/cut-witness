import fs from "node:fs";
import assert from "node:assert/strict";
import { assignmentCut } from "./site/math.mjs";
const data = JSON.parse(
  fs.readFileSync(new URL("./site/study.json", import.meta.url)),
);
let count = 0;
for (const [family, rows] of Object.entries(data)) {
  for (const row of rows) {
    const factor = family === "factors";
    const energies = factor ? row.original_energies : row.table;
    for (let i = 0; i < energies.length; i++) {
      const cut = assignmentCut(row, i, factor);
      if (cut) {
        assert.equal(cut.energy, energies[i], `${family}/${row.id}/${i}`);
        count++;
      } else {
        assert.equal(row.certificate.state, "refused_this_route");
      }
    }
    assert.throws(() => assignmentCut(row, -1, factor), RangeError);
    assert.throws(
      () => assignmentCut(row, energies.length, factor),
      RangeError,
    );
  }
}
assert.equal(count, 27150);
console.log(
  "PASS: 27,150 exact browser-module assignment identities and invalid-index guards.",
);
