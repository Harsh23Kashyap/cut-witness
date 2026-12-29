import { assignmentCut } from "./math.mjs";
("use strict");
const el = (id) => document.getElementById(id);
let data,
  cases = [],
  position = 0,
  selectedAssignment = 0;
function choose() {
  if (!data) return;
  const family = el("family").value;
  el("filter").disabled = family === "factors";
  cases = data[family].filter((r) => {
    if (family === "factors") return true;
    const c = r.certificate,
      f = el("filter").value;
    return (
      f === "all" ||
      (f === "direct" && c.state === "accepted" && !c.flip_mask) ||
      (f === "flipped" && c.state === "accepted" && c.flip_mask > 0) ||
      (f === "refused" && c.state !== "accepted")
    );
  });
  position = 0;
  render();
}
function render() {
  el("custom-status").textContent = "";
  const r = cases[position];
  if (!r) return;
  const factor = el("family").value === "factors";
  const c = factor ? null : r.certificate;
  const g = factor ? r.graph : c.graph;
  const energies = factor ? r.original_energies : r.table;
  const n = factor ? 4 : r.arity;
  el("number").max = cases.length;
  el("number").value = position + 1;
  el("previous").disabled = position === 0;
  el("next").disabled = position === cases.length - 1;
  el("status").textContent =
    `Case ${position + 1} of ${cases.length} · saved record ${r.id} · ${n} variables`;
  el("verdict").textContent = factor
    ? "Regrouped, then certified."
    : g
      ? c.flip_mask
        ? "Certified after changing variable labels."
        : "Certified directly."
      : "This route refuses the table.";
  el("explanation").textContent = factor
    ? "Pair terms move between factors without changing any full-assignment energy. This is the paper’s existing construction."
    : g
      ? "The cut cost plus its additive offset reproduces every original energy after decoding any flips."
      : "Every allowed flip has a violating pair projection. This is a boundary of this construction, not a general impossibility result.";
  selectedAssignment = Math.min(selectedAssignment, energies.length - 1);
  el("assignment-help").textContent = g
    ? "Select an assignment to inspect its exact cut. * marks every original minimum."
    : "Select an assignment to inspect its enumerated energy. No cut certificate is available. * marks every original minimum.";
  const min = Math.min(...energies),
    lo = Math.min(0, min),
    hi = Math.max(1, ...energies);
  el("bars").replaceChildren();
  energies.forEach((v, i) => {
    const row = document.createElement("div");
    row.className = "barrow" + (v === min ? " minimum" : "");
    const bits = i.toString(2).padStart(n, "0");
    const label = document.createElement("button");
    label.textContent = bits;
    label.setAttribute("aria-label", `Inspect assignment ${bits}`);
    label.setAttribute("aria-pressed", String(i === selectedAssignment));
    label.dataset.assignment = i;
    label.addEventListener("click", () => {
      selectedAssignment = i;
      render();
      el("bars").querySelector(`[data-assignment="${i}"]`).focus();
    });
    const track = document.createElement("div");
    track.className = "track";
    track.setAttribute("aria-hidden", "true");
    const bar = document.createElement("div");
    bar.className = "bar";
    bar.style.width = `${Math.max(1, (100 * (v - lo)) / (hi - lo))}%`;
    track.append(bar);
    const value = document.createElement("span");
    value.textContent = `${v}${v === min ? " *" : ""}`;
    row.append(label, track, value);
    el("bars").append(row);
  });
  const entries = g
    ? [
        ["Minimum energy", g.solution.energy],
        ["Cut flow", g.solution.flow],
        ["Additive offset", g.offset],
        ["Graph nodes", g.nodes],
        ["Positive-capacity edges", g.edges.length],
        [
          factor ? "Regrouping transfers" : "Flip mask (bit i = variable i)",
          factor ? r.regrouping.length : c.flip_mask,
        ],
      ]
    : [
        ["Original minimum (enumerated)", r.original_minimum],
        ["Flip attempts", c.attempted.length],
      ];
  el("ledger").replaceChildren();
  entries.forEach(([k, v]) => {
    const dt = document.createElement("dt"),
      dd = document.createElement("dd");
    dt.textContent = k;
    dd.textContent = v;
    el("ledger").append(dt, dd);
  });
  el("witness").textContent = g
    ? "* marks every minimum assignment. Bars show energy relative to the lowest value or zero; numbers are the exact energies."
    : `Selected assignment energy: ${energies[selectedAssignment]}. First failing projection: ${JSON.stringify(c.attempted[0].witness)}. * marks the enumerated minimum, not a cut certificate.`;
  el("factor-review").hidden = !factor;
  el("factor-tables").replaceChildren();
  if (factor)
    r.factors.forEach((term, i) => {
      const line = document.createElement("p");
      line.textContent = `Scope ${term.scope.join(",")}: [${term.table.join(", ")}] → [${r.regrouped_factors[i].table.join(", ")}]`;
      el("factor-tables").append(line);
    });
  drawGraph(g, assignmentCut(r, selectedAssignment, factor));
  el("record").textContent = JSON.stringify(r, null, 2);
  el("content").hidden = false;
  el("export").disabled = false;
}
async function load() {
  data = null; cases = [];
  el("content").hidden = true; el("export").disabled = true;
  el("status").textContent = "Loading saved certificates…";
  el("retry").hidden = true;
  try {
    const response = await fetch("study.json");
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    data = await response.json();
    if (
      !Array.isArray(data.tables) ||
      data.tables.length !== 6667 ||
      !Array.isArray(data.factors) ||
      data.factors.length !== 576
    )
      throw new Error("Unexpected study manifest");
    choose();
    // A fixed negative cubic term makes the auxiliary node visible on opening.
    const opening = data.tables.findIndex(
      (r) => r.arity === 3 && JSON.stringify(r.table) === "[0,0,0,0,0,0,0,-1]",
    );
    if (opening >= 0) {
      position = opening;
      render();
    }
  } catch (error) {
    el("status").textContent =
      `The saved certificates could not be loaded (${error.message}). Please retry.`;
    el("retry").hidden = false;
    el("content").hidden = true;
    el("export").disabled = true;
  }
}
el("family").addEventListener("change", choose);
el("filter").addEventListener("change", choose);
el("number").addEventListener("change", () => {
  const v = Number(el("number").value);
  if (!Number.isInteger(v) || v < 1 || v > cases.length) {
    el("status").textContent =
      `Enter a whole case number from 1 to ${cases.length}.`;
    el("content").hidden = true; el("export").disabled = true;
    return;
  }
  position = v - 1;
  render();
});
el("previous").addEventListener("click", () => {
  if (position > 0) {
    position--;
    render();
  }
});
el("next").addEventListener("click", () => {
  if (position < cases.length - 1) {
    position++;
    render();
  }
});
el("retry").addEventListener("click", load);
el("assignment-next").addEventListener("click", () => {
  const r = cases[position];
  if (!r) return;
  selectedAssignment =
    (selectedAssignment + 1) %
    (el("family").value === "factors" ? 16 : r.table.length);
  render();
});
el("theme").addEventListener("click", () => {
  const dark = document.body.classList.toggle("dark");
  el("theme").setAttribute("aria-pressed", String(dark));
});
el("export").addEventListener("click", () => {
  const receipt = {
    application: "Cut Witness",
    scope:
      "Saved authored integer study; not a new algorithm or image-quality evaluation",
    family: el("family").value,
    record: cases[position],
    selected_assignment: selectedAssignment,
    inspected_cut: assignmentCut(
      cases[position],
      selectedAssignment,
      el("family").value === "factors",
    ),
  };
  const url = URL.createObjectURL(
    new Blob([JSON.stringify(receipt, null, 2)], { type: "application/json" }),
  );
  const link = document.createElement("a");
  link.href = url;
  link.download = "cut-witness-certificate.json";
  link.click();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
});
load();

function drawGraph(g, cut) {
  const svg = el("graph"),
    ns = "http://www.w3.org/2000/svg";
  svg.replaceChildren();
  if (!g) {
    el("network").hidden = true;
    return;
  }
  el("network").hidden = false;
  const add = (tag, attrs, text) => {
    const e = document.createElementNS(ns, tag);
    Object.entries(attrs).forEach(([k, v]) => e.setAttribute(k, v));
    if (text !== undefined) e.textContent = text;
    svg.append(e);
    return e;
  };
  const narrow = window.matchMedia("(max-width:700px)").matches;
  svg.setAttribute("viewBox", narrow ? "0 0 360 620" : "0 0 650 400");
  const pos = new Map(
    narrow
      ? [
          [-1, [180, 40]],
          [-2, [180, 575]],
        ]
      : [
          [-1, [50, 200]],
          [-2, [600, 200]],
        ],
  );
  for (let i = 0; i < g.nodes; i++) {
    const auxiliary = i >= g.variables;
    const j = auxiliary ? i - g.variables : i;
    const count = auxiliary ? g.nodes - g.variables : g.variables;
    pos.set(
      i,
      narrow
        ? [auxiliary ? 275 : 85, 120 + ((j + 1) * 360) / (count + 1)]
        : [auxiliary ? 420 : 225, 40 + ((j + 1) * 320) / (count + 1)],
    );
  }
  const label = (i) =>
    i === -1
      ? "s"
      : i === -2
        ? "t"
        : i >= g.variables
          ? `u${i - g.variables}`
          : `x${i}`;
  const side = (i) => (i === -1 ? 0 : i === -2 ? 1 : cut.labels[i]);
  el("edges").replaceChildren();
  g.edges.forEach(([u, v, c], index) => {
    const a = pos.get(u),
      b = pos.get(v),
      dx = b[0] - a[0],
      dy = b[1] - a[1],
      len = Math.hypot(dx, dy);
    const x1 = a[0] + (22 * dx) / len,
      y1 = a[1] + (22 * dy) / len,
      x2 = b[0] - (22 * dx) / len,
      y2 = b[1] - (22 * dy) / len;
    const cut = side(u) === 0 && side(v) === 1;
    add("line", {
      x1,
      y1,
      x2,
      y2,
      stroke: cut ? "var(--cut)" : "var(--line)",
      "stroke-width": cut ? 3 : 1.5,
    });
    const ux = dx / len,
      uy = dy / len;
    add("path", {
      d: `M ${x2 - 9 * ux - 4 * uy} ${y2 - 9 * uy + 4 * ux} L ${x2} ${y2} L ${x2 - 9 * ux + 4 * uy} ${y2 - 9 * uy - 4 * ux}`,
      fill: "none",
      stroke: cut ? "var(--cut)" : "var(--line)",
      "stroke-width": 2,
    });
    const entry = document.createElement("li");
    entry.textContent = `${label(u)} → ${label(v)}: capacity ${c}${cut ? " · crosses this cut" : ""}`;
    el("edges").append(entry);
  });
  for (const [i, [x, y]] of pos) {
    add("circle", {
      cx: x,
      cy: y,
      r: 21,
      fill: side(i) ? "var(--paper)" : "var(--panel)",
      stroke: "var(--accent)",
      "stroke-width": 2,
    });
    add(
      "text",
      {
        x,
        y: y + 5,
        "text-anchor": "middle",
        fill: "var(--ink)",
        "font-size": 15,
      },
      label(i),
    );
    if (i >= 0)
      add(
        "text",
        {
          x,
          y: y + 39,
          "text-anchor": "middle",
          fill: "var(--muted)",
          "font-size": 13,
        },
        `side ${side(i)}`,
      );
  }
  el("graph-note").textContent =
    `${g.nodes} nonterminal nodes; selected original assignment ${cut.original.join("")} has cut cost ${cut.flow}. Add offset ${g.offset} to recover energy ${cut.energy}. Auxiliary labels are not original decision variables. See the full record for exact edges and augmentations.`;
}

window.addEventListener("resize", () => {
  const r = cases[position];
  if (r && !el("content").hidden) { const factor = el("family").value === "factors"; drawGraph(factor ? r.graph : r.certificate.graph, assignmentCut(r, selectedAssignment, factor)); }
});

el("inspect-custom").addEventListener("click", () => {
  if (!data) {
    el("custom-status").textContent = "Load the study first, then retry.";
    return;
  }
  const raw = el("custom")
    .value.trim()
    .split(/[\s,]+/);
  if (![2, 4, 8].includes(raw.length) || raw.some((x) => !/^-?\d+$/.test(x))) {
    el("custom-status").textContent =
      "Enter exactly 2, 4 or 8 integer values. Four-variable tables are outside this table census.";
    return;
  }
  const values = raw.map(Number),
    limit = values.length === 2 ? 2 : 1;
  if (values.some((x) => !Number.isSafeInteger(x) || Math.abs(x) > limit)) {
    el("custom-status").textContent =
      `This census supports integers from ${-limit} to ${limit} for this table length. No values were changed.`;
    return;
  }
  const key = JSON.stringify(values),
    found = data.tables.find((r) => JSON.stringify(r.table) === key);
  if (!found) {
    el("custom-status").textContent =
      "No matching saved table was found; no certificate is asserted.";
    return;
  }
  el("family").value = "tables";
  el("filter").value = "all";
  choose();
  position = cases.findIndex((r) => r.id === found.id);
  selectedAssignment = 0;
  render();
  el("custom-status").textContent =
    `Exact saved match: record ${found.id}. The certificate desk now shows your table.`;
});
