/* story.js -- the story "Still in Business", played on this map.

   The text, slides, organisations, glossary and country maps are in window.STORY_DATA
   (engine/story_data.json, written by story-src/build_story.py). This file draws them:
   the chapter list on the left, the slide on the right, the bar along the bottom, the
   chapter introduction in the middle, the shading and marks on the map, and reading aloud.

   The map's own layers are switched off while the story plays and put back when it closes.
   A slide can ask for one of them (the corridors, or the records from named sources).
   Without MapLibre (as in the smoke test) the boxes still work and nothing is drawn. */
(function () {
"use strict";
var S = window.STORY_DATA; if (!S || typeof document === "undefined") return;
var FLOWS = S.flows, PARTS = S.parts, PLAYERS = S.players, GLOSS = S.gloss, SER = S.series;
var PBY = {}; PLAYERS.forEach(function (p) { PBY[p.k] = p; });
var TYPE = {}; S.types.forEach(function (t, i) { TYPE[t[0]] = { k: t[0], label: t[1], d: t[2], i: i }; });
var FBY = {}; FLOWS.forEach(function (f, i) { f.i = i; FBY[f.id] = f; });
function esc(t) { return String(t == null ? "" : t).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;"); }
function host(u) { try { return new URL(u).hostname.replace(/^www\./, ""); } catch (e) { return u; } }
function strip(h) { var d = document.createElement("div"); d.innerHTML = String(h || "").replace(/<br\s*\/?>/g, " "); return d.textContent.replace(/\s+/g, " ").trim(); }
function $(id) { return document.getElementById(id); }
function paras(h) { return "<p>" + String(h || "").split(/<br\s*\/?>\s*<br\s*\/?>/).join("</p><p>") + "</p>"; }
function M() { return window.__ml || null; }

/* ---------------------------------------------------------------- state */
var ST = { on: false, fi: 0, si: -1, playing: false, timer: null, speed: 1, panelShut: false };
var ORG_ON = false, ORG_TOP_ONLY = false;
var ART = { data: null, add: null, pins: [], arcs: [], hl: [], cells: null };
var CELLS = {};
var READY = false, MARKS = [], POP = null, SAVED = null;

/* ---------------------------------------------------------------- colours, from the basemap's palette */
function pal() { var k = "atlas"; try { k = (window.__BM && window.__BM.current()) || "atlas"; } catch (e) {} var P = (window.SS_PAL || {})[k]; return P || { r: ["#2c4a2a", "#3f6338", "#5c7d4c", "#7e9a6a", "#a2b694"], b: ["#4f7a4a", "#2f5d3a", "#1f3a2a", "#7c9a5e", "#3f7262"], ln: "#24361f", light: true }; }
function seqCols() { var r = pal().r; return [r[4], r[3], r[2], r[0]]; }               /* lowest to highest: the strongest colour means most */
function typeCol(k) { var b = pal().b, t = TYPE[k]; return b[(t ? t.i : 0) % b.length]; }
function inkCol() { return "#f3f1ea"; }                                        /* marks are light with a dark edge, so they read on every ground */
var EDGE = "#0d130f";
function binOf(s, v) { if (s.cat) return 2; var b = s.breaks, i = 0; while (i < b.length && v >= b[i]) i++; return Math.min(3, i); }
function fmtv(s, v) { return s.cat ? (s.cats[v ? 1 : 0] || "") : (s.fmt === "d1" ? (+v).toFixed(1) : String(v)); }
function legendHtml(s) {
  var cols = seqCols(), out = [];
  if (s.cat) out.push('<span><i style="background:' + cols[2] + '"></i>' + esc(s.cats[1]) + "</span>");
  else { var b = s.breaks; for (var i = 0; i <= b.length; i++) out.push('<span><i style="background:' + cols[Math.min(3, i)] + '"></i>' + (i === 0 ? "under " + b[0] : i === b.length ? b[i - 1] + " or more" : b[i - 1] + " to " + b[i]) + "</span>"); }
  out.push('<span><i style="background:transparent;border:1px solid rgba(220,220,205,.5)"></i>' + esc(s.none || "No figure published") + "</span>");
  return '<div class="st-leg">' + out.join("") + "</div>";
}

/* ---------------------------------------------------------------- the story's own layers on the map */
function FC(f) { return { type: "FeatureCollection", features: f || [] }; }
function pt(lng, lat, p) { return { type: "Feature", geometry: { type: "Point", coordinates: [lng, lat] }, properties: p || {} }; }
var IDS_TOP = ["st-cty-case", "st-cty-line", "st-cells", "st-arcs-case", "st-arcs", "st-orgs", "st-hl-case", "st-hl"];
function countryFeatures() {
  var out = [], gl = window.geojsonLayer;
  if (!gl || !gl.eachLayer) return out;
  gl.eachLayer(function (l) { var f = l.feature; if (!f || !f.geometry) return; var iso = ""; try { iso = NUM2A3[f.id] || ""; } catch (e) {} if (iso) out.push({ type: "Feature", properties: { iso: iso, n: (f.properties && f.properties.name) || iso }, geometry: f.geometry }); });
  return out;
}
function setup() {
  var m = M(); if (READY || !m || !m.getStyle || !m.getStyle()) return false;
  var feats = countryFeatures(); if (!feats.length) return false;
  try {
    m.addSource("st-cty", { type: "geojson", data: FC(feats), tolerance: 0.3 });
    ["st-cells", "st-arcs", "st-orgs", "st-hl"].forEach(function (id) { m.addSource(id, { type: "geojson", data: FC() }); });
    m.addLayer({ id: "st-cty-fill", type: "fill", source: "st-cty", layout: { visibility: "none" }, paint: { "fill-color": "rgba(0,0,0,0)", "fill-opacity": 0.8, "fill-outline-color": "rgba(243,241,234,0.7)" } });
    m.addLayer({ id: "st-cty-case", type: "line", source: "st-cty", filter: ["==", ["get", "iso"], "-"], layout: { "line-join": "round" }, paint: { "line-color": EDGE, "line-width": 3.6, "line-opacity": 0.45 } });
    m.addLayer({ id: "st-cty-line", type: "line", source: "st-cty", filter: ["==", ["get", "iso"], "-"], layout: { "line-join": "round" }, paint: { "line-color": "#f3f1ea", "line-width": 1.5, "line-opacity": 0.95 } });
    m.addLayer({ id: "st-cells", type: "circle", source: "st-cells", paint: { "circle-radius": 2.4, "circle-color": inkCol(), "circle-opacity": 0.9, "circle-stroke-color": EDGE, "circle-stroke-width": 0.8, "circle-stroke-opacity": 0.8 } });
    m.addLayer({ id: "st-arcs-case", type: "line", source: "st-arcs", layout: { "line-cap": "round" }, paint: { "line-color": EDGE, "line-width": 4.6, "line-opacity": 0.5 } });
    m.addLayer({ id: "st-arcs", type: "line", source: "st-arcs", layout: { "line-cap": "round" }, paint: { "line-color": inkCol(), "line-width": 2, "line-dasharray": [2, 1.6], "line-opacity": 0.95 } });
    m.addLayer({ id: "st-orgs", type: "circle", source: "st-orgs", paint: { "circle-radius": ["case", ["==", ["get", "top"], 1], 6.5, 5], "circle-color": ["get", "col"], "circle-stroke-color": "#f3f1ea", "circle-stroke-width": 1.6, "circle-opacity": 0.98 } });
    m.addLayer({ id: "st-hl-case", type: "circle", source: "st-hl", paint: { "circle-radius": 11, "circle-color": "rgba(0,0,0,0)", "circle-stroke-color": EDGE, "circle-stroke-width": 4.4, "circle-stroke-opacity": 0.5 } });
    m.addLayer({ id: "st-hl", type: "circle", source: "st-hl", paint: { "circle-radius": 11, "circle-color": "rgba(0,0,0,0)", "circle-stroke-color": inkCol(), "circle-stroke-width": 1.8, "circle-stroke-opacity": 0.95 } });
  } catch (e) { console.warn("[story] layers", e); return false; }
  READY = true;
  var lm = window.__lmap;                                   /* keep the story's layers in place whenever the map re-stacks its own */
  if (lm && lm._reorder && !lm._stWrapped) { var o = lm._reorder; lm._reorder = function () { var r = o.apply(this, arguments); raise(); return r; }; lm._stWrapped = true; }
  (window.__bmListeners = window.__bmListeners || []).push(function () { setTimeout(function () { recolour(); }, 60); });
  raise(); repaint();
  return true;
}
function raise() {
  var m = M(); if (!READY || !m) return;
  try {
    var ls = m.getStyle().layers, im = -1, it = -1;
    for (var i = 0; i < ls.length; i++) { if (ls[i].id === "anchor-mid") im = i; if (ls[i].id === "anchor-top") it = i; }
    var afterMid = null; for (var j = im + 1; j < ls.length; j++) { if (ls[j].id !== "st-cty-fill") { afterMid = ls[j].id; break; } }
    if (im >= 0 && afterMid) m.moveLayer("st-cty-fill", afterMid);
    var afterTop = null; for (var k = it + 1; k < ls.length; k++) { if (IDS_TOP.indexOf(ls[k].id) < 0) { afterTop = ls[k].id; break; } }
    IDS_TOP.forEach(function (id) { if (it >= 0 && afterTop) m.moveLayer(id, afterTop); else m.moveLayer(id); });
  } catch (e) {}
}
function recolour() {
  var m = M(); if (!READY || !m) return;
  repaint();
}
function paintCountries() {
  var m = M(); if (!READY || !m) return;
  var ex = ["match", ["get", "iso"]], n = 0, cols = seqCols();
  if (ST.on && ART.data) { var s = SER[ART.data]; Object.keys(s.v).forEach(function (iso) { ex.push(iso, cols[binOf(s, s.v[iso][0])]); n++; }); }
  else if (ST.on && ART.add) { var c = "#efe9d6"; Object.keys(ART.add).forEach(function (iso) { ex.push(iso, c); n++; }); }   /* a pale wash: the map's own dots keep their colours on top of it */
  try {
    /* countries a slide picks out get a light outline with a dark edge; a full country map does not need one */
    var pick = (ST.on && !ART.data && ART.add) ? ["in", ["get", "iso"], ["literal", Object.keys(ART.add)]] : ["==", ["get", "iso"], "-"];
    m.setFilter("st-cty-case", pick); m.setFilter("st-cty-line", pick);
    if (!n) { m.setLayoutProperty("st-cty-fill", "visibility", "none"); return; }
    ex.push("rgba(0,0,0,0)");
    m.setPaintProperty("st-cty-fill", "fill-color", ex);
    m.setPaintProperty("st-cty-fill", "fill-opacity", ART.data ? 0.9 : 0.46);
    m.setLayoutProperty("st-cty-fill", "visibility", "visible");
  } catch (e) { console.warn("[story] shading", e); }
}
function arcCoords(a) {                                    /* a great-circle line between two points, kept in one piece */
  var r = Math.PI / 180, la1 = a[0][1] * r, lo1 = a[0][0] * r, la2 = a[1][1] * r, lo2 = a[1][0] * r;
  var d = 2 * Math.asin(Math.sqrt(Math.pow(Math.sin((la2 - la1) / 2), 2) + Math.cos(la1) * Math.cos(la2) * Math.pow(Math.sin((lo2 - lo1) / 2), 2)));
  if (!d) return [a[0], a[1]];
  var out = [], prev = null;
  for (var i = 0; i <= 48; i++) { var f = i / 48, A = Math.sin((1 - f) * d) / Math.sin(d), B = Math.sin(f * d) / Math.sin(d);
    var x = A * Math.cos(la1) * Math.cos(lo1) + B * Math.cos(la2) * Math.cos(lo2), y = A * Math.cos(la1) * Math.sin(lo1) + B * Math.cos(la2) * Math.sin(lo2), z = A * Math.sin(la1) + B * Math.sin(la2);
    var lng = Math.atan2(y, x) / r, lat = Math.atan2(z, Math.sqrt(x * x + y * y)) / r;
    if (prev != null) { while (lng - prev > 180) lng -= 360; while (lng - prev < -180) lng += 360; }
    prev = lng; out.push([lng, lat]); }
  return out;
}
function repaint() {
  var m = M(); if (!READY || !m) return;
  var orgs = [];
  if (!ST.on && ORG_ON) PLAYERS.forEach(function (p) { if (ORG_TOP_ONLY && !p.top) return; orgs.push(pt(p.lng, p.lat, { k: p.k, col: typeCol(p.t), top: p.top ? 1 : 0 })); });
  if (ST.on) ART.hl.forEach(function (k) { var p = PBY[k]; if (p) orgs.push(pt(p.lng, p.lat, { k: p.k, col: typeCol(p.t), top: p.top ? 1 : 0 })); });
  try {
    m.getSource("st-orgs").setData(FC(orgs));
    m.getSource("st-hl").setData(FC(ST.on ? ART.hl.map(function (k) { var p = PBY[k]; return p ? pt(p.lng, p.lat) : null; }).filter(Boolean) : []));
    m.getSource("st-cells").setData(FC(ST.on && ART.cells ? ART.cells.map(function (c) { return pt(c[0], c[1]); }) : []));
    m.getSource("st-arcs").setData(FC(ST.on ? ART.arcs.map(function (a) { return { type: "Feature", properties: {}, geometry: { type: "LineString", coordinates: arcCoords(a) } }; }) : []));
  } catch (e) {}
  MARKS.forEach(function (x) { try { x.remove(); } catch (e) {} }); MARKS = [];
  if (ST.on && window.maplibregl) ART.pins.forEach(function (p) {
    var el = document.createElement("div"); el.className = "st-pin"; el.innerHTML = "<i></i><span>" + esc(p[2]) + "</span>";
    try { MARKS.push(new window.maplibregl.Marker({ element: el, anchor: "top", offset: [0, -6] }).setLngLat([p[0], p[1]]).addTo(m)); } catch (e) {}
  });
  paintCountries();
}

/* ---------------------------------------------------------------- the map's own layers: off for the story, back afterwards */
function chk(id) { var e = $(id); return e ? e.checked : null; }
function setChk(id, v) { var e = $(id); if (!e || e.checked === v) return; e.checked = v; e.dispatchEvent(new Event("change", { bubbles: true })); }
function saveMap() {
  if (SAVED) return;
  SAVED = { proj: chk("projChk"), fac: chk("facToggle"), route: chk("routeChk"), prev: !!window.prevOn, src: null };
  try { if (window.__pjSrc) SAVED.src = window.__pjSrc.get(); } catch (e) {}
  setChk("facToggle", false); setChk("projChk", false); setChk("routeChk", false);
  try { if (window.prevOn && window.togglePrevalence) window.togglePrevalence(false); } catch (e) {}
  try { if (window.cnHide) window.cnHide(); } catch (e) {}
  try { if (window.hideInfoPanel) window.hideInfoPanel(); } catch (e) {}
}
function restoreMap() {
  if (!SAVED) return; var s = SAVED; SAVED = null;
  try { if (window.__pjSrc && s.src) window.__pjSrc.set(s.src); } catch (e) {}
  setChk("projChk", !!s.proj); setChk("facToggle", !!s.fac); setChk("routeChk", !!s.route);
  try { if (s.prev && window.togglePrevalence) window.togglePrevalence(true); } catch (e) {}
  try { if (window.cnRestore) window.cnRestore(); } catch (e) {}
}
function applyLay(lay) {
  lay = lay || {};
  var sites = lay.sites || null;
  try {
    if (sites && window.__pjSrc) { window.__pjSrc.set(sites === "all" ? window.__pjSrc.all() : sites); setChk("projChk", true); }
    else setChk("projChk", false);
  } catch (e) {}
  setChk("routeChk", !!lay.routes);
}

/* A slide can show a whole point dataset the map carries as a file, such as the squares of ocean in vessels.json. */
function loadCells(name, cb) {
  if (CELLS[name]) return cb(CELLS[name]);
  var take = function (j) { CELLS[name] = ((j && j.projects) || []).filter(function (p) { return typeof p.lat === "number" && typeof p.lng === "number"; }).map(function (p) { return [p.lng, p.lat]; }); cb(CELLS[name]); };
  var emb = function () { return (window.__BUNDLED && window.__BUNDLED[name + ".json"]) || null; };
  try { fetch(name + ".json").then(function (r) { return r.ok ? r.json() : null; }).then(function (j) { take(j || emb()); }).catch(function () { take(emb()); }); } catch (e) { take(emb()); }
}

/* ---------------------------------------------------------------- the camera */
function setProj(k) { var b = document.querySelector('[data-proj="' + k + '"]'); if (b) { try { b.click(); return; } catch (e) {} } try { M().setProjection({ type: k }); } catch (e) {} }
function isGlobe() { try { var p = M().getProjection(); return !p || p.type === "globe" || p.name === "globe"; } catch (e) { return true; } }
function pad() {
  var w = window.innerWidth, h = window.innerHeight;
  if (w < 900) return { left: 16, right: 16, top: 90, bottom: Math.round(h * 0.4) + 130 };
  var pw = ($("stPanel") && $("stPanel").classList.contains("on")) ? $("stPanel").getBoundingClientRect().width + 28 : 24;
  return { left: 330, right: pw, top: 84, bottom: 96 };
}
function worldZoom(p) {
  var c = M().getContainer(), H = c.clientHeight - p.top - p.bottom, W = c.clientWidth - p.left - p.right;
  if (isGlobe()) return Math.log2(Math.max(0.5, Math.min(H, W) * 0.92 * Math.PI / 512));
  return Math.log2(Math.max(0.5, W / 512 * 0.98));
}
function camera(st) {
  var m = M(); if (!m) return;
  var p = pad(), wz = worldZoom(p), c = (!isGlobe() && st.z < 1.45) ? [12, 22] : st.ll, z = st.z < 1.7 ? wz + (st.z - 1.2) : Math.max(wz, st.z + Math.log2(Math.min(1, Math.max(0.45, (m.getContainer().clientWidth - p.left - p.right) / 760))));
  try { m.easeTo({ center: c, zoom: z, padding: p, duration: 1400 }); } catch (e) {}
}

/* ---------------------------------------------------------------- glossary: a dotted underline, explained on hover */
var GKEYS = Object.keys(GLOSS).sort(function (a, b) { return b.length - a.length; });
function glossify(root) {
  if (!root || !document.createTreeWalker) return;
  var used = {}, walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, null), nodes = [], n;
  while ((n = walker.nextNode())) { if (n.parentNode && n.parentNode.closest && !n.parentNode.closest("a,.gl,h2,h3,h4,button,.st-chip,.st-src,.st-meta,.st-in-rd")) nodes.push(n); }
  nodes.forEach(function (tn) {
    var txt = tn.nodeValue, hit = null;
    for (var i = 0; i < GKEYS.length && !hit; i++) {
      var k = GKEYS[i]; if (used[k.toLowerCase()]) continue;
      var m = new RegExp("(^|[^A-Za-z])(" + k.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + ")(?![A-Za-z])").exec(txt);
      if (m) hit = { k: k, at: m.index + m[1].length, len: m[2].length };
    }
    if (!hit) return;
    used[hit.k.toLowerCase()] = 1;
    var span = document.createElement("span"); span.className = "gl"; span.setAttribute("data-g", hit.k); span.textContent = txt.substr(hit.at, hit.len);
    var after = tn.splitText(hit.at); after.nodeValue = after.nodeValue.slice(hit.len);
    tn.parentNode.insertBefore(span, after);
  });
}
function placeTip(tip, x, y, below) {
  tip.style.display = "block";
  tip.style.left = Math.max(8, Math.min(x, window.innerWidth - tip.offsetWidth - 8)) + "px";
  tip.style.top = (y > tip.offsetHeight + 14 ? y - tip.offsetHeight - 8 : below + 8) + "px";
}

/* ---------------------------------------------------------------- playing the story */
function words(h) { return strip(h).split(" ").length; }
function stepMs(txt) { return Math.max(9000, words(txt) / 3.2 * 1000) / ST.speed; }
function clearTimer() { if (ST.timer) { clearTimeout(ST.timer); ST.timer = null; } }
function schedule(txt) { clearTimer(); if (!ST.playing || RD.on) return; ST.timer = setTimeout(next, stepMs(txt)); }   /* with the voice on, the voice moves the story on */
/* Figures counted from this map's own records are written [[key|value when built]] in the text. Each time the story
   opens or a slide is shown they are counted again from the records the page has loaded, so they follow the data
   as it is refreshed. Until every file has loaded, or without the page's hook, the value from the build is shown. */
function liveStats() {
  try {
    var st = window.__pjSrc && window.__pjSrc.stats && window.__pjSrc.stats(); if (!st || !st.g) return null;
    var g = st.g, o = {};
    if (g.ipis) { o.ipis = g.ipis; o.ipis_child = st.ipisChild; o.ipis_forced = st.ipisForced; o.ipis_child_pct = Math.round(100 * st.ipisChild / g.ipis); }
    if (g.ipis && g.kilns && g.listasuja && g.ejatlas) o.exact_round = Math.round((g.ipis + g.kilns + g.listasuja + g.ejatlas) / 100) * 100;
    return o;
  } catch (e) { return null; }
}
function liveFill() {
  var st = liveStats();
  function one(o, k) {
    if (typeof o[k] !== "string") return;
    o._tpl = o._tpl || {}; if (o._tpl[k] == null) o._tpl[k] = o[k];
    if (o._tpl[k].indexOf("[[") < 0) return;
    o[k] = o._tpl[k].replace(/\[\[(\w+)\|([^\]]*)\]\]/g, function (m, key, built) { return (st && st[key] != null) ? Number(st[key]).toLocaleString("en-US") : built; });
  }
  FLOWS.forEach(function (f) { ["sum", "kick", "rec"].forEach(function (k) { one(f, k); }); f.steps.forEach(function (s) { ["t", "m", "cap"].forEach(function (k) { one(s, k); }); }); });
}
function startStory(fi) {
  closePop(); closeReader();
  if (!READY) setup();
  liveFill();
  document.querySelectorAll(".uibox.open").forEach(function (x) { var c = x.querySelector(".uib-h > button"); if (c) { try { c.click(); return; } catch (e) {} } x.classList.remove("open"); });
  try { if (window.__lmap && window.__lmap.closePopup) window.__lmap.closePopup(); } catch (e) {}
  ST.on = true; document.body.classList.add("story");
  var b = $("playStory"); if (b) b.querySelector(".ps-l").textContent = "Close the story";
  saveMap();
  /* the story plays on the flat map, so that a slide about the whole world shows the whole world */
  var m0 = M(); ST.wasGlobe = !!m0 && isGlobe(); if (ST.wasGlobe) setProj("mercator");
  if (m0) { try { ST.minZ = m0.getMinZoom(); m0.setMinZoom(0); } catch (e) {} }
  ST.playing = true; ST.panelShut = false; updPlay();
  buildChapters();
  goChapter(fi || 0);
}
function exitStory() {
  clearTimer(); rdStop(); ST.on = false; ST.playing = false; closePop();
  document.body.classList.remove("story");
  var b = $("playStory"); if (b) b.querySelector(".ps-l").textContent = "Play the story";
  $("stIntro").classList.remove("open"); $("stPanel").classList.remove("on"); $("stTab").classList.remove("on");
  ART = { data: null, add: null, pins: [], arcs: [], hl: [], cells: null };
  repaint(); restoreMap();
  if (ST.wasGlobe) { setProj("globe"); ST.wasGlobe = false; }
  var m = M(); if (m && ST.minZ != null) { try { m.setMinZoom(ST.minZ); } catch (e) {} }
  if (m) { try { m.easeTo({ center: [10, 25], zoom: Math.max(0.6, worldZoom({ left: 330, right: 290, top: 84, bottom: 30 })), padding: { left: 0, right: 0, top: 0, bottom: 0 }, duration: 1200 }); } catch (e) {} }
  try { if (window.__uiPlace) window.__uiPlace(); } catch (e) {}
}
function progHtml() { return FLOWS.map(function (g, i) { return '<i class="' + (i < ST.fi ? "done" : i === ST.fi ? "now" : "") + '" data-fi="' + i + '" title="Chapter ' + (i + 1) + ": " + esc(g.title) + '"></i>'; }).join(""); }
function goChapter(fi) {
  ST.fi = fi; ST.si = -1; ST.panelShut = false; closePop();
  var f = FLOWS[fi], prev = FLOWS[fi - 1];
  ART = { data: null, add: null, pins: [], arcs: [], hl: [], cells: null };
  applyLay(null); repaint();
  $("stPanel").classList.remove("on"); $("stTab").classList.remove("on");     /* during an introduction only the middle box shows */
  var m = M(); if (m) { try { var p = pad(); m.easeTo({ center: [12, 22], zoom: worldZoom(p), padding: p, duration: 1400 }); } catch (e) {} }
  $("stIntro").innerHTML =
    (prev && prev.rec ? '<div class="st-in-rec"><b>Recap.</b> ' + esc(prev.rec) + "</div>" : "") +
    '<div class="st-in-part">Part ' + (f.part + 1) + " &middot; " + esc(PARTS[f.part].t) + "</div>" +
    '<div class="st-in-n">Chapter ' + (fi + 1) + " of " + FLOWS.length + "</div><h2>" + esc(f.title) + '</h2><div class="st-imp">' + esc(f.kick) + "</div>" +
    '<div class="st-in-sum">' + paras(f.sum) + "</div>" +
    ((f.src && f.src.length) ? '<div class="st-in-rd"><b>Further reading:</b> ' + f.src.map(function (x) { return '<a href="' + esc(x.u) + '" target="_blank" rel="noopener">' + esc(x.t) + "</a>"; }).join("; ") + "</div>" : "") +
    '<div class="st-in-go"><button type="button" data-st="begin">Begin the chapter &rarr;</button></div>';
  glossify($("stIntro"));
  $("stIntro").classList.add("open"); $("stIntro").scrollTop = 0;
  $("stProg").innerHTML = progHtml();
  $("stPos").textContent = "Part " + (f.part + 1) + " \u00b7 Chapter " + (fi + 1) + " of " + FLOWS.length + " \u00b7 Introduction";
  markChapters();
  if (RD.on) rdSpeakCurrent(); else schedule(f.sum + " " + f.kick);
}
function goStep(si) {
  var f = FLOWS[ST.fi], st = f.steps[si]; if (!st) return;
  ST.si = si; $("stIntro").classList.remove("open"); closePop();
  var add = null; if (st.add.length) { add = {}; st.add.forEach(function (i) { add[i] = 1; }); }
  liveFill();
  ART = { data: st.data, add: add, pins: st.pins, arcs: st.arcs, hl: st.pl, cells: null };
  applyLay(st.lay);
  if (st.lay && st.lay.cells) { var fi0 = ST.fi; loadCells(st.lay.cells, function (c) { if (ST.on && ST.fi === fi0 && ST.si === si) { ART.cells = c; repaint(); } }); }
  renderPanel();
  repaint(); camera(st);
  markChapters();
  if (RD.on) rdSpeakCurrent(); else schedule(st.t);
}
function next() {
  var f = FLOWS[ST.fi];
  if (ST.si < f.steps.length - 1) return goStep(ST.si + 1);
  if (ST.fi < FLOWS.length - 1) return goChapter(ST.fi + 1);
  ST.playing = false; updPlay(); clearTimer();
}
function prev() {
  if (ST.si > 0) return goStep(ST.si - 1);
  if (ST.si === 0) return goChapter(ST.fi);
  if (ST.fi > 0) { goChapter(ST.fi - 1); goStep(FLOWS[ST.fi].steps.length - 1); }
}
function updPlay() { var b = $("stPlay"); if (b) { b.innerHTML = ST.playing ? "&#10074;&#10074;" : "&#9654;"; b.title = ST.playing ? "Pause" : "Play"; } }
function togglePlay() {
  ST.playing = !ST.playing; updPlay();
  if (ST.playing) { var f = FLOWS[ST.fi]; if (RD.on) rdSpeakCurrent(); else schedule(ST.si < 0 ? f.sum : f.steps[ST.si].t); }
  else { clearTimer(); if (RD.on) rdStop(); }
}

/* ---------------------------------------------------------------- the slide and the chapter list */
function srcHtml(list) { return '<div class="st-src">' + (list.length > 1 ? "Sources: " : "Source: ") + list.map(function (x) { return '<a href="' + esc(x.u) + '" target="_blank" rel="noopener" title="' + esc(host(x.u)) + '">' + esc(x.t) + "</a>"; }).join("; ") + "</div>"; }
function renderPanel() {
  var f = FLOWS[ST.fi], st = f.steps[ST.si]; if (!st) return;
  var ser = st.data ? SER[st.data] : null;
  var orgHtml = st.pl.length ? '<div class="st-mh">Ringed on the map</div><div class="st-chips">' + st.pl.map(function (k) { var p = PBY[k]; return p ? '<a href="#" class="st-chip" data-org="' + k + '">' + esc(p.n) + "</a>" : ""; }).join("") + "</div>" : "";
  $("stPBody").innerHTML =
    '<div class="st-meta">Chapter ' + (ST.fi + 1) + " of " + FLOWS.length + " &middot; Slide " + (ST.si + 1) + " of " + f.steps.length + " &middot; " + esc(st.y) + " &middot; " + esc(st.p) + "</div>" +
    "<h2>" + esc(st.cap) + '</h2><div class="st-text">' + paras(st.t) + "</div>" +
    (ser ? '<div class="st-legh">' + esc(ser.label) + "</div>" + legendHtml(ser) : "") +
    '<div class="st-note"><b>On the map.</b> ' + esc(st.m || "") + "</div>" + orgHtml + srcHtml(st.src);
  glossify($("stPBody")); $("stPBody").scrollTop = 0;
  $("stPanel").classList.toggle("on", !ST.panelShut); $("stTab").classList.toggle("on", ST.panelShut);
  $("stProg").innerHTML = progHtml();
  $("stPos").textContent = "Part " + (f.part + 1) + " \u00b7 Chapter " + (ST.fi + 1) + " of " + FLOWS.length + " \u00b7 Slide " + (ST.si + 1) + " of " + f.steps.length;
}
function buildChapters() {
  var h = "", last = -1;
  FLOWS.forEach(function (f, i) {
    if (f.part !== last) { last = f.part; h += '<div class="st-ch-part">Part ' + (f.part + 1) + " &middot; " + esc(PARTS[f.part].t) + "</div>"; }
    h += '<a href="#" class="st-ch" data-fi="' + i + '"><span class="n">' + (i + 1) + "</span><span><b>" + esc(f.title) + "</b><em>" + f.steps.length + " slides</em></span></a>";
  });
  $("stChList").innerHTML = h;
}
function markChapters() {
  var now = null;
  document.querySelectorAll("#stChList .st-ch").forEach(function (a) { var on = +a.getAttribute("data-fi") === ST.fi; a.classList.toggle("now", on); if (on) now = a; });
  if (now && now.scrollIntoView) { try { now.scrollIntoView({ block: "nearest" }); } catch (e) {} }
}

/* ---------------------------------------------------------------- organisations */
function closePop() { if (POP) { try { POP.remove(); } catch (e) {} POP = null; } }
function flowChips(ids) { return (ids || []).map(function (id) { var f = FBY[id]; return f ? '<a href="#" class="st-chip" data-flow="' + f.id + '">Chapter ' + (f.i + 1) + ": " + esc(f.title) + "</a>" : ""; }).join(""); }
function placedLine(p) {
  if (!p.osm) return "";
  var where = p.lev === "b" ? "Placed at " + esc(p.seat) + "."
    : p.lev === "c" ? "Placed at the centre point of " + esc(p.city) + ", not at a particular building."
    : p.lev === "p" ? "Placed at the centre point of " + esc(p.city) + ": it publishes only a postal box."
    : "Placed at the centre point of " + esc(p.city) + ": two different street addresses are published for it.";
  var link = function (u, t) { return '<a href="' + esc(u) + '" target="_blank" rel="noopener">' + esc(t) + "</a>"; };
  return '<div class="st-plc">' + where + " Position: " + link(p.osm, "OpenStreetMap") + (p.au ? ". Address: " + link(p.au, p.al) : "") + ".</div>";
}
function openOrg(k) {
  var p = PBY[k], m = M(); if (!p) return;
  var t = TYPE[p.t];
  var h = "<h4>" + esc(p.n) + '</h4><div class="k">' + esc(t ? t.label : "") + " &middot; " + esc(p.city) + ", " + esc(p.c) + (p.top ? " &middot; among the bodies with the most weight" : "") + "</div>" +
    "<div>" + esc(p.d) + "</div>" +
    (p.flows && p.flows.length ? '<div class="st-mh">In these chapters</div>' + flowChips(p.flows) : "") +
    (p.url ? '<div class="st-src"><a href="' + esc(p.url) + '" target="_blank" rel="noopener">' + esc(host(p.url)) + "</a>" + (p.url2 ? ' &middot; <a href="' + esc(p.url2) + '" target="_blank" rel="noopener">' + esc(host(p.url2)) + "</a>" : "") + "</div>" : "") +
    placedLine(p);
  closePop();
  if (!m || !window.maplibregl) return;
  try { POP = new window.maplibregl.Popup({ closeButton: true, maxWidth: "360px", className: "st-pop", offset: 12 }).setLngLat([p.lng, p.lat]).setHTML(h).addTo(m); } catch (e) {}
}
function orgAt(e) {
  var m = M(); if (!READY || !m || !e || !e.point) return null;
  try { var f = m.queryRenderedFeatures([[e.point.x - 6, e.point.y - 6], [e.point.x + 6, e.point.y + 6]], { layers: ["st-orgs"] })[0]; return f ? f.properties.k : null; } catch (x) { return null; }
}
function countryAt(e) {
  var m = M(); if (!READY || !m || !e || !e.point) return null;
  try { var f = m.queryRenderedFeatures(e.point, { layers: ["st-cty-fill"] })[0]; return f ? f.properties : null; } catch (x) { return null; }
}
/* The map asks its layers whether one of them claims the pointer before it handles a country itself.
   While the story plays it claims every click and hover, so a country is not opened under the slide. */
function hook(name, mine) {
  var inner = window[name];
  try { Object.defineProperty(window, name, { configurable: true, get: function () { return function (e) { try { if (mine(e)) return true; } catch (x) {} return inner ? inner(e) : false; }; }, set: function (f) { inner = f; } }); } catch (e) {}
}
hook("__cnClaimClick", function (e) {
  var k = orgAt(e); if (k) { openOrg(k); return true; }
  return ST.on;
});
hook("__cnClaimMove", function (e) {
  var tip = $("stTip"); if (!tip) return false;
  var k = orgAt(e), oe = e.originalEvent || {}, h = null;
  if (k) { var o = PBY[k]; h = "<b>" + esc(o.n) + "</b><br><span>" + esc((TYPE[o.t] || {}).label || "") + " \u00b7 click for a description</span>"; }
  else if (ST.on && ART.data) { var c = countryAt(e); if (c) { var s = SER[ART.data], v = s.v[c.iso], t = v && s.tip && s.tip[c.iso]; h = "<b>" + esc(c.n) + "</b><br>" + esc(v ? fmtv(s, v[0]) : (s.none || "No figure published")) + (t ? "<br><span>" + esc(t) + "</span>" : ""); } }
  if (h) { tip.innerHTML = h; placeTip(tip, (oe.clientX || 0) + 12, (oe.clientY || 0) - 6, (oe.clientY || 0) + 10); try { M().getCanvas().style.cursor = k ? "pointer" : ""; } catch (x) {} }
  else tip.style.display = "none";
  return !!k || ST.on;
});

/* ---------------------------------------------------------------- reading aloud */
var RD = { on: false, gender: "female", tok: 0 };
var FEMALE = /female|samantha|victoria|karen|moira|tessa|fiona|serena|zira|susan|hazel|kate|libby|sonia|aria|jenny|emma|ava|allison|joanna|salli|kimberly|nicole|olivia|google us english/i;
var MALE = /\bmale|daniel|alex\b|fred|oliver|arthur|david|mark|george|guy|ryan|thomas|rishi|aaron|matthew|brian/i;
function pickVoice() {
  var vs = (window.speechSynthesis && speechSynthesis.getVoices()) || [], en = vs.filter(function (v) { return /^en/i.test(v.lang); });
  var want = RD.gender === "male" ? MALE : FEMALE, not = RD.gender === "male" ? FEMALE : MALE;
  return en.filter(function (v) { return want.test(v.name) && !(RD.gender === "male" && /female/i.test(v.name)); })[0] || en.filter(function (v) { return !not.test(v.name); })[0] || en[0] || vs[0] || null;
}
function rdStop() { RD.tok++; try { if (window.speechSynthesis) speechSynthesis.cancel(); } catch (e) {} }
function rdSay(text, done) {
  rdStop(); var tok = RD.tok, parts = strip(text).match(/[^.!?]+[.!?]+["')\]]*|\S[^.!?]*$/g) || [], v = pickVoice();
  (function go(i) {
    if (tok !== RD.tok) return;
    if (i >= parts.length) { if (done) done(); return; }
    var u = new SpeechSynthesisUtterance(parts[i].trim()); if (v) { u.voice = v; u.lang = v.lang; }
    u.rate = Math.min(1.6, 0.98 * (ST.speed > 1 ? 1.15 : 1));
    u.onend = function () { go(i + 1); }; u.onerror = function () { go(i + 1); };
    speechSynthesis.speak(u);
  })(0);
}
function rdSpeakCurrent() {
  if (!RD.on || !ST.on) return;
  var f = FLOWS[ST.fi], txt = ST.si < 0 ? (f.title + ". " + f.kick + " " + f.sum) : (f.steps[ST.si].cap + ". " + f.steps[ST.si].t);
  rdSay(txt, function () { if (ST.playing && RD.on) next(); });
}
function setRead(on) {
  RD.on = !!on && !!window.speechSynthesis && !!window.SpeechSynthesisUtterance;
  var b = $("rdBtn"); if (b) { b.classList.toggle("on", RD.on); b.textContent = RD.on ? "Stop reading" : "Read aloud"; }
  if (!RD.on) { rdStop(); if (ST.on && ST.playing) { var f = FLOWS[ST.fi]; schedule(ST.si < 0 ? f.sum : f.steps[ST.si].t); } return; }
  clearTimer(); if (ST.on) rdSpeakCurrent();
}

/* ---------------------------------------------------------------- the reader: about the story */
function openReader() { $("stRdBody").innerHTML = "<h2>About the Story</h2>" + S.about; $("stRead").classList.add("open"); $("stRdBody").scrollTop = 0; }
function closeReader() { var r = $("stRead"); if (r) r.classList.remove("open"); }

/* ---------------------------------------------------------------- the boxes */
function el(html) { var d = document.createElement("div"); d.innerHTML = html.trim(); return d.firstChild; }
function build() {
  if ($("stChap")) return;
  var b = document.body;
  b.appendChild(el('<div id="stChap" class="st-box" aria-label="Chapters of the story"><div class="st-hd"><span>' + esc(S.title) + ' &middot; chapters</span><a href="#" data-st="about">About the story</a></div><div class="st-scroll"><div id="stChList"></div></div></div>'));
  b.appendChild(el('<div id="stPanel" class="st-box" aria-live="polite"><div class="st-hd"><span>' + esc(S.title) + '</span><button type="button" class="st-x" data-st="shut" title="Hide the slide text">&times;</button></div><div id="stPBody"></div></div>'));
  b.appendChild(el('<button type="button" id="stTab" data-st="unshut" title="Show the slide text again">Show the slide text</button>'));
  b.appendChild(el('<div id="stBar" class="st-box">' +
    '<button type="button" data-st="chaps" class="st-chap-btn">Chapters</button>' +
    '<button type="button" data-st="prevch" title="Previous chapter">&laquo;</button><button type="button" data-st="prev" title="Back one slide">&lsaquo;</button>' +
    '<button type="button" data-st="play" id="stPlay" title="Pause">&#10074;&#10074;</button>' +
    '<button type="button" data-st="next" title="Forward one slide">&rsaquo;</button><button type="button" data-st="nextch" title="Next chapter">&raquo;</button>' +
    '<span id="stProg"></span><span id="stPos"></span>' +
    '<select id="stSpeed" title="Reading speed"><option value="0.75">Slower</option><option value="1" selected>Normal speed</option><option value="1.4">Faster</option></select>' +
    '<button type="button" id="rdBtn" title="Read the story aloud">Read aloud</button><button type="button" class="rd-g on" data-g="female" title="Female voice">Female</button><button type="button" class="rd-g" data-g="male" title="Male voice">Male</button>' +
    '<button type="button" data-st="exit" class="st-exit">Close the story</button></div>'));
  b.appendChild(el('<div id="stIntro" role="dialog" aria-label="Chapter introduction"></div>'));
  b.appendChild(el('<div id="stRead" role="dialog" aria-label="About the story"><div class="st-rd-card"><button type="button" class="st-x" data-st="closeread" title="Close">&times;</button><div id="stRdBody"></div></div></div>'));
  b.appendChild(el('<div id="glTip"></div>')); b.appendChild(el('<div id="stTip"></div>'));
  ["stChap", "stPanel", "stBar", "stIntro", "stRead", "stTab"].forEach(function (id) { ["wheel", "mousedown", "dblclick", "touchstart"].forEach(function (t) { $(id).addEventListener(t, function (e) { e.stopPropagation(); }, { passive: true }); }); });
}
/* the button in the top bar, the rows in the Map key, and the paragraphs in About and How to use this map */
function mount() {
  var hb = $("hdrBtns");
  if (hb && !$("playStory")) {
    var btn = el('<button type="button" id="playStory" title="Play the story of forced labour, trafficking and child labour worldwide, from the top down, here on this map"><span class="tri"></span><span class="ps-l">Play the story</span></button>');
    hb.insertBefore(btn, hb.firstChild);
  }
  var kb = document.querySelector('#legBody .uk-sec[data-uks="on"] .uk-b');
  if (kb && $("stKey") && $("stKey").parentNode !== kb) kb.appendChild($("stKey"));
  if (kb && !$("stKey")) {
    kb.appendChild(el('<div id="stKey"><label><input type="checkbox" id="stOrgChk"> <span>Bodies named in the story (' + PLAYERS.length + ')</span></label>' +
      '<label><input type="checkbox" id="stTopChk"> <span>Only the bodies with the most weight (' + S.counts.top + ')</span></label>' +
      '<div class="d">Treaty bodies, ministries, governments, industry bodies and researchers from the story <i>' + esc(S.title) + "</i>, each at its seat. Click one for a short description.</div></div>"));
    $("stOrgChk").checked = ORG_ON; $("stTopChk").checked = ORG_TOP_ONLY;
  }
  var ab = document.querySelector("#uiAbout .uib-b");
  if (ab && !ab.querySelector(".st-about")) ab.appendChild(el('<div class="st-about"><h4>The story</h4><p><i>' + esc(S.title) + "</i> explains forced labour, trafficking and child labour as one system, from the treaties at the top to the person at the bottom, in " + S.counts.chapters + " chapters and " + S.counts.slides + ' slides played on this map. It is written for a reader new to the subject.</p><button type="button" data-st="playfrom">Play the story</button><button type="button" data-st="about">About the story and its sources</button></div>'));
  var how = document.querySelector("#uiHow .uib-b");
  if (how && !how.querySelector(".st-about")) how.appendChild(el('<div class="st-about"><b class="hl-sec">The story</b><br><b>Play the story</b>, at the left of the top bar, plays <i>' + esc(S.title) + "</i> on this map. The chapters are listed on the left and the slide is on the right. Each chapter opens with an introduction in the middle of the screen. The bar along the bottom plays or pauses, moves by one slide or one chapter, changes the speed, reads aloud and closes the story. The arrow keys move between slides, the space bar pauses and Escape closes. While the story plays, the map's own layers are switched off, except where a slide shows one; they come back when the story is closed. <b>Bodies named in the story</b>, at the foot of &ldquo;On the map&rdquo; in the Map key, shows the story's organisations at any time.</div>"));
  /* the map's pop-up boxes keep their clicks to themselves, so the buttons placed inside them listen for their own */
  document.querySelectorAll(".st-about button[data-st]").forEach(function (b) {
    if (b._st) return; b._st = 1;
    b.addEventListener("click", function (e) { e.preventDefault(); if (b.getAttribute("data-st") === "about") openReader(); else startStory(0); });
  });
  return !!($("playStory") && $("stKey") && ab && how);
}

/* ---------------------------------------------------------------- clicks, keys and changes anywhere in the page */
document.addEventListener("click", function (e) {
  var a = e.target && e.target.closest && e.target.closest("[data-flow],[data-org],[data-st],#stChList [data-fi],#stProg [data-fi],#playStory,#rdBtn,.rd-g");
  if (!a) { if (e.target && e.target.id === "stRead") closeReader(); return; }
  if (a.id === "playStory") { e.preventDefault(); return ST.on ? exitStory() : startStory(0); }
  if (a.id === "rdBtn") { e.preventDefault(); return setRead(!RD.on); }
  if (a.classList.contains("rd-g")) { e.preventDefault(); RD.gender = a.getAttribute("data-g"); document.querySelectorAll(".rd-g").forEach(function (x) { x.classList.toggle("on", x === a); }); if (RD.on) rdSpeakCurrent(); return; }
  e.preventDefault();
  if (a.getAttribute("data-flow")) { closeReader(); return startOrGo(FBY[a.getAttribute("data-flow")].i); }
  if (a.getAttribute("data-org")) return openOrg(a.getAttribute("data-org"));
  if (a.getAttribute("data-fi") != null) return startOrGo(+a.getAttribute("data-fi"));
  var c = a.getAttribute("data-st");
  if (c === "begin") return goStep(0);
  if (c === "next") return next();
  if (c === "prev") return prev();
  if (c === "play") return togglePlay();
  if (c === "nextch") return ST.fi < FLOWS.length - 1 ? goChapter(ST.fi + 1) : null;
  if (c === "prevch") return goChapter(Math.max(0, ST.si >= 0 ? ST.fi : ST.fi - 1));
  if (c === "exit") return exitStory();
  if (c === "chaps") return $("stChap").classList.toggle("open");
  if (c === "shut") { ST.panelShut = true; $("stPanel").classList.remove("on"); $("stTab").classList.add("on"); return; }
  if (c === "unshut") { ST.panelShut = false; $("stTab").classList.remove("on"); if (ST.si >= 0) $("stPanel").classList.add("on"); return; }
  if (c === "about") return openReader();
  if (c === "closeread") return closeReader();
}, false);
function startOrGo(fi) { if (!ST.on) return startStory(fi); goChapter(fi); }
document.addEventListener("keydown", function (e) {
  if (e.key === "Escape" && $("stRead") && $("stRead").classList.contains("open")) { closeReader(); return; }
  if (!ST.on) return; var t = e.target; if (t && /INPUT|TEXTAREA|SELECT/.test(t.tagName)) return;
  if (e.key === "ArrowRight") { e.preventDefault(); if (ST.si < 0) goStep(0); else next(); }
  else if (e.key === "ArrowLeft") { e.preventDefault(); prev(); }
  else if (e.key === " ") { e.preventDefault(); togglePlay(); }
  else if (e.key === "Escape") exitStory();
});
document.addEventListener("change", function (e) {
  var t = e.target; if (!t) return;
  if (t.id === "stSpeed") { ST.speed = +t.value; if (ST.playing && !RD.on) { var f = FLOWS[ST.fi]; schedule(ST.si < 0 ? f.sum : f.steps[ST.si].t); } }
  if (t.id === "stOrgChk") { ORG_ON = t.checked; if (!ORG_ON) { ORG_TOP_ONLY = false; if ($("stTopChk")) $("stTopChk").checked = false; closePop(); } if (!READY) setup(); repaint(); }
  if (t.id === "stTopChk") { ORG_TOP_ONLY = t.checked; if (ORG_TOP_ONLY) { ORG_ON = true; if ($("stOrgChk")) $("stOrgChk").checked = true; } if (!READY) setup(); repaint(); }
});
document.addEventListener("mouseover", function (e) {
  var g = e.target && e.target.closest && e.target.closest(".gl"), tip = $("glTip"); if (!tip) return;
  if (!g) { tip.style.display = "none"; return; }
  var k = g.getAttribute("data-g"); tip.innerHTML = "<b>" + esc(k) + "</b><br>" + esc(GLOSS[k] || "");
  var r = g.getBoundingClientRect(); placeTip(tip, r.left, r.top, r.bottom);
});
if (window.speechSynthesis) { try { speechSynthesis.onvoiceschanged = function () {}; } catch (e) {} }

/* ---------------------------------------------------------------- start */
try { build(); } catch (e) { console.warn("[story] boxes", e); }
(function wait(n) {
  var ok = false; try { ok = mount(); } catch (e) {}
  try { if (!READY) setup(); } catch (e) {}
  if ((!ok || !READY) && n < 120) setTimeout(function () { wait(n + 1); }, 500);
})(0);
window.STORYX = { start: startStory, exit: exitStory, go: startOrGo, step: function (i) { if (ST.on) goStep(i); }, next: next, prev: prev, state: ST, openOrg: openOrg, about: openReader, ready: function () { return READY; } };
})();
