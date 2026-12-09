// Whotomadat: why things happen, drawn as a metro map.
// A topic (say, High inflation) is the main line running up the screen, today at the top.
// Each station on it is one reason, in time order. Opening a station grows that reason's own
// line at a right angle (across, then up, then across...), with its parts as stations, and so on
// with no depth limit. A reason with nothing left to break down ends in a line of its sources.

const $ = s => document.querySelector(s);
const esc = x => String(x ?? '').replace(/[&<>"']/g, c => '&#' + c.charCodeAt(0) + ';');
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const safeUrl = u => /^https:\/\//.test(u || '') ? u : null;
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
const NS = 'http://www.w3.org/2000/svg';

const map = $('#map'), world = $('#world'), rails = $('#rails'), lbls = $('#lbls'), card = $('#card'), crumbs = $('#crumbs');

// line colours by depth: the topic's own colour for the main line, then this cycle for branches
const PAL = ['#f2c200', '#14b8c4', '#ef8400', '#a77bff', '#76b900', '#3d8bff'];
const KIND = { cause: '#c2271d', policy: '#1d6fd6', event: '#7a4ad8', mechanism: '#0e8c96', response: '#2e8b2e', effect: '#c76a00', debate: '#6b7280', topic: '#17181a' };
const GT = 104, GV = 92, GH = 184;        // gaps: main line, vertical branches, horizontal branches

/* ---------- dates ---------- */
const MON = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
function fmtDate(s) {
  if (!s) return '';
  const [y, m, d] = String(s).split('-').map(Number);
  return m ? (d ? `${MON[m - 1]} ${d}, ${y}` : `${MON[m - 1]} ${y}`) : String(y);
}
const shortDate = s => { const [y, m] = String(s).split('-').map(Number); return m ? `${MON[m - 1]} ${y}` : String(y); };

/* ---------- data ---------- */
let index, topic, byId, path = [], fresh = null, cardOpen = false;
try { index = await (await fetch('data/topics.json')).json(); }
catch (err) { $('#loading').textContent = 'Could not load data/topics.json. Serve this folder over http (see README).'; throw err; }
const sel = $('#topic');
index.topics.forEach(t => { const o = document.createElement('option'); o.value = t.id; o.textContent = t.title + (t.place ? ' · ' + t.place : ''); sel.appendChild(o); });
sel.onchange = () => { location.hash = sel.value; };

async function loadTopic(id) {
  const meta = index.topics.find(t => t.id === id) || index.topics[0];
  const t = await (await fetch(meta.file)).json();
  byId = new Map();
  // give every node its parent, depth and time-sorted children; ids only need to be unique inside a topic
  (function prep(n, parent, depth) {
    n.parent = parent; n.depth = depth; byId.set(n.id, n);
    n.kids = (n.children || []).map((c, i) => [c, i]).sort((a, b) => String(a[0].date).localeCompare(String(b[0].date)) || a[1] - b[1]).map(x => x[0]);
    n.kids.forEach(k => prep(k, n, depth + 1));
  })(t, null, 0);
  topic = t; sel.value = t.id;
  $('#asof').textContent = 'Updated ' + fmtDate(t.asOf);
  document.title = t.title + ' · Whotomadat';
}

/* ---------- layout: where every visible station goes ---------- */
// Line at level L belongs to `owner` (the topic for L = 0, else path[L-1]).
// Even levels run vertically (time goes up), odd levels run to the right.
const lineColor = L => L === 0 ? topic.color : PAL[(L - 1) % PAL.length];
function layout() {
  const lines = [], pos = new Map();
  pos.set(topic, { x: 0, y: GT });
  const owners = [topic, ...path];
  owners.forEach((owner, L) => {
    const P = pos.get(owner), vert = L % 2 === 0, isSrc = !owner.kids.length && L > 0;
    const items = isSrc ? (owner.sources || []).map(s => ({ src: s })) : owner.kids;
    const gap = L === 0 ? GT : vert ? GV : GH;
    const stops = items.map((it, k) => {
      const q = vert ? { x: P.x, y: P.y - gap * (k + 1) } : { x: P.x + gap * (k + 1) + 30, y: P.y }   // +30 keeps the next vertical line's labels clear of this one's parent line;
      if (!it.src) pos.set(it, q);
      return { it, ...q };
    });
    lines.push({ L, owner, vert, isSrc, stops, P, color: lineColor(L) });
  });
  return { lines, pos };
}

/* ---------- drawing ---------- */
const el = (tag, attrs, parent) => { const e = document.createElementNS(NS, tag); for (const k in attrs) e.setAttribute(k, attrs[k]); parent && parent.appendChild(e); return e; };
let LAY;
function render() {
  rails.textContent = ''; lbls.textContent = '';
  LAY = layout();
  const gRails = el('g', {}, rails), gSt = el('g', {}, rails);
  const depthOpen = path.length;
  for (const ln of LAY.lines) {
    const { L, owner, vert, stops, P, color } = ln;
    const isNew = fresh === owner && !reduce;
    const last = stops.length ? stops[stops.length - 1] : P;
    const ext = L === 0 ? 70 : 46;
    const end = vert ? { x: last.x, y: last.y - ext } : { x: last.x + ext, y: last.y };
    const start = L === 0 ? { x: 0, y: GT + 34 } : P;
    const d = `M${start.x} ${start.y}L${end.x} ${end.y}`;
    const len = Math.hypot(end.x - start.x, end.y - start.y);
    for (const cls of ['glow', 'core']) {
      const p = el('path', { d, stroke: color, class: cls + (isNew ? ' grow' : '') }, gRails);
      if (isNew) { p.style.strokeDasharray = len; p.style.setProperty('--len', len); }
      if (cls === 'glow') p.style.filter = 'blur(4px)';
    }
    // terminus bar at the far end; the main line ends at Today
    const tk = vert ? `M${end.x - 14} ${end.y}L${end.x + 14} ${end.y}` : `M${end.x} ${end.y - 14}L${end.x} ${end.y + 14}`;
    if (L === 0) {
      el('path', { d: `M${end.x - 60} ${end.y}L${end.x + 60} ${end.y}`, class: 'today' }, gRails);
      label(`Today · ${esc(fmtDate(topic.asOf))}`, end.x - 60, end.y, 'now');
      el('path', { d: `M${start.x - 14} ${start.y}L${start.x + 14} ${start.y}`, stroke: color, class: 'tick' }, gRails);
      label(`${esc(topic.title)}<span>${esc(topic.question || '')}</span>`, start.x, start.y + 4, 'ttl');
    } else {
      const tp = el('path', { d: tk, stroke: color, class: 'tick' + (isNew ? ' grow' : '') }, gRails);
      if (isNew) { tp.style.strokeDasharray = 28; tp.style.setProperty('--len', 28); tp.style.animationDelay = '.55s'; }
    }
    stops.forEach((s, k) => {
      const delay = isNew ? (0.12 + 0.55 * (k + 1) / (stops.length + 1)) + 's' : '';
      const onPath = !s.it.src && path[L] === s.it;
      const dim = depthOpen > L && !onPath;                 // a station on a line that already has an open branch, not on the path
      const g = el('g', { class: 'st' + (s.it.src ? ' src' : '') + (onPath ? ' path' : '') + (onPath && L === depthOpen - 1 ? ' on' : '') + (dim ? ' dim' : ''),
        transform: `translate(${s.x} ${s.y})`, tabindex: 0, role: 'button' }, gSt);
      const gi = el('g', isNew ? { class: 'pop' } : {}, g);   // inner group so the pop-in scale doesn't replace the position
      if (delay) gi.style.animationDelay = delay;
      if (s.it.src) {
        el('rect', { x: -8, y: -8, width: 16, height: 16, rx: 3, stroke: color }, gi);
        g.setAttribute('aria-label', 'Source: ' + s.it.src.outlet + ', ' + s.it.src.title);
        g.dataset.url = safeUrl(s.it.src.url) || '';
      } else {
        el('circle', { r: 13, class: 'halo', stroke: color }, gi);
        el('circle', { r: 9, stroke: color }, gi);
        g.setAttribute('aria-label', s.it.title + (s.it.kids.length ? `, ${s.it.kids.length} parts` : ''));
        g.dataset.id = s.it.id;
      }
      // labels: left of vertical lines, under horizontal ones
      const side = vert ? 'L' : 'B';
      let lb;
      if (s.it.src) {
        const u = safeUrl(s.it.src.url);
        lb = label(`<span class="o">${esc(s.it.src.outlet)}</span><b>${esc(s.it.src.title)}</b>`, s.x, s.y, side + ' src', u ? 'a' : 'div');
        if (u) { lb.href = u; lb.target = '_blank'; lb.rel = 'noopener'; }
      } else {
        const n = s.it.kids.length;
        lb = label(`<i>${esc(shortDate(s.it.date))}</i><b>${esc(s.it.title)}</b>${n ? `<span class="n">${n}</span>` : ''}`, s.x, s.y, side + (onPath ? ' on' : '') + (dim ? ' dim' : ''));
        lb.dataset.id = s.it.id;
      }
      lb.style.setProperty('--c', color);
      if (isNew) { lb.classList.add('pop'); lb.style.animationDelay = delay; }
    });
  }
  fresh = null;
  renderCrumbs(); renderCard();
}
function label(html, x, y, cls, tag = 'div') {
  const d = document.createElement(tag); d.className = 'lb ' + cls; d.innerHTML = html;
  d.style.left = x + 'px'; d.style.top = y + 'px'; lbls.appendChild(d); return d;
}

/* ---------- breadcrumb ---------- */
function renderCrumbs() {
  crumbs.textContent = '';
  const add = (txt, color, fn) => {
    if (crumbs.childElementCount) { const s = document.createElement('span'); s.className = 'sep'; s.textContent = '›'; crumbs.appendChild(s); }
    const b = document.createElement('button'); b.type = 'button'; b.textContent = txt; b.style.setProperty('--c', color); b.onclick = fn; crumbs.appendChild(b);
  };
  add(topic.title, topic.color, () => go([]));
  path.forEach((n, i) => add(n.title, lineColor(i), () => go(path.slice(0, i + 1))));
}

/* ---------- detail card ---------- */
function renderCard() {
  const n = path[path.length - 1] || topic, isTopic = n === topic;
  const kids = n.kids || [];
  const when = isTopic ? [topic.place, 'since ' + shortDate(kids[0]?.date), topic.status].filter(Boolean).join(' · ')
    : fmtDate(n.date) + (n.end ? ' – ' + fmtDate(n.end) : '');
  let h = `<button type="button" class="x" aria-label="Hide details">×</button>
    <span class="kind" style="--k:${isTopic ? topic.color : KIND[n.kind] || '#555'}">${esc(isTopic ? 'Big picture' : n.kind)}</span>
    <p class="when">${esc(when)}</p><h2>${esc(n.title)}</h2>`;
  if (isTopic && topic.question) h += `<p><b>${esc(topic.question)}</b></p>`;
  h += `<p>${esc(n.summary)}</p>`;
  if (n.why) h += `<h3>Why it matters</h3><p>${esc(n.why)}</p>`;
  if (n.who && n.who.length) h += `<h3>Who's involved</h3><ul class="who">${n.who.map(w => `<li><b>${esc(w.name)}</b><span>${esc(w.role)}</span></li>`).join('')}</ul>`;
  if (kids.length) {
    h += `<h3>${isTopic ? 'Reasons on this line' : 'Breaks down into'} (${kids.length})</h3><div class="kids">${kids.map(k =>
      `<button type="button" data-id="${esc(k.id)}"><small>${esc(shortDate(k.date))}</small><span>${esc(k.title)}${k.kids.length ? ` <b>›</b>` : ''}</span></button>`).join('')}</div>`;
  } else if (!isTopic) h += `<h3>End of the line</h3><p class="tip">Nothing left to break down. The square stations on the map are its sources.</p>`;
  const srcs = n.sources || [];
  if (srcs.length) h += `<h3>Sources (${srcs.length})</h3><ul class="srcs">${srcs.map(s => {
    const u = safeUrl(s.url);
    return `<li><a ${u ? `href="${esc(u)}" target="_blank" rel="noopener"` : ''}><span class="o">${esc(s.outlet)}${s.date ? ' · ' + esc(fmtDate(s.date)) : ''}</span><b>${esc(s.title)}</b></a></li>`;
  }).join('')}</ul>`;
  if (!isTopic) h += `<button type="button" class="up">← Back to ${esc(n.parent === topic ? topic.title : n.parent.title)}</button>`;
  card.innerHTML = h;
  card.scrollTop = 0;
  card.querySelectorAll('.kids button').forEach(b => b.onclick = () => pick(byId.get(b.dataset.id)));
  card.querySelector('.x').onclick = () => { cardOpen = false; card.classList.remove('open'); };
  const up = card.querySelector('.up'); if (up) up.onclick = () => go(path.slice(0, -1));
  card.classList.toggle('open', cardOpen);
}

/* ---------- navigation ---------- */
function chainTo(n) { const c = []; for (let x = n; x && x !== topic; x = x.parent) c.unshift(x); return c; }
function pick(n) {
  if (!n) return;
  const i = path.indexOf(n);
  if (i >= 0 && i === path.length - 1) go(path.slice(0, -1));   // tapping the open station closes it
  else if (i >= 0) go(path.slice(0, i + 1));                // tapping one further back collapses to it
  else { fresh = n; go(chainTo(n)); }
}
function go(p, { quiet } = {}) {
  path = p; cardOpen = path.length > 0;
  render();
  focus(path[path.length - 1] || null, quiet);
  const h = '#' + [topic.id, ...path.map(n => n.id)].join('/');
  if (location.hash !== h) history.replaceState(null, '', h);
}

/* ---------- camera ---------- */
let cam = { x: 0, y: 0, s: 1 }, goal = null;
function view() {
  const W = map.clientWidth, H = map.clientHeight, narrow = W <= 760;
  const cw = narrow ? 0 : 380 + 24;
  const bottom = narrow && cardOpen ? H * .46 + 16 : 0;
  return { l: 16, t: 52, r: W - cw - 16, b: H - bottom - 16, narrow };
}
function apply() { world.style.transform = `translate(${cam.x}px,${cam.y}px) scale(${cam.s})`; }
function boxOf(owner) {
  const ln = LAY.lines.find(l => l.owner === owner); if (!ln) return null;
  const P = ln.P, last = ln.stops.length ? ln.stops[ln.stops.length - 1] : P;
  return ln.vert ? { x0: P.x - 214, y0: last.y - 60, x1: P.x + 40, y1: P.y + 40, anchor: 'bottom' }
    : { x0: P.x - 30, y0: P.y - 40, x1: last.x + 100, y1: P.y + 96, anchor: 'left' };
}
function focus(n, instant) {
  const v = view(), vw = v.r - v.l, vh = v.b - v.t;
  let s, x, y;
  if (!n) {   // the main line: show its most recent stations under Today
    s = v.narrow ? .8 : 1;
    const top = -(topic.kids.length - 1) * GT - 70;
    x = v.l + 250 * s; y = v.t + 50 - top * s;
  } else {
    const b = boxOf(n), bw = b.x1 - b.x0, bh = b.y1 - b.y0;
    s = clamp(Math.min(vw / bw, vh / bh), v.narrow ? .78 : .7, 1.1);
    x = v.l + (vw - bw * s) / 2 - b.x0 * s; y = v.t + (vh - bh * s) / 2 - b.y0 * s;
    if (bw * s > vw) x = v.l + 10 - b.x0 * s;        // too wide: keep the start of the branch in view
    if (bh * s > vh) y = v.b - 10 - b.y1 * s;        // too tall: keep its foot in view
  }
  goal = { x, y, s };
  if (instant || reduce) { cam = { ...goal }; goal = null; apply(); }
}
function tick() {
  if (goal) {
    const k = .14;
    cam.x += (goal.x - cam.x) * k; cam.y += (goal.y - cam.y) * k; cam.s += (goal.s - cam.s) * k;
    if (Math.abs(goal.x - cam.x) + Math.abs(goal.y - cam.y) + Math.abs(goal.s - cam.s) * 100 < .3) { cam = { ...goal }; goal = null; }
    apply();
  }
  requestAnimationFrame(tick);
}
function zoomAt(f, px, py) {
  const s = clamp(cam.s * f, .3, 2.2); f = s / cam.s;
  cam.x = px - (px - cam.x) * f; cam.y = py - (py - cam.y) * f; cam.s = s; goal = null; apply();
}

/* ---------- input ---------- */
let drag = null, moved = false;
const pts = new Map();
map.addEventListener('pointerdown', ev => {
  if (ev.target.closest('.card,.crumbs,.zoom,.pick')) return;
  pts.set(ev.pointerId, [ev.clientX, ev.clientY]);
  drag = { x: ev.clientX, y: ev.clientY, cx: cam.x, cy: cam.y, d: null }; moved = false; goal = null;
  if (pts.size === 2) { const [a, b] = [...pts.values()]; drag.d = Math.hypot(a[0] - b[0], a[1] - b[1]); drag.s = cam.s; }
});
map.addEventListener('pointermove', ev => {
  if (!drag || !pts.has(ev.pointerId)) return;
  pts.set(ev.pointerId, [ev.clientX, ev.clientY]);
  if (pts.size === 2 && drag.d) {           // pinch to zoom
    const [a, b] = [...pts.values()], r = map.getBoundingClientRect();
    zoomAt(drag.s * Math.hypot(a[0] - b[0], a[1] - b[1]) / drag.d / cam.s, (a[0] + b[0]) / 2 - r.left, (a[1] + b[1]) / 2 - r.top);
    moved = true; return;
  }
  const dx = ev.clientX - drag.x, dy = ev.clientY - drag.y;
  if (!moved && Math.hypot(dx, dy) < 6) return;
  if (!moved) { moved = true; map.setPointerCapture(ev.pointerId); map.classList.add('drag'); }
  cam.x = drag.cx + dx; cam.y = drag.cy + dy; apply();
});
const up = ev => { pts.delete(ev.pointerId); if (!pts.size) { drag = null; map.classList.remove('drag'); } };
map.addEventListener('pointerup', up); map.addEventListener('pointercancel', up);
map.addEventListener('click', ev => {
  if (moved) { ev.preventDefault(); ev.stopPropagation(); moved = false; return; }
  const t = ev.target.closest('[data-id],[data-url]');
  if (!t || !t.closest('.world')) return;
  if (t.dataset.url !== undefined && t.tagName === 'g') { if (t.dataset.url) open(t.dataset.url, '_blank', 'noopener'); return; }
  if (t.dataset.id) pick(byId.get(t.dataset.id));
}, true);
map.addEventListener('wheel', ev => {
  if (ev.target.closest('.card')) return;
  ev.preventDefault(); goal = null;
  const r = map.getBoundingClientRect();
  if (ev.ctrlKey || ev.metaKey) zoomAt(Math.exp(-ev.deltaY * .01), ev.clientX - r.left, ev.clientY - r.top);
  else { cam.x -= ev.shiftKey ? ev.deltaY : ev.deltaX; cam.y -= ev.shiftKey ? 0 : ev.deltaY; apply(); }
}, { passive: false });
rails.addEventListener('keydown', ev => {
  const g = ev.target.closest('.st'); if (!g || (ev.key !== 'Enter' && ev.key !== ' ')) return;
  ev.preventDefault();
  if (g.dataset.url) open(g.dataset.url, '_blank', 'noopener'); else if (g.dataset.id) pick(byId.get(g.dataset.id));
});
addEventListener('keydown', ev => { if (ev.key === 'Escape' && path.length) go(path.slice(0, -1)); });
const centre = () => { const v = view(); return [(v.l + v.r) / 2, (v.t + v.b) / 2]; };
$('#zin').onclick = () => zoomAt(1.25, ...centre());
$('#zout').onclick = () => zoomAt(.8, ...centre());
$('#zfit').onclick = () => focus(path[path.length - 1] || null);
new ResizeObserver(() => topic && LAY && focus(path[path.length - 1] || null, true)).observe(map);

/* ---------- start: #topic/node/node... opens that path ---------- */
async function fromHash() {
  const [tid, ...ids] = decodeURIComponent(location.hash.slice(1)).split('/').filter(Boolean);
  if (!topic || (tid && tid !== topic.id)) await loadTopic(tid || index.topics[0].id);
  const last = ids.length ? byId.get(ids[ids.length - 1]) : null;
  go(last ? chainTo(last) : [], { quiet: true });
  focus(path[path.length - 1] || null, true);
}
addEventListener('hashchange', fromHash);
await fromHash();
$('#loading').hidden = true;
requestAnimationFrame(tick);
