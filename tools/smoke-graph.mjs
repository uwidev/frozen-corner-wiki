// Smoke test for the link-graph layout, without a browser.
//
//   node tools/smoke-graph.mjs
//
// Runs site/assets/graph.js against a stubbed canvas and asserts that every node
// got finite coordinates (a NaN here paints an empty canvas with no other symptom)
// and that the layout actually spreads out instead of collapsing to a point.

import fs from "node:fs";
import vm from "node:vm";

const synthetic = process.argv.indexOf("--synthetic");
const synthN = synthetic > -1 ? Number(process.argv[synthetic + 1]) : 0;

const code = fs.readFileSync("site/assets/graph.js", "utf8");
const data = synthN
  ? {
      nodes: Array.from({ length: synthN }, (_, i) => ({
        id: "n" + i, title: "Page " + i, url: "n" + i + ".html", degree: 1 + (i % 4),
      })),
      edges: Array.from({ length: synthN * 2 }, (_, i) => [
        "n" + (i % synthN), "n" + ((i * 7 + 3) % synthN),
      ]).filter((e) => e[0] !== e[1]),
    }
  : JSON.parse(fs.readFileSync("site/graph.json", "utf8"));

const stats = {};
const noop = () => {};
const ctx = new Proxy(
  {},
  {
    get(_, k) {
      if (k === "measureText") return () => ({ width: 40 });
      if (k === "canvas") return canvas;
      if (typeof k === "string") return () => (stats[k] = (stats[k] || 0) + 1);
      return undefined;
    },
    set() {
      return true;
    },
  }
);

const listeners = {};
const canvas = {
  width: 0,
  height: 0,
  clientWidth: 900,
  clientHeight: 700,
  style: {},
  getContext: () => ctx,
  getBoundingClientRect: () => ({ width: 900, height: 700, left: 0, top: 0 }),
  addEventListener: (t, f) => ((listeners[t] ||= []).push(f), undefined),
};

const doc = {
  getElementById: (id) => (id === "graph" ? canvas : null),
  documentElement: { dataset: {} },
  body: { dataset: { base: "" } },
  addEventListener: noop,
};

let frames = 0;
const sandbox = {
  document: doc,
  window: {
    addEventListener: (t, f) => ((listeners[t] ||= []).push(f), undefined),
    devicePixelRatio: 1,
    matchMedia: () => ({ matches: false }),
  },
  getComputedStyle: () => ({ getPropertyValue: () => "#dddddd" }),
  fetch: () => Promise.resolve({ json: () => Promise.resolve(data) }),
  requestAnimationFrame: (fn) => (frames++ < 400 ? setTimeout(fn, 0) : 0),
  localStorage: { getItem: () => null, setItem: noop },
  location: { href: "" },
  Math,
  Set,
  Promise,
  setTimeout,
  console,
};
sandbox.window.document = doc;

vm.createContext(sandbox);
vm.runInContext(code, sandbox, { filename: "graph.js" });

// wait for the layout loop to declare itself settled, so assertions run on a
// quiescent frame rather than mid-flight
const deadline = Date.now() + 20000;
const waitSettled = (cb) => {
  const g = sandbox.window.__graph;
  if (g && g.settled) return cb();
  if (Date.now() > deadline) return cb();
  setTimeout(() => waitSettled(cb), 25);
};

waitSettled(() => {
  const g = sandbox.window.__graph;
  const fail = (msg) => {
    console.error("FAIL:", msg);
    process.exit(1);
  };
  if (!g) fail("graph data never loaded");
  if (!g.nodes.length) fail("no nodes");

  const bad = g.nodes.filter((n) => !Number.isFinite(n.x) || !Number.isFinite(n.y));
  if (bad.length) fail(`${bad.length}/${g.nodes.length} nodes have non-finite coordinates`);
  if (!stats.arc) fail("nothing was drawn");

  // node coordinates are world space; the view transform frames them for display
  const v = g.view;
  if (!v || !Number.isFinite(v.k) || v.k <= 0) fail("no usable view transform");
  const sx = g.nodes.map((n) => n.x * v.k + v.tx);
  const sy = g.nodes.map((n) => n.y * v.k + v.ty);
  const W = canvas.clientWidth, H = canvas.clientHeight;

  // 1px tolerance: a node sitting exactly on the frame edge can land at W + 1e-13
  const eps = 1;
  const escaped = g.nodes.filter((_, i) => sx[i] < -eps || sy[i] < -eps || sx[i] > W + eps || sy[i] > H + eps);
  if (escaped.length) fail(`${escaped.length} nodes render outside the canvas`);

  const spreadX = Math.max(...sx) - Math.min(...sx);
  const spreadY = Math.max(...sy) - Math.min(...sy);
  if (Math.max(spreadX, spreadY) < 100) fail(`layout collapsed (spread ${spreadX}x${spreadY})`);
  if (Math.min(spreadX / W, spreadY / H) < 0.35) fail("layout does not fill the viewport");

  console.log(
    `ok: ${g.nodes.length} nodes, ${g.edges.length} edges, ` +
      `framed ${Math.round(spreadX)}x${Math.round(spreadY)} in ${W}x${H}, ` +
      `drawing ${stats.arc} arcs`
  );
});
