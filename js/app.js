// Whotomadat: each story is a vertical metro line, each event a station.
// Tap a station: other lines fade and a branch line (the event's own timeline) swings out.
// Tap a branch stop: a spur grows from it with the stop's source articles.
import * as THREE from 'three';

const $ = s => document.querySelector(s);
const esc = x => String(x).replace(/[&<>"']/g, c => '&#' + c.charCodeAt(0) + ';');
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const easeOut = t => 1 - Math.pow(1 - t, 3);
const easeBack = t => { const c = 1.7; return 1 + (c + 1) * Math.pow(t - 1, 3) + c * Math.pow(t - 1, 2); };
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
const safeUrl = u => /^https:\/\//.test(u) ? u : null;

const map = $('#map'), box = $('.lbls'), card = $('#card'), spurEl = $('#spur');
const lead = $('.lead path'), dots = $('.lead g'), back = $('#back');

/* ---------- data ---------- */
let data;
try { data = await (await fetch('data/events.json')).json(); }
catch (err) { $('#loading').textContent = 'Could not load data/events.json. Serve this folder over http (see README).'; throw err; }
$('#loading').hidden = true;

const parse = s => { const [y, m, d] = s.split('-').map(Number); return new Date(y, m - 1, d); };
const start = parse(data.events.map(e => e.date).sort()[0]);
const dayOf = s => Math.round((parse(s) - start) / 864e5);
const dateOf = d => { const t = new Date(start); t.setDate(t.getDate() + d); return t; };
const fmt = d => dateOf(d).toLocaleDateString('en-US', { month: 'short', day: 'numeric' });
const TODAY = dayOf(data.asOf);
$('#asof').textContent = 'Today · ' + fmt(TODAY) + (data.sample ? ' · sample data' : '');

const LINES = data.lines;
const LI = Object.fromEntries(LINES.map((l, i) => [l.id, i]));
const byId = id => LINES[LI[id]];
const EV = data.events.map(e => ({ ...e, d: dayOf(e.date) }));
LINES.forEach(L => L.st = EV.filter(e => e.lines.includes(L.id)).sort((a, b) => a.d - b.d));
const lastOf = L => L.st[L.st.length - 1];

/* lane position of line L at event e: shared events pull their lines together */
function posOf(L, e, Y, off) {
  const i = LI[L.id]; if (e.lines.length < 2) return Y(i);
  const m = e.lines.reduce((s, id) => s + LI[id], 0) / e.lines.length;
  return Y(m) + (i < m ? -off : off);
}
/* metro route: straight runs with 45-degree kinks into and out of interchanges */
function route(L, A, Y, off, pad, from) {
  const i = LI[L.id], pts = [[from, Y(i)]]; let pa = from, py = Y(i);
  for (const e of L.st) {
    const a = A(e.d), y = posOf(L, e, Y, off);
    if (Math.abs(y - py) > 1e-6) {
      const dy = Math.abs(y - py);
      if (e.lines.length > 1) pts.push([a - pad - dy, py], [a - pad, y]); else pts.push([pa + pad, py], [pa + pad + dy, y]);
    }
    pts.push([a, y]); pa = a; py = y;
  }
  return pts.filter((q, k) => !k || Math.hypot(q[0] - pts[k - 1][0], q[1] - pts[k - 1][1]) > .05);
}

/* ---------- scene ---------- */
const ren = new THREE.WebGLRenderer({ antialias: true });
ren.setPixelRatio(Math.min(devicePixelRatio, 2));
map.prepend(ren.domElement);
const sc = new THREE.Scene(), BG = 0x070b15;
sc.background = new THREE.Color(BG); sc.fog = new THREE.Fog(BG, 20, 50);
const cam = new THREE.PerspectiveCamera(50, 1, .1, 200);
// a short date range (say one week) gets more room per day so stations don't crowd
const K = clamp(24 / Math.max(TODAY, 1), .95, 3), OFF = .28, SPACING = 2.4;
const Ad = d => d * K, Yl = v => (v - (LINES.length - 1) / 2) * SPACING;
const grid = new THREE.GridHelper(240, 120, 0x1b2949, 0x0d1629);
grid.rotation.x = Math.PI / 2; grid.position.set(0, 20, -1.4); sc.add(grid);

function glowTex() {
  const c = document.createElement('canvas'); c.width = c.height = 64;
  const g = c.getContext('2d'), r = g.createRadialGradient(32, 32, 0, 32, 32, 32);
  r.addColorStop(0, 'rgba(255,255,255,1)'); r.addColorStop(.25, 'rgba(255,255,255,.45)'); r.addColorStop(1, 'rgba(255,255,255,0)');
  g.fillStyle = r; g.fillRect(0, 0, 64, 64); return new THREE.CanvasTexture(c);
}
const tex = glowTex(), picks = [], labels = [], fade = [];
const reg = (m, id) => { m.transparent = true; fade.push({ m, id, base: m.opacity }); return m; };

const legend = $('#legend');
LINES.forEach(L => {
  const p = route(L, Ad, Yl, OFF, .9, Ad(-12));
  p.push([L.status === 'ended' ? Ad(lastOf(L).d) + .5 : Ad(TODAY + 16), p[p.length - 1][1]]);
  const curve = new THREE.CatmullRomCurve3(p.map(([a, x]) => new THREE.Vector3(x, a, 0)), false, 'centripetal');
  const n = p.length * 20, col = new THREE.Color(L.color);
  sc.add(new THREE.Mesh(new THREE.TubeGeometry(curve, n, .1, 8, false), reg(new THREE.MeshBasicMaterial({ color: col.clone().multiplyScalar(1.3) }), L.id)));
  sc.add(new THREE.Mesh(new THREE.TubeGeometry(curve, n, .34, 8, false), reg(new THREE.MeshBasicMaterial({ color: col, opacity: .16, blending: THREE.AdditiveBlending, depthWrite: false }), L.id)));
  const b = document.createElement('button'); b.type = 'button'; b.style.setProperty('--c', L.color); b.textContent = L.name;
  b.onclick = () => selectStation(lastOf(L), L.id); b.dataset.l = L.id; legend.appendChild(b);
});
const sph = new THREE.SphereGeometry(.26, 16, 12), white = {};
LINES.forEach(L => white[L.id] = reg(new THREE.MeshBasicMaterial({ color: 0xffffff }), L.id));
const mkLabel = (html, cls) => { const d = document.createElement('div'); d.className = 'lb ' + (cls || ''); d.innerHTML = html; box.appendChild(d); return d; };

EV.forEach(e => {
  const ps = e.lines.map(id => new THREE.Vector3(posOf(byId(id), e, Yl, OFF), Ad(e.d), 0));
  ps.forEach((p, k) => {
    const id = e.lines[k], m = new THREE.Mesh(sph, white[id]);
    m.position.copy(p); m.userData = { e, l: id }; sc.add(m); picks.push(m);
    const sp = new THREE.Sprite(reg(new THREE.SpriteMaterial({ map: tex, color: byId(id).color, blending: THREE.AdditiveBlending, depthWrite: false }), id));
    sp.scale.set(2, 2, 1); sp.position.copy(p); sc.add(sp);
  });
  if (ps.length > 1) {
    const c = new THREE.Mesh(new THREE.BoxGeometry(ps[0].distanceTo(ps[ps.length - 1]) + .5, .46, .16), reg(new THREE.MeshBasicMaterial({ color: 0xffffff }), null));
    c.position.copy(ps[0]).add(ps[ps.length - 1]).multiplyScalar(.5); sc.add(c);
  }
  const at = ps.reduce((a, b) => b.x > a.x ? b : a).clone();
  labels.push({ p: at, el: mkLabel(`<i>${esc(fmt(e.d))}</i>${esc(e.title)}`, 'st'), e });
});
for (let d = 0, step = TODAY <= 21 ? 1 : 7; d <= TODAY; d += step) labels.push({ p: new THREE.Vector3(Yl(-1.3), Ad(d), 0), el: mkLabel(esc(fmt(d)), 'dt'), fixed: true });
const x0 = Yl(-1.2), x1 = Yl(LINES.length + .2);
const bar = new THREE.Mesh(new THREE.BoxGeometry(x1 - x0, .07, .07), new THREE.MeshBasicMaterial({ color: 0xf5c400 }));
bar.position.set((x0 + x1) / 2, Ad(TODAY) + 1.33, 0); sc.add(bar);
labels.push({ p: new THREE.Vector3(x0, Ad(TODAY) + 1.33, 0), el: mkLabel('Today · ' + esc(fmt(TODAY)), 'now'), fixed: true });

/* ---------- branch line ---------- */
let br = null, bp = 0;
function stopsFor(e, l) {
  const s = (e.branch || []).map(b => ({ ...b }));
  e.lines.filter(x => x !== l).forEach(x => s.push({ time: 'Interchange', title: 'Change for ' + byId(x).name, summary: '', sources: [], change: x }));
  return s;
}
function closeBranch() {
  closeSpur(true);
  if (!br) return;
  sc.remove(br.g); br.meshes.forEach(m => { const i = picks.indexOf(m); if (i >= 0) picks.splice(i, 1); });
  br.labels.forEach(x => x.el.remove()); br = null; back.hidden = true;
}
function openBranch(e, l) {
  closeBranch();
  const L = byId(l), col = new THREE.Color(L.color), stops = stopsFor(e, l), GAP = 3.6, len = GAP * stops.length + 1.4;
  const g = new THREE.Group(); g.position.set(posOf(L, e, Yl, OFF), Ad(e.d), 0);
  const tube = new THREE.Mesh(new THREE.CylinderGeometry(.1, .1, 1, 10), new THREE.MeshBasicMaterial({ color: col.clone().multiplyScalar(1.3) }));
  const glow = new THREE.Mesh(new THREE.CylinderGeometry(.34, .34, 1, 10), new THREE.MeshBasicMaterial({ color: col, transparent: true, opacity: .18, blending: THREE.AdditiveBlending, depthWrite: false }));
  [tube, glow].forEach(m => { m.rotation.z = Math.PI / 2; g.add(m); });
  const meshes = [], labs = [];
  stops.forEach((s, k) => {
    const x = GAP * (k + 1), m = new THREE.Mesh(sph, new THREE.MeshBasicMaterial({ color: 0xffffff }));
    m.position.x = x; m.userData = { stop: k }; m.visible = false; g.add(m); meshes.push(m); picks.push(m);
    const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: tex, color: s.change ? byId(s.change).color : L.color, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false }));
    sp.scale.set(1.7, 1.7, 1); m.add(sp);
    labs.push({ x, el: mkLabel(`<i>${esc(s.time)}</i>${esc(s.title)}`, 'sb') });
  });
  const cap = new THREE.Mesh(new THREE.BoxGeometry(.12, .7, .12), new THREE.MeshBasicMaterial({ color: col }));
  cap.position.x = len; cap.visible = false; g.add(cap);
  sc.add(g);
  br = { g, tube, glow, cap, meshes, labels: labs, stops, len, e, l, on: -1 }; bp = reduce ? 1 : 0; back.hidden = false;
  cam.tgt = e.d; focusX = g.position.x + len * .42;
}

/* ---------- event card ---------- */
let cur = null, curL = null;
function fillCard(e, l) {
  const cl = $('#cl'); cl.textContent = '';
  e.lines.forEach(id => { const s = document.createElement('span'); s.style.setProperty('--c', byId(id).color); s.textContent = byId(id).name; cl.appendChild(s); });
  $('#cd').textContent = dateOf(e.d).toLocaleDateString('en-US', { weekday: 'short', month: 'short', day: 'numeric', year: 'numeric' }) + (e.lines.length > 1 ? ' · interchange' : '');
  $('#ct').textContent = e.title; $('#cs').textContent = e.summary;
  const st = byId(l).st, k = st.indexOf(e); $('#cp').disabled = k <= 0; $('#cn').disabled = k >= st.length - 1;
}
function selectStation(e, l) {
  cur = e; curL = l; fillCard(e, l); card.classList.add('open'); openBranch(e, l);
  legend.querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', b.dataset.l === l));
}
function clearSelection() {
  cur = curL = null; card.classList.remove('open'); closeBranch(); focusX = 0;
  legend.querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', false));
}
const step = n => { if (!cur) return; const st = byId(curL).st, k = st.indexOf(cur) + n; if (st[k]) selectStation(st[k], curL); };
$('#cp').onclick = () => step(-1); $('#cn').onclick = () => step(1);
$('#cx').onclick = () => card.classList.remove('open');
back.onclick = clearSelection;
addEventListener('keydown', ev => { if (ev.key === 'Escape') { if (spur) closeSpur(); else if (cur) clearSelection(); } });

/* ---------- spur: a stop's sources as stations on a short line ---------- */
let spur = null; // {k, p, dir, next}
function openSpur(k) {
  if (!br || !br.stops[k]) return;
  const s = br.stops[k];
  if (s.change) { selectStation(br.e, s.change); return; }
  if (spur && spur.p > 0) { spur.dir = -1; spur.next = k; return; }
  br.on = k; card.classList.remove('open');
  const L = byId(br.l), srcs = s.sources || [];
  spurEl.style.setProperty('--c', L.color);
  spurEl.innerHTML = `<div class="sh"><b>${esc(s.title)}</b><span>${esc(/^[A-Z][a-z]{2} \d/.test(s.time) ? s.time : fmt(br.e.d) + ' · ' + s.time)} · ${srcs.length} source${srcs.length === 1 ? '' : 's'}</span><button type="button" class="x" aria-label="Close sources">×</button></div>` +
    (srcs.length ? `<ol>${srcs.map(a => { const u = safeUrl(a.url); return `<li><a ${u ? `href="${esc(u)}" target="_blank" rel="noopener"` : 'href="#" data-none'}><span class="o">${esc(a.outlet)}<em>${esc(a.type || '')}</em></span><span class="h">${esc(a.title)}</span><span class="m">${esc(a.minutes ? a.minutes + ' min read' : '')}</span></a></li>`; }).join('')}</ol>` : '<p class="empty">No sources yet.</p>');
  spurEl.querySelector('.x').onclick = () => closeSpur();
  spurEl.querySelectorAll('[data-none]').forEach(a => a.onclick = ev => ev.preventDefault());
  spurEl.hidden = false;
  spur = { k, p: reduce ? 1 : 0, dir: 1, next: null };
}
function closeSpur(now) {
  if (!spur) return;
  if (now || reduce) { spur = null; spurEl.hidden = true; lead.setAttribute('d', ''); dots.innerHTML = ''; if (br) br.on = -1; return; }
  spur.dir = -1; spur.next = null;
}
const wv = new THREE.Vector3();
function drawSpur(W, H, dt) {
  if (!spur || !br) return;
  spur.p = clamp(spur.p + dt / (spur.dir > 0 ? 1100 : 380) * spur.dir, 0, 1);
  if (spur.p === 0 && spur.dir < 0) {
    const nx = spur.next; spur = null; spurEl.hidden = true; lead.setAttribute('d', ''); dots.innerHTML = ''; br.on = -1;
    if (nx != null) openSpur(nx); return;
  }
  wv.set(br.labels[spur.k].x, 0, 0); br.g.localToWorld(wv); wv.project(cam);
  const nx = (wv.x + 1) / 2 * W, ny = (1 - wv.y) / 2 * H, pw = spurEl.offsetWidth, ph = spurEl.offsetHeight;
  const x = clamp(nx - 16, 8, W - pw - 8), sx = x + 16;
  let y = ny - 34 - ph; const up = y >= 8; if (!up) y = Math.min(H - ph - 8, ny + 34);
  const items = [...spurEl.querySelectorAll('li')];
  const cs = items.map(li => y + li.offsetTop + li.offsetHeight / 2);
  const ends = cs.length ? cs : [up ? y + ph - 20 : y + 20];
  const near = up ? Math.max(...ends) : Math.min(...ends), far = up ? Math.min(...ends) : Math.max(...ends);
  // path: up from the stop, 45-degree jog over to the spur, then straight along the sources
  const dx = sx - nx, run = Math.max(0, Math.abs(near - ny) - Math.abs(dx)), sg = Math.sign(near - ny) || -1;
  const P = [[nx, ny], [nx, ny + sg * run], [sx, near], [sx, far + (up ? -14 : 14)]];
  let total = 0; const acc = [0];
  for (let i = 1; i < P.length; i++) { total += Math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1]); acc.push(total); }
  const lp = clamp(spur.p / .8, 0, 1), pl = (lp < .5 ? 4 * lp ** 3 : 1 - Math.pow(-2 * lp + 2, 3) / 2) * total;
  lead.setAttribute('d', 'M' + P.map(q => q.join(' ')).join('L'));
  lead.setAttribute('stroke', byId(br.l).color); lead.setAttribute('stroke-width', 6);
  lead.setAttribute('stroke-dasharray', total + ' ' + total); lead.setAttribute('stroke-dashoffset', total - pl);
  const base = acc[2];
  let svg = '';
  cs.forEach((c, i) => {
    const at = base + Math.abs(c - near), loc = clamp((pl - at + 20) / 34, 0, 1);
    const r = 6 * (loc > 0 ? easeBack(loc) : 0);
    if (r > 0) svg += `<circle cx="${sx}" cy="${c}" r="${r.toFixed(2)}" fill="#fff" stroke="${byId(br.l).color}" stroke-width="3"/>`;
    const li = items[i]; li.style.opacity = loc; li.style.transform = `translateX(${(1 - easeOut(loc)) * -12}px)`;
  });
  dots.innerHTML = svg;
  const hp = clamp(spur.p * 2.5, 0, 1);
  spurEl.style.opacity = hp;
  spurEl.style.transform = `translate(${x}px,${y + (1 - easeOut(hp)) * (up ? 10 : -10)}px)`;
}

/* ---------- labels ---------- */
function place(el, pos, W, H) {
  wv.copy(pos).project(cam);
  if (wv.z > 1 || wv.z < -1 || wv.x < -1.3 || wv.x > 1.3) { el.style.display = 'none'; return false; }
  el.style.display = ''; el.style.transform = `translate(${(wv.x + 1) / 2 * W}px,${(1 - wv.y) / 2 * H}px)`; return true;
}

/* ---------- input ---------- */
const reduceStart = TODAY - (reduce ? 6 : 24) * .95 / K;
let t = reduceStart, focusX = 0, cx = 0, cz = 17, mx = 0, W = 1, H = 1;
cam.tgt = TODAY - 6 * .95 / K;
const setT = v => cam.tgt = clamp(v, -4, TODAY + 2);
ren.domElement.addEventListener('wheel', ev => { ev.preventDefault(); setT(cam.tgt - ev.deltaY * .015); }, { passive: false });
let drag = null, down = null;
const ray = new THREE.Raycaster(), mv = new THREE.Vector2();
const hit = ev => { const r = ren.domElement.getBoundingClientRect(); mv.set((ev.clientX - r.left) / r.width * 2 - 1, -(ev.clientY - r.top) / r.height * 2 + 1); ray.setFromCamera(mv, cam); return ray.intersectObjects(picks, false)[0]; };
ren.domElement.addEventListener('pointerdown', ev => { drag = [ev.clientY, cam.tgt]; down = [ev.clientX, ev.clientY]; ren.domElement.setPointerCapture(ev.pointerId); });
ren.domElement.addEventListener('pointermove', ev => {
  mx = ev.offsetX / ren.domElement.clientWidth - .5;
  if (drag) setT(drag[1] + (ev.clientY - drag[0]) * .05);
  else ren.domElement.style.cursor = hit(ev) ? 'pointer' : 'grab';
});
ren.domElement.addEventListener('pointerup', ev => {
  drag = null;
  if (down && Math.hypot(ev.clientX - down[0], ev.clientY - down[1]) < 6) {
    const h = hit(ev);
    if (h) { const u = h.object.userData; if (u.stop != null) openSpur(u.stop); else selectStation(u.e, u.l); }
    else if (spur) closeSpur();
  }
  down = null;
});
function resize() {
  W = map.clientWidth; H = map.clientHeight;
  ren.setSize(W, H, false); cam.aspect = W / H; cam.updateProjectionMatrix();
}
new ResizeObserver(resize).observe(map); resize();

/* ---------- frame ---------- */
let last = performance.now();
function frame(now) {
  const dt = Math.min(64, now - last); last = now;
  t += (cam.tgt - t) * (reduce ? 1 : .06); cx += (focusX - cx) * .07;
  // pull back far enough that an open branch fits the screen width
  const span = br ? br.len + 5 : LINES.length * SPACING + 5;
  const need = span / (2 * Math.tan(THREE.MathUtils.degToRad(25)) * cam.aspect);
  cz += (clamp(need, 17, 44) - cz) * .07;
  sc.fog.near = cz + 3; sc.fog.far = cz + 33; // keep the fog behind the map when pulled back on narrow screens
  const y = Ad(t), selL = br && br.l;
  cam.position.set(cx + mx * 1.6, y - 6.5, cz); cam.lookAt(cx, y + 1, 0);
  for (const f of fade) { const goal = !selL || f.id === selL ? f.base : f.base * .07; f.m.opacity += (goal - f.m.opacity) * .12; }
  if (br) {
    bp += (1 - bp) * .07; if (bp > .999) bp = 1;
    const len = br.len * bp;
    br.g.rotation.y = (1 - bp) * 1.45;
    [br.tube, br.glow].forEach(m => { m.scale.y = Math.max(.001, len); m.position.x = len / 2; });
    br.meshes.forEach((m, k) => { m.visible = br.labels[k].x <= len + .01; m.scale.setScalar(k === br.on ? 1.45 : 1); });
    br.cap.visible = bp > .98;
    br.labels.forEach((b, k) => {
      wv.set(b.x, 0, 0); br.g.localToWorld(wv);
      if (!place(b.el, wv, W, H)) return;
      b.el.style.visibility = br.meshes[k].visible ? 'visible' : 'hidden'; b.el.classList.toggle('on', k === br.on);
    });
  }
  ren.render(sc, cam);
  drawSpur(W, H, dt);
  // station labels wrap to the width of one lane so neighbours don't overlap
  wv.set(Yl(0), y + 1, 0).project(cam); const lx = wv.x; wv.set(Yl(1), y + 1, 0).project(cam);
  const lane = (wv.x - lx) / 2 * W; box.style.setProperty('--lw', Math.max(90, lane - 22) + 'px');
  // on a narrow screen lanes are too close for titles: show them only for the selected line
  const narrow = lane < 100;
  for (const L of labels) {
    if (!place(L.el, L.p, W, H)) continue;
    let op = L.fixed ? 1 : clamp((13 - Math.abs(L.p.y - (y + 1))) / 4, 0, 1);
    if (L.e && selL && (!L.e.lines.includes(selL) || L.e === br.e)) op = 0;
    if (L.e && narrow && !selL) op = 0;
    L.el.style.opacity = op; L.el.style.visibility = op ? 'visible' : 'hidden';
  }
  requestAnimationFrame(frame);
}
requestAnimationFrame(frame);
