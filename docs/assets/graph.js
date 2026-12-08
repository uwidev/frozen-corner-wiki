// Link graph: force-directed layout on a plain canvas.
//
// No dependencies. The layout is settled synchronously before the first paint, then
// animated only while there is motion left, so an idle page does not burn a core.
//
// Coordinates: nodes live in "world" space (roughly 1 unit = 1 CSS px at zoom 1).
// A view transform {k, tx, ty} maps world to screen, which gives pan and zoom without
// touching the physics.

(function () {
  var canvas = document.getElementById("graph");
  if (!canvas) return;
  var ctx = canvas.getContext("2d");
  var base = document.body.dataset.base || "";

  var nodes = [];
  var edges = [];
  var hover = null;
  var drag = null;      // node being dragged
  var pan = null;       // {x, y} while panning empty space
  var downAt = null;
  var dragMoved = false;
  var raf = null;
  var cool = 0;
  var life = 0;
  var dpr = Math.min(window.devicePixelRatio || 1, 2);
  var view = { k: 1, tx: 0, ty: 0 };
  var userView = false;  // once zoomed/panned, stop auto-framing

  function css(name, fallback) {
    var v = getComputedStyle(document.documentElement).getPropertyValue(name).trim();
    return v || fallback;
  }

  function resize() {
    var r = canvas.getBoundingClientRect();
    canvas.width = Math.max(1, Math.round(r.width * dpr));
    canvas.height = Math.max(1, Math.round(r.height * dpr));
  }

  function viewport() {
    return { w: canvas.clientWidth || 900, h: canvas.clientHeight || 600 };
  }

  function toWorld(p) {
    return { x: (p.x - view.tx) / view.k, y: (p.y - view.ty) / view.k };
  }

  // ---- layout -----------------------------------------------------------

  function tick() {
    var v = viewport();
    // Springs set the visual density; fit() then frames whatever comes out, so the
    // rest length only decides how tight the blob is, not whether it fits.
    var n = Math.max(1, nodes.length);
    var unit = Math.min(v.w, v.h);
    var rest = Math.max(56, unit * 0.6 * Math.pow(7 / n, 0.35));
    var repel = 2600;
    var reach = rest * 3;

    for (var i = 0; i < nodes.length; i++) {
      var a = nodes[i];
      for (var j = i + 1; j < nodes.length; j++) {
        var b = nodes[j];
        var dx = b.x - a.x;
        var dy = b.y - a.y;
        var d2 = dx * dx + dy * dy;
        if (d2 > reach * reach) continue;
        if (d2 < 0.01) { dx = Math.random() - 0.5; dy = Math.random() - 0.5; d2 = 0.01; }
        var f = repel / d2;
        var d = Math.sqrt(d2);
        dx /= d; dy /= d;
        a.vx -= dx * f; a.vy -= dy * f;
        b.vx += dx * f; b.vy += dy * f;
      }
      // faint pull to the middle keeps disconnected islands from drifting away
      a.vx += (v.w / 2 - a.x) * 0.0006;
      a.vy += (v.h / 2 - a.y) * 0.0006;
    }

    for (var k = 0; k < edges.length; k++) {
      var e = edges[k];
      var ex = e.t.x - e.s.x;
      var ey = e.t.y - e.s.y;
      var len = Math.sqrt(ex * ex + ey * ey) || 0.01;
      var pull = (len - rest) * 0.012;
      ex /= len; ey /= len;
      e.s.vx += ex * pull * 6; e.s.vy += ey * pull * 6;
      e.t.vx -= ex * pull * 6; e.t.vy -= ey * pull * 6;
    }

    for (var m = 0; m < nodes.length; m++) {
      var node = nodes[m];
      node.vx *= 0.86; node.vy *= 0.86;
      // without a speed cap, crowded nodes get flung far away and one runaway
      // node stretches the bounding box until the whole graph zooms to a dot
      var speed = Math.hypot(node.vx, node.vy);
      if (speed > 6) { node.vx *= 6 / speed; node.vy *= 6 / speed; }
      if (node !== drag) { node.x += node.vx; node.y += node.vy; }
    }
  }

  // Auto-frame: derive the transform from the content bounding box on every draw.
  // Doing it here rather than baking it into node positions means the framing can
  // never be undone by another physics tick.
  function autoFrame() {
    if (userView || !nodes.length) return;
    var v = viewport();
    var minX = Infinity, maxX = -Infinity, minY = Infinity, maxY = -Infinity;
    for (var i = 0; i < nodes.length; i++) {
      var n = nodes[i];
      if (n.x < minX) minX = n.x;
      if (n.x > maxX) maxX = n.x;
      if (n.y < minY) minY = n.y;
      if (n.y > maxY) maxY = n.y;
    }
    var pad = 40;
    var spanX = Math.max(1, maxX - minX) + pad * 2;
    var spanY = Math.max(1, maxY - minY) + pad * 2;
    var k = Math.min(v.w / spanX, v.h / spanY);
    k = Math.max(0.02, Math.min(3, k));
    var cx = (minX + maxX) / 2, cy = (minY + maxY) / 2;
    view.k = k;
    view.tx = v.w / 2 - cx * k;
    view.ty = v.h / 2 - cy * k;
  }

  function energy() {
    var e = 0;
    for (var i = 0; i < nodes.length; i++) e += nodes[i].vx * nodes[i].vx + nodes[i].vy * nodes[i].vy;
    return e;
  }

  // ---- drawing ----------------------------------------------------------

  function draw() {
    var v = viewport();
    if (!v.w || !v.h) return;
    autoFrame();
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.clearRect(0, 0, v.w, v.h);
    ctx.setTransform(dpr * view.k, 0, 0, dpr * view.k, dpr * view.tx, dpr * view.ty);

    var line = css("--line", "#e0e0e0");
    var muted = css("--muted", "#888");
    var accent = css("--accent", "#5b6ee1");
    var fg = css("--fg", "#111");
    var panel = css("--panel", "#fff");
    var k = view.k;
    var labelAll = nodes.length <= 40 || k > 1.6;

    for (var i = 0; i < edges.length; i++) {
      var e = edges[i];
      var active = hover && (e.s === hover || e.t === hover);
      ctx.strokeStyle = active ? accent : line;
      ctx.globalAlpha = active ? 0.85 : 0.55;
      ctx.lineWidth = (active ? 1.4 : 1) / k;
      ctx.beginPath();
      ctx.moveTo(e.s.x, e.s.y);
      ctx.lineTo(e.t.x, e.t.y);
      ctx.stroke();
    }
    ctx.globalAlpha = 1;

    ctx.font = "500 " + 11 / k + "px ui-sans-serif, system-ui, sans-serif";
    ctx.textAlign = "center";
    ctx.textBaseline = "top";

    for (var j = 0; j < nodes.length; j++) {
      var n = nodes[j];
      var isHover = hover === n;
      var strong = n.deg > 2;
      ctx.beginPath();
      ctx.arc(n.x, n.y, n.r * (isHover ? 1.4 : 1), 0, Math.PI * 2);
      ctx.globalAlpha = isHover || strong ? 0.95 : 0.55;
      ctx.fillStyle = isHover || strong ? accent : muted;
      ctx.fill();

      if (labelAll || isHover) {
        var label = n.label.length > 26 ? n.label.slice(0, 25) + "…" : n.label;
        var w = ctx.measureText(label).width;
        var lx = n.x - w / 2;
        var ly = n.y + n.r * (isHover ? 1.4 : 1) + 5 / k;
        ctx.globalAlpha = 0.9;
        ctx.fillStyle = panel;
        ctx.fillRect(lx - 3 / k, ly - 2 / k, w + 6 / k, 15 / k);
        ctx.globalAlpha = 1;
        ctx.fillStyle = isHover ? accent : fg;
        ctx.fillText(label, lx + w / 2, ly);
      }
    }
    ctx.globalAlpha = 1;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  }

  // ---- loop -------------------------------------------------------------

  var MAX_FRAMES = 240; // hard stop: big graphs may never fully cool down

  function animate() {
    tick();
    draw();
    life++;
    if (!drag && (energy() < 0.4 || life > MAX_FRAMES)) {
      if (++cool > 20 || life > MAX_FRAMES) {
        // motion is over: stop burning frames (framing happens in draw())
        draw();
        raf = null;
        if (window.__graph) window.__graph.settled = true;
        return;
      }
    } else {
      cool = 0;
    }
    raf = requestAnimationFrame(animate);
  }

  function wake() {
    if (raf === null) {
      cool = 0; life = 0;
      if (window.__graph) window.__graph.settled = false;
      raf = requestAnimationFrame(animate);
    }
  }

  // ---- interaction ------------------------------------------------------

  function pos(e) {
    var r = canvas.getBoundingClientRect();
    return { x: e.clientX - r.left, y: e.clientY - r.top };
  }

  function pick(p) {
    for (var i = nodes.length - 1; i >= 0; i--) {
      var n = nodes[i];
      var dx = n.x - p.x, dy = n.y - p.y;
      var r = Math.max(10 / view.k, n.r + 5 / view.k);
      if (dx * dx + dy * dy <= r * r) return n;
    }
    return null;
  }

  canvas.addEventListener("wheel", function (e) {
    e.preventDefault();
    var p = pos(e);
    var wx = (p.x - view.tx) / view.k;
    var wy = (p.y - view.ty) / view.k;
    userView = true;
    var factor = Math.exp(-e.deltaY * 0.0015);
    var next = Math.min(4, Math.max(0.25, view.k * factor));
    view.k = next;
    view.tx = p.x - wx * next;
    view.ty = p.y - wy * next;
    draw();
  }, { passive: false });

  canvas.addEventListener("mousemove", function (e) {
    var p = pos(e);

    if (pan) {
      view.tx += p.x - pan.x;
      view.ty += p.y - pan.y;
      pan = p;
      draw();
      return;
    }

    if (drag) {
      if (downAt && Math.hypot(p.x - downAt.x, p.y - downAt.y) > 4) dragMoved = true;
      var w = toWorld(p);
      drag.x = w.x; drag.y = w.y; drag.vx = 0; drag.vy = 0;
      wake();
      return;
    }

    var h = pick(toWorld(p));
    if (h !== hover) { hover = h; canvas.style.cursor = h ? "pointer" : "grab"; draw(); }
  });

  canvas.addEventListener("mousedown", function (e) {
    var p = pos(e);
    var h = pick(toWorld(p));
    downAt = p; dragMoved = false;
    if (h) {
      drag = h; hover = h; drag.vx = 0; drag.vy = 0;
      canvas.style.cursor = "grabbing";
      wake();
    } else {
      pan = p;
      userView = true;
      canvas.style.cursor = "grabbing";
    }
  });

  window.addEventListener("mouseup", function (e) {
    var wasNode = drag;
    drag = null; pan = null; downAt = null;
    canvas.style.cursor = hover ? "pointer" : "grab";
    if (wasNode && !dragMoved && wasNode.url) { location.href = base + wasNode.url; return; }
    draw(); wake();
  });

  canvas.addEventListener("dblclick", function () { userView = false; draw(); wake(); });
  canvas.addEventListener("mouseleave", function () { hover = null; draw(); });

  window.addEventListener("resize", function () {
    resize();
    draw();
    wake();
  });

  // ---- boot -------------------------------------------------------------

  fetch(base + "graph.json")
    .then(function (r) { return r.json(); })
    .then(function (data) {
      var v = viewport();
      var count = Math.max(1, data.nodes.length);
      var radius = Math.min(v.w, v.h) * 0.3;

      nodes = data.nodes.map(function (n, i) {
        var angle = (i / count) * Math.PI * 2;
        return {
          id: n.id,
          label: n.title,
          url: n.url,
          deg: n.degree || 1,
          r: 3.4 + Math.min(n.degree || 1, 12) * 0.8,
          x: v.w / 2 + Math.cos(angle) * radius + (Math.random() - 0.5) * 24,
          y: v.h / 2 + Math.sin(angle) * radius + (Math.random() - 0.5) * 24,
          vx: 0,
          vy: 0,
        };
      });

      var byId = {};
      nodes.forEach(function (n) { byId[n.id] = n; });
      edges = data.edges
        .map(function (e) { return { s: byId[e[0]], t: byId[e[1]] }; })
        .filter(function (e) { return e.s && e.t; });

      for (var i = 0; i < 400; i++) tick();
      resize();
      draw();
      window.__graph = { nodes: nodes, edges: edges, view: view };
      wake();
    })
    .catch(function (err) {
      var wrap = canvas.parentNode;
      if (!wrap) return;
      var msg = document.createElement("div");
      msg.className = "graph-hint";
      msg.style.cssText = "left:50%;top:50%;transform:translate(-50%,-50%);bottom:auto";
      msg.textContent = "graph.json could not be loaded (" + err.message + ")";
      wrap.appendChild(msg);
    });
})();
