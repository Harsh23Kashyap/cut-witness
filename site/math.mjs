export function assignmentCut(record, assignment, factor = false) {
  const graph = factor ? record.graph : record.certificate.graph;
  const n = factor ? 4 : record.arity;
  if (!Number.isInteger(assignment) || assignment < 0 || assignment >= 2 ** n)
    throw new RangeError("Assignment outside the table");
  if (!graph) return null;
  const original = Array.from(
    { length: n },
    (_, i) => (assignment >> (n - 1 - i)) & 1,
  );
  const flip = factor ? 0 : record.certificate.flip_mask;
  const variableLabels = original.map((v, i) => v ^ ((flip >> i) & 1));
  let best = Infinity,
    labels;
  for (let auxiliary = 0; auxiliary < 2 ** (graph.nodes - n); auxiliary++) {
    const candidate = variableLabels.concat(
      Array.from({ length: graph.nodes - n }, (_, i) => (auxiliary >> i) & 1),
    );
    const side = (i) => (i === -1 ? 0 : i === -2 ? 1 : candidate[i]);
    const cost = graph.edges.reduce(
      (sum, [u, v, c]) => sum + (side(u) === 0 && side(v) === 1 ? c : 0),
      0,
    );
    if (cost < best) {
      best = cost;
      labels = candidate;
    }
  }
  return {
    original,
    labels,
    flow: best,
    offset: graph.offset,
    energy: best + graph.offset,
  };
}
