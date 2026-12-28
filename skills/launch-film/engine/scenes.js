'use strict';
/* One function per scene kind: K.kind(spec, c) builds the DOM once and returns
   { need, draw(t, T), cues, words, hit?, out?, in?, solid?, mark?, settle?, arrange?, energy? }.
   Local time 0 is c.lead seconds before the cut. c.beat is one beat of the music. */
const K = {};
const base = () => Math.min(H, W * (P ? 1 : .72));
const place = (b, x, y, ax = .5, ay = .5) => { const e = b.el || b, r = e.getBoundingClientRect(); e.style.left = x - r.width * ax + 'px'; e.style.top = y - r.height * ay + 'px'; b.box = { x: x - r.width * ax, y: y - r.height * ay, w: r.width, h: r.height, cx: x + r.width * (.5 - ax), cy: y + r.height * (.5 - ay) }; return b; };
const box = (e, x, y, w, hh) => { Object.assign(e.style, { left: x + 'px', top: y + 'px', width: w + 'px', height: hh + 'px' }); return e; };
const sizeOf = n => base() * (n <= 2 ? .19 : n <= 4 ? .145 : n <= 7 ? .112 : n <= 11 ? .088 : .07);
/* "icon:Title", "Title" or {icon, title, text, img} */
const item = q => { if (typeof q !== 'string') return q; const m = /^(brand:[a-z0-9.-]+|[a-z][a-z0-9-]*):?(.*)$/.exec(q); return m && (m[1] in FILM.icons) && (q[m[1].length] === ':' || q === m[1] && q.startsWith('brand:')) ? { icon: m[1], title: m[2] } : { title: q }; };
/* a card with its own colour: a state, a plan, another brand */
const dress = (q, c) => q.accent ? { ...c, T: tones(q.accent, film.look.warm || FILM.brief.warm, null, film.look.own)[c.tone] } : c, faceVars = T => Object.fromEntries(Object.entries(toneVars(T)).filter(([k]) => /^--(f-|card)/.test(k)));
/* the line above a picture scene */
function topline(c, str, y = H * (P ? .15 : .135)) {
  if (!str) return null;
  const b = caption(str, c), n = countWords(str); c.cam.append(b.el); b.place(base() * (n > 9 ? .056 : .068), W * (P ? .86 : .78), H * .17); place(b, W / 2, y); b.time(0); b.n = n; return b;
}
/* the fattest solid spot of a word, in frame pixels: the camera can dive into it */
function solidSpot(w) {
  const e = w.i, cs = getComputedStyle(e), S = 180, k = S / parseFloat(cs.fontSize), cv = h('canvas', { width: 1600, height: 300 }), g = cv.getContext('2d', { willReadFrequently: true });
  g.font = `${cs.fontStyle} ${cs.fontWeight} ${S}px ${cs.fontFamily}`; g.letterSpacing = parseFloat(cs.letterSpacing || 0) * k + 'px'; g.fillText(w.tok.s, 20, 210);
  const m = g.measureText(w.tok.s), d = g.getImageData(0, 0, 1600, 300).data, D = new Float32Array(1600 * 300); let best = [0, 0, 0];
  for (let y = 1; y < 300; y++) for (let x = 1; x < 1599; x++) { const i = y * 1600 + x; if (d[i * 4 + 3] > 128) D[i] = 1 + Math.min(D[i - 1], D[i - 1600], D[i - 1601] + .41, D[i - 1599] + .41); }
  for (let y = 298; y > 0; y--) for (let x = 1598; x > 0; x--) { const i = y * 1600 + x; if (D[i]) { D[i] = Math.min(D[i], 1 + D[i + 1], 1 + D[i + 1600], 1.41 + D[i + 1601], 1.41 + D[i + 1599]); if (D[i] > best[0]) best = [D[i], x, y]; } }
  const r = e.getBoundingClientRect(), q = r.width / (m.width || 1), lh = parseFloat(cs.lineHeight) * k, up = (lh - m.fontBoundingBoxAscent - m.fontBoundingBoxDescent) / 2 + m.fontBoundingBoxAscent;
  return { x: r.left + (best[1] - 20) * q, y: r.top + (up + best[2] - 210) * q, r: best[0] * q };
}

/* ---- words ---- */
K.say = (s, c) => {
  const list = [].concat(s.say), n0 = countWords(list[0]), fx0 = s.fx || c.film.fx, fx = fx0 === 'rise' && /\(\(|\[\[/.test(list.join(' ')) ? 'blur' : fx0, one = list.length === 1;
  const lay = s.style || (one && n0 >= 4 && n0 <= 11 && !s.sub ? c.fresh('lay', P ? ['center', 'follow'] : ['center', 'follow', 'left']) : c.fresh('lay', ['center', 'center2']));
  const B = list.map(str => {
    const n = countWords(str), b = text(str, { letters: wantsLetters(fx), cls: (lay === 'left' ? 'left.' : '') + 'fx-' + fx }); c.cam.append(b.el); b.n = n;
    const big = lay === 'follow' ? base() * (P ? .15 : .2) : sizeOf(n) * (lay === 'left' ? 1.06 : 1);
    b.em = fit(b.el, big, lay === 'follow' ? big * (P ? 5.6 : 9.6) : W * (P ? .86 : lay === 'left' ? .72 : .8), H * (lay === 'follow' ? 2 : .62)); measureSlots(b);
    place(b, lay === 'left' ? W * .085 : W / 2, H * (s.sub ? .45 : .5), lay === 'left' ? 0 : .5); return b;
  });
  const sub = s.sub && (() => { const b = caption(s.sub, c, { cls: 'sub', fx: 'blur' }); c.cam.append(b.el); b.place(base() * .038, W * (P ? .8 : .56), H * .16); place(b, W / 2, B[0].box.y + B[0].box.h + 34 * U, .5, 0); return b; })();
  let t = 0; const cu = [];
  B.forEach((b, i) => {
    wordTimes(b.words, c.beat, t, undefined, i ? 0 : c.lead); b.from = t; b.done = Math.max(b.words[b.n0 = b.words.length - 1].at + .34, slotTime(b, c.beat));
    b.words.forEach(w => { if (w.tok.k === 'pill') cu.push([w.at, 'pop', -17, { rate: 1 + .06 * i }]); if (w.col) w.tok.opts.slice(1).forEach((_, k) => cu.push([w.at + .35 + (k + 1) * Math.max(c.beat * 2, .8), 'tick2', -20])); if (w.bar || w.strike) cu.push([w.at + .1, 'whoosh3', -25]); });
    if (i < B.length - 1) { const len = Math.max(b.done - t + .45, readTime(b.n)); t = c.lead + Math.ceil((t + len - c.lead) / (c.beat / 2)) * (c.beat / 2); b.until = t - .16; }
  });
  const L = B[B.length - 1]; if (sub) { sub.time(L.done - .1); }
  const hold = lay === 'follow' ? 1.35 : clamp(readTime(L.n) - (L.done - L.from) + .35, .6, 1.4), end = (sub ? sub.done + .7 : L.done + hold);
  const acc = L.words.filter(w => w.tok.acc || w.tok.ital), dim = acc.length && acc.length < L.words.length && lay !== 'follow' && !sub && rand(c.key, 'dim') < .4, push = rand(c.key, 'push') < .5;
  const keys = [[-1, lay === 'follow' ? { ...mid(L.words[0]), z: 1 } : { z: push ? 1 : 1.07 }]];
  if (lay === 'follow') { for (const w of L.words.slice(1)) keys.push([w.at - .1, { ...mid(w), z: 1 }, 1.35]); keys.push([L.done + .02, { x: L.box.cx, y: L.box.cy, z: Math.min(1, W * (P ? .88 : .8) / L.box.w, H * .62 / L.box.h) }, 1.1]); }
  else keys.push([.02, { z: push ? 1.05 : 1 }, .5]);
  function mid(w) { const r = w.el.getBoundingClientRect(); return { x: r.left + r.width / 2, y: r.top + r.height / 2 }; }
  const diveWord = acc.filter(w => w.tok.k === 'w' && !w.tok.mark).sort((a, b) => b.n - a.n)[0];
  return {
    need: end, words: list.reduce((a, x) => a + countWords(x), 0) + (sub ? countWords(s.sub) : 0), cues: cu, energy: .8, solid: diveWord && one ? () => solidSpot(diveWord) : null,
    draw(t, T) {
      aim(c.cam, camera(t, keys, T, { drift: lay === 'follow' ? .02 : .04 }));
      B.forEach(b => { const on = t >= b.from - .05 && t < (b.until ?? 1e9) + .22; b.el.style.display = on ? '' : 'none'; if (on) playText(b, t, fx, b.em, b.until ? t - b.until : -1, c.beat); });
      if (sub) sub.play(t);
      if (dim) { const p = E.io(seg(t, L.done + .05, L.done + .5)); for (const w of L.words) if (!acc.includes(w)) w.i.style.opacity = f2(+w.i.style.opacity * (1 - .7 * p)); }
    },
  };
};

/* one phrase per beat, hard cuts, changing ground */
K.beat = (s, c) => {
  const order = [c.T, c.T.set.accent, c.T.dark ? c.T.set.light : c.T.set.dark, c.T], sl = s.beat.map((str, i) => {
    const T = order[i % 3], e = h('div', { style: { position: 'absolute', inset: 0, background: T.bg, color: T.ink, '--a': T.a, '--a2': T.a2, '--onA': T.onA, '--ink': T.ink, '--card': T.card, '--line': T.line, '--bg': T.bg } }), b = text(str); c.wrap.append(e); e.append(b.el);
    b.em = fit(b.el, base() * (countWords(str) <= 2 ? .27 : .17), W * .86, H * .74); measureSlots(b); place(b, W / 2, H / 2); return { e, b, T, n: countWords(str) };
  });
  let t = c.lead; for (const q of sl) { q.at = t; t += c.beat * (q.n <= 2 && c.beat > .42 ? 1 : 2) * (s.pace || 1); q.end = t; }
  if (c.vo) { const at = c.cue(s.beat); sl.forEach((q, i) => { q.at = at(i); q.end = i < sl.length - 1 ? at(i + 1) : t; }); t = c.v0 + c.vo.dur; }
  sl[0].at = -1; sl[sl.length - 1].end = 1e9; const end = t + c.beat * .5;
  return {
    need: end, words: 0, energy: 2, under: t => sl.find(q => t < q.end).T, cues: sl.map((q, i) => [Math.max(q.at, c.lead), i % 2 ? 'thud' : 'impact', -17]),
    draw(t) { aim(c.cam, { x: W / 2, y: H / 2, z: 1 }); sl.forEach((q, i) => { const on = t >= q.at && t < q.end; q.e.style.display = on ? '' : 'none'; if (!on) return; const u = t - Math.max(q.at, 0), p = E.expo(seg(u, 0, .34)); set(q.b.el, { s: (i % 2 ? .9 + .1 * p : 1.16 - .16 * p) * (1 + .035 * Math.min(u, 2.5)), r: (i % 2 ? 1 : -1) * 1.6 * (1 - p) }); }); },
  };
};

/* a number that rolls to its value */
K.count = (s, c) => {
  const val = String(s.count), pct = /^\s*(\d+(?:\.\d+)?)\s*%$/.exec(val), num = h('div.num.t', { 'data-t': 1 }), D = []; c.cam.append(num); let k = 0;
  for (const ch of val) if (/\d/.test(ch)) { const turns = 1 + Math.min(k, 2), R = turns * 10 + +ch, col = h('span.dig', null, [...Array(R + 1)].map((_, j) => h('span', { text: j % 10 }))); num.append(col); D.push({ col, R, k: k++ }); } else num.append(h('span', { text: ch }));
  D.forEach(d => d.col.querySelectorAll('span').forEach((e, j) => { e.style.position = j ? 'absolute' : 'relative'; e.style.top = j ? j * 100 + '%' : 0; e.style.left = 0; }));
  const size = base() * (pct ? .2 : val.length <= 3 ? .4 : .32); num.style.maxWidth = 'none'; num.style.fontSize = size + 'px'; const w0 = num.getBoundingClientRect().width, fs = Math.min(size, size * (pct ? base() * .42 : W * (val.length > 7 ? .76 : .84)) / w0); num.style.fontSize = fs + 'px'; D.forEach(d => { d.w0 = d.col.getBoundingClientRect().width; d.w1 = d.w0 + d.col.lastChild.getBoundingClientRect().width - d.col.firstChild.getBoundingClientRect().width; }); D.forEach(d => d.col.style.width = f2(d.w1) + 'px');   // figures of a serif have different widths
  const cy = H * (pct ? .44 : .42); place(num, W / 2, cy); const lab = s.label && caption(s.label, c, { cls: 'cap' }); if (lab) { c.cam.append(lab.el); lab.place(base() * .062, W * (P ? .84 : .66), H * .2); place(lab, W / 2, cy + (pct ? base() * .33 : fs * .62) + 26 * U, .5, 0); lab.time(c.lead + c.beat); }
  const r = base() * .27, len = TAU * r, rg = pct && svg('svg', { viewBox: `${-r * 1.2} ${-r * 1.2} ${r * 2.4} ${r * 2.4}`, style: `position:absolute;left:${W / 2 - r * 1.2}px;top:${cy - r * 1.2}px;width:${r * 2.4}px;height:${r * 2.4}px;transform:rotate(-90deg)` }, svg('circle', { r, fill: 'none', stroke: c.T.line, 'stroke-width': 26 * U }), svg('circle', { r, fill: 'none', stroke: c.T.a, 'stroke-width': 26 * U, 'stroke-linecap': 'round', 'stroke-dasharray': len }));
  if (rg) c.cam.prepend(rg);
  const nT = 61, ticks = pct ? [] : [...Array(nT)].map((_, i) => { const e = h('div', { style: { width: 4 * U, height: (i % 10 ? 22 : 40) * U, background: c.T.faint, left: W / 2 + (i - (nT - 1) / 2) * 17 * U, top: cy - fs * .62 - 40 * U, borderRadius: '9px' } }); if (17 * U * nT < W * .95) c.cam.append(e); return e; });
  const t1 = c.vo ? Math.max(c.lead + .7, c.cue([val])(0) + .35) : c.lead + c.beat * 3, dur = d => t1 - .1 * (D.length - 1 - d.k) - .05, end = Math.max(t1 + .9, lab ? lab.done + .7 : 0);
  return {
    need: end, words: countWords(s.label || '') + 1, energy: 1.5, cues: [...Array(9)].map((_, i) => [.05 + (t1 - .1) * (i / 9) ** 1.5, 'tick', -23]).concat([[t1, 'impact', -15]]),
    draw(t, T) {
      const p0 = E.out5(seg(t, -.05, t1)); aim(c.cam, camera(t, [[-1, { z: 1.12 }], [t1 - .1, { z: 1 }, 1.4]], T));
      for (const d of D) { const p = E.out5(seg(t, -.1 + d.k * .03, dur(d))), e = d.col.firstChild; [...d.col.children].forEach((x, j) => { x.style.transform = `translateY(${f2(-d.R * p)}em)`; x.style.visibility = Math.abs(j - d.R * p) < 1.2 ? '' : 'hidden'; }); if (Math.abs(d.w0 - d.w1) > 1) d.col.style.width = f2(lerp(d.w0, d.w1, clamp(d.R * p - d.R + 1))) + 'px'; if (p < 1) { put.push(e); extraSpeed = Math.max(extraSpeed, Math.abs(d.R * fs * (E.out5(seg(t + 1 / film.fps, -.1 + d.k * .03, dur(d))) - p))); } }
      set(num, { s: .92 + .08 * E.expo(seg(t, 0, .5)) + .035 * Math.exp(-9 * Math.max(0, t - t1)) * (t > t1), o: seg(t, 0, .1) });
      if (film.fx === 'neon') { const hot = 100 * (1 - E.io(seg(t, t1 - .25, t1 + .7))); num.style.color = `color-mix(in oklch, var(--hot) ${f2(hot)}%, var(--a))`; num.style.textShadow = hot > 1 ? `0 0 ${f2(fs * .2)}px color-mix(in srgb, var(--hot) ${f2(hot * .7)}%, transparent)` : ''; }
      if (rg) rg.children[1].style.strokeDashoffset = f2(len * (1 - Math.min(1, +pct[1] / 100) * p0)); ticks.forEach((e, i) => { const on = i / nT <= p0; e.style.background = on ? c.T.a : c.T.faint; e.style.transform = `scaleY(${f2(1 + 1.1 * Math.exp(-Math.abs(i / nT - p0) * 22) * (p0 < .999))})`; e.style.opacity = f2(seg(t, i * .004, i * .004 + .15)); });
      lab?.play(t);
    },
  };
};

/* fixed words + a wheel of changing words */
K.roll = (s, c) => {
  const L = s.say ? text(s.say) : null, items = s.roll, n = items.length, col = h('div', { style: { textAlign: P || !L ? 'center' : 'left', color: c.T.ink, fontWeight: 'var(--wt)', letterSpacing: 'var(--ls)', lineHeight: 1.08 } }), rows = items.map(x => { const e = h('div', { text: x.replace(/[*_]/g, ''), style: { width: 'max-content', position: 'absolute', transformOrigin: P || !L ? '50% 50%' : '0 50%' } }); col.append(e); return e; });
  c.cam.append(col); if (L) c.cam.append(L.el); let fs = base() * (P ? .115 : .13); const set1 = () => { col.style.fontSize = fs + 'px'; if (L) { L.el.style.fontSize = fs + 'px'; } };
  set1(); const wide = Math.max(...rows.map(r => r.getBoundingClientRect().width)), lw = L ? L.el.getBoundingClientRect().width : 0, tot = P || !L ? Math.max(wide, lw) : wide + lw + fs * .3; fs = Math.min(fs, fs * W * .86 / tot); set1();
  const k = fs / (base() * (P ? .115 : .13)), W1 = wide * k, L1 = lw * k, x0 = P || !L ? W / 2 : (W - (W1 + L1 + fs * .28)) / 2, cy = H * (P && L ? .56 : .5), lh = fs * 1.2;
  if (L) { place(L, P ? W / 2 : x0, P ? cy - lh * 1.9 : cy, P ? .5 : 0); wordTimes(L.words, c.beat, 0, 1, c.lead); }
  const cx = P || !L ? W / 2 : x0 + L1 + fs * .28; rows.forEach(r => { const q = r.getBoundingClientRect(); r.style.left = (P || !L ? cx - q.width / 2 : cx) + 'px'; r.style.top = cy - q.height / 2 + 'px'; }); col.style.left = col.style.top = 0;
  const step = c.beat * (c.beat > .42 ? 1 : 2), at = c.cue(s.roll, i => c.lead + c.beat + i * step), end = at(n - 1) + 1.15;
  return {
    need: end, words: countWords(s.say || '') + n, energy: 1.3, cues: rows.slice(1).map((_, i) => [at(i + 1), 'tick2', -17]), settle: () => end - .2,
    draw(t, T) {
      let pos = 0; for (let i = 1; i < n; i++) pos += spring(t - at(i) + .06, 2.6, .72); const a = E.expo(seg(t, .1, .7)); aim(c.cam, camera(t, [[-1, { z: 1.06 }], [0, { z: 1 }, .6]], T)); if (L) playText(L, t, film.fx2, fs);
      rows.forEach((r, i) => { let d = i - pos; if (n > 3) d = ((d + n / 2) % n + n) % n - n / 2; const f = clamp(1 - Math.abs(d)); set(r, { y: (d * lh + (1 - a) * lh * 1.4), s: .84 + .16 * f, o: a * clamp(.34 + .66 * f - Math.max(0, Math.abs(d) - 1) * .3), b: Math.min(5, Math.abs(d) * 1.1) * U }); r.style.color = f > .5 ? 'var(--a)' : 'var(--ink)'; r.dataset.bleed = 1; });
    },
  };
};

/* ---- a prompt being typed ---- */
K.prompt = (s, c) => {
  const cap = topline(c, s.say, H * (P ? .2 : .19)), fs = (P ? 46 : 44) * U, bw = Math.min(W * .88, 1240 * U), padX = 46 * U, chars = glyphs(String(s.prompt)), steps = s.then || [];
  const txt = h('div.txt', { style: { fontSize: fs, left: padX, right: padX, top: 40 * U }, 'data-t': 1 }), sp = chars.map(ch => { const e = h('span', { text: ch }); txt.append(e); return e; }), caret = h('div.caret', { style: { position: 'absolute', fontSize: fs, margin: 0 } });
  const btn = h('div.btn', { style: { fontSize: 32 * U, position: 'absolute', right: 26 * U, bottom: 24 * U } }, s.button ? h('span', { text: s.button }) : null, icon('arrow-up')); if (!s.button) Object.assign(btn.style, { padding: 0, width: 76 * U + 'px', height: 76 * U + 'px' });
  const tools = ['plus', 'paperclip', 'mic'].map((q, i) => h('div.sq', { style: { position: 'absolute', left: (30 + i * 72) * U, bottom: 28 * U, width: 62 * U, height: 62 * U } }, icon(q, 34 * U)));
  const inn = h('div.inner', null, txt, caret, btn, tools), bx = h('div.card.prompt', null, inn); c.cam.append(bx); box(bx, (W - bw) / 2, 0, bw, 100 * U); const th = txt.getBoundingClientRect().height, bh = th + 40 * U + 132 * U, by = H * (cap ? .56 : .5) - bh / 2; box(bx, (W - bw) / 2, by, bw, bh);
  const R = sp.map(e => { const r = e.getBoundingClientRect(); return { x: r.right, y: r.top + r.height / 2, h: r.height }; }), br = bx.getBoundingClientRect(), x0 = (W - bw) / 2 + padX, cps = clamp(chars.length / 2.1, 20, 58);
  let t = c.lead + .1; const at = chars.map((ch, i) => { const q = t; t += (1 / cps) * (ch === ' ' ? .7 : /[,.]/.test(ch) ? 3 : .75 + .5 * rand(c.key, i)); return q; }), typed = t;
  const rowH = 74 * U, rows = steps.map((x, i) => { const spn = h('div', { style: { width: 40 * U, height: 40 * U, position: 'relative' } }), ck = icon('check', 34 * U, 3), e = h('div.row.t.cap', { style: { fontSize: 38 * U, gap: 22 * U, textAlign: 'left', color: 'var(--ink)' } }, spn, h('span', { text: x })); ck.style.cssText += `;position:absolute;left:${3 * U}px;top:${3 * U}px;color:var(--a)`; const ar = svg('svg', { viewBox: '0 0 40 40', style: 'position:absolute;inset:0;width:100%;height:100%' }, svg('circle', { cx: 20, cy: 20, r: 15, fill: 'none', stroke: c.T.a, 'stroke-width': 4.5, 'stroke-linecap': 'round', 'stroke-dasharray': '38 200' })); spn.append(ar, ck); c.cam.append(e); return { e, ck, ar }; });
  const cur = cursor(c), bc = rectIn(btn, c.cam), z0 = P ? 1.75 : 2.35; let click = 0, st = [], lift = steps.length ? (steps.length * rowH + 40 * U) / 2 : 0;
  rows.forEach((r, i) => { r.e.style.left = (W - bw) / 2 + 16 * U + 'px'; r.e.style.top = by - lift + bh + 44 * U + i * rowH + 'px'; });
  const zoomAt = i => { const q = R[Math.max(0, Math.min(R.length - 1, i))]; return { x: clamp(q.x + 90 * U, x0 + W / z0 / 2 - 90 * U, 1e9), y: q.y + 24 * U, z: z0 }; };
  const nK = 7, keys = [[-1, zoomAt(0)]]; for (let k = 1; k <= nK; k++) { const i = Math.floor(chars.length * .72 * k / nK); keys.push([at[i] - .12, zoomAt(i), 1.1]); } keys.push([at[Math.floor(chars.length * .74)], { x: W / 2, y: H / 2, z: cap || P ? 1 : 1.12 }, .8]);
  const out = {
    need: typed + .75 + (steps.length ? steps.length * c.beat * 1.5 + .35 : .3), words: Math.round(countWords(s.prompt) * .4), hit: steps.length ? null : btn, out: steps.length ? null : bx, in: bx, energy: 1,
    arrange(T) { click = steps.length ? typed + .62 : T - .24; st = steps.map((_, i) => click + .3 + i * c.beat * 1.5); keys.length = nK + 2; },
    cues: () => [...at.filter((_, i) => i % 2 === 0).map((q, i) => [q, 'tick', -27 - 3 * rand(c.key, i, 'v'), { rate: .8 + .3 * rand(c.key, i, 'r') }]), [click, 'click', -11], ...st.map((q, i) => [q + c.beat * 1.1, 'pop2', -19, { rate: 1 + i * .08 }])],
    draw(t, T) {
      const pr = E.out(seg(t, click - .02, click + .05)) * (1 - spring(t - click - .05, 3, .7)); aim(c.cam, camera(t, keys, T, { drift: .02 })); out.z = 1;
      const go = steps.length ? spring(t - click - .12, 1.5, 1) : 0; set(bx, { s: (1 - .012 * pr) * (1 - .06 * go), y: -lift * go, o: 1 - .0 * go });
      let k = 0; while (k < at.length && at[k] <= t + STILL) k++; sp.forEach((e, i) => { e.style.opacity = i < k ? 1 : 0; });
      const q = k ? R[k - 1] : { x: x0, y: R[0].y, h: R[0].h }; Object.assign(caret.style, { left: q.x - (W - bw) / 2 + 3 * U + 'px', top: q.y - by - fs * .58 + 'px', height: fs * 1.16 + 'px', opacity: t < typed + .1 || (t * 1.9) % 1 < .55 ? 1 : 0 });
      set(btn, { s: 1 - .1 * pr }); btn.style.filter = pr > .02 ? `brightness(${f2(1 + .25 * pr)})` : k < chars.length * .1 ? 'saturate(.2) opacity(.6)' : '';
      cur(t, [{ t: typed - .55, x: W * .78, y: H * 1.06 }, { t: click - .1, x: bc.cx + 6 * U, y: bc.cy + 8 * U, click: 0 }, { t: click - .06, x: bc.cx + 6 * U, y: bc.cy + 8 * U, click: 1 }, ...(steps.length ? [{ t: click + 1.1, x: W * .9, y: H * 1.12 }] : [])]);
      rows.forEach((r, i) => { const u = t - st[i], d = u - c.beat * 1.1; set(r.e, { y: 26 * U * (1 - spring(u, 2, .9)), o: seg(u, 0, .16) }); r.ar.style.transform = `rotate(${f2(u * 420)}deg)`; r.ar.style.opacity = d > 0 ? 0 : 1; drawIcon(r.ck, E.out(seg(d, 0, .22))); r.e.lastChild.style.opacity = f2(d > 0 && i < rows.length - 1 ? 1 - .45 * seg(d, .1, .4) : 1); });
      cap?.play(t);
    },
  };
  return out;
};

/* ---- the real product: a screenshot in a browser or phone ---- */
K.screen = (s, c) => {
  const sh = FILM.shots[s.screen], phone = s.frame ? s.frame === 'phone' : sh.w < sh.h * .72 && sh.w < 600, cap = topline(c, s.say), cs = 4.6 * 10 * U, bleed = !phone && !P;
  const top = cap ? cap.box.y + cap.box.h + 46 * U : 0, fw = phone ? Math.min(W * .62, 470 * U * (P ? 1.35 : 1)) : P ? W * .92 : Math.min(W * .92, (cap ? 1400 : 1500) * U), full = phone ? fw * 2.08 : cs + fw * Math.min(sh.h / sh.w, P ? 1.05 : .62), fx = (W - fw) / 2, fy = cap ? top : (H - full) / 2, fh = full;
  const im = h('img', { src: sh.src }), view = h('div.view', null, im), inn = h('div.inner', { style: { overflow: 'hidden' } }), fr = h(phone ? 'div.phone' : 'div.browser', null, inn);
  if (phone) inn.append(view, h('div.island')); else inn.append(h('div.chrome', null, h('i'), h('i'), h('i'), h('div.url', null, icon('lock'), h('span', { text: s.url || sh.url || FILM.brief.url || '' }))), view);
  c.cam.append(fr); box(fr, fx, fy, fw, fh); if (phone && P) fr.style.fontSize = '1em';
  const pad = phone ? 12 * U : 0, vw = fw - pad * 2, k = vw / sh.w, vy = phone ? pad : cs, vh = fh - vy - pad, maxS = Math.max(0, sh.h * k - vh), notes = [];
  const find = q => { const l = q.toLowerCase().trim(), hit = (sh.texts || []).filter(x => x.t.toLowerCase().includes(l)).sort((a, b) => a.t.length - b.t.length || a.y - b.y)[0]; if (!hit) notes.push(`"${q}" is not on the picture "${s.screen}"`); return hit; };
  const what = s.click || s.zoom, tg = what && find(what), deep = tg && s.scroll == null && (tg.y + tg.h) * k > vh;                        // a target below the first screen: go there by itself
  const again = c.film.mem.seen ||= {}, back = again[s.screen]; again[s.screen] = 1; const goal = deep ? tg : s.scroll != null && s.scroll !== true ? (typeof s.scroll === 'number' ? { y: s.scroll, h: 0 } : find(s.scroll)) : null, scr = s.scroll === true ? Math.min(maxS, vh * 1.5) : goal ? clamp(goal.y * k - vh * .16, 0, maxS) : 0;
  const R = tg && { x: fx + pad + tg.x * k, y: fy + vy + tg.y * k - scr, w: tg.w * k, h: tg.h * k };
  if (R && (R.y < fy || R.y > fy + vh + vy)) notes.push(`"${what}" is outside the visible part: add "scroll": "${what}"`);
  const rd = cap ? Math.max(.9, readTime(cap.n) - .1) : .75, t1 = c.lead + Math.ceil(rd / c.beat) * c.beat, from = back ? Math.max(0, scr - vh * .7) : 0, sd = scr ? clamp((scr - from) / (1500 * U), .7, 1.5) : 0, t2 = t1 + sd + (scr ? .1 : 0), z = R ? clamp(W * (P ? .5 : .27) / Math.max(R.w, R.h * 2.2), P ? 1.15 : 1.35, P ? 1.9 : 2.5) : 1.06;
  const keys = [[-1, { z: 1 }]]; if (R) keys.push([t2 - .15, { x: clamp(R.x + R.w / 2, W / 2 / z, W - W / 2 / z), y: R.y + R.h / 2 + 30 * U, z }, .85]);
  const spot = s.zoom && !s.click && R ? h('div.spot') : null; if (spot) { const m = 12 * U; box(spot, R.x - fx - pad - m, R.y - fy - vy - m, R.w + 2 * m, R.h + 2 * m); view.append(spot); }
  const tag = s.tag && R ? h('div.tag', { style: { fontSize: 30 * U / Math.sqrt(z) }, 'data-t': 1 }, s.tag.includes(':') && item(s.tag).icon ? [icon(item(s.tag).icon), h('span', { text: item(s.tag).title })] : h('span', { text: s.tag })) : null;
  if (tag) { c.cam.append(tag); const q = tag.getBoundingClientRect(), under = R.y - q.height - 34 * U < fy + vy; tag.style.left = clamp(R.x + R.w / 2 - q.width / 2, fx, fx + fw - q.width) + 'px'; tag.style.top = (under ? R.y + R.h + 26 * U : R.y - q.height - 26 * U) + 'px'; }
  const cur = s.click && R ? cursor(c) : null, anchor = h('div', { style: { width: 2, height: 2 } }); if (R) { c.cam.append(anchor); box(anchor, R.x + R.w / 2, R.y + R.h / 2, 2, 2); } let click = 1e9;
  const tag0 = t2 + .55, end = R ? t2 + (s.click ? 1.15 : 1.5) + (tag ? .5 : 0) : t2 + (scr ? .8 : cap ? .7 : 1.4), side = rand(c.key, 'side') < .5 ? 1 : -1;
  const me = {
    need: end, words: cap ? cap.n : 0, notes, hit: s.click && R ? anchor : null, in: fr, out: R ? null : fr, energy: 1.4, settle: () => cap ? t1 - .1 : end - .3, look: R || scr ? () => end - .3 : null,
    arrange(T) { click = s.click && R ? T - .26 : 1e9; },
    cues: () => [[0, 'whoosh3', -22], ...(scr ? [[t1, 'whoosh3', -26]] : []), ...(R ? [[t2 - .1, 'whoosh', -25]] : []), ...(tag ? [[tag0, 'pop', -17]] : []), ...(click < 1e8 ? [[click, 'click', -10]] : [])],
    draw(t, T) {
      const p = spring(t + .06, .95, .95), pr = E.out(seg(t, click - .02, click + .05)) * (1 - spring(t - click - .05, 3, .7)); aim(c.cam, camera(t, keys, T, { drift: R ? .02 : .05 })); me.z = 1;
      set(fr, { p: 2200 * U, y: H * .46 * (1 - p), rx: 26 * (1 - p), ry: side * (13 * (1 - p) + (phone && !P ? 9 * (1 - spring(t - .5, .5, 1)) : 0)), s: .9 + .1 * p, r: phone ? side * -3 * (1 - p) : 0, o: seg(t, -.02, .12) });
      const y = from + (scr - from) * (E.io(seg(t, t1, t1 + sd)) * .7 + E.io5(seg(t, t1, t1 + sd)) * .3); set(im, { y: -y });
      if (spot) { const q = spring(t - t2 - .25, 2, .85); spot.style.opacity = f2(clamp(q)); spot.style.transform = `scale(${f2(1.25 - .25 * q)})`; spot.style.visibility = q < .01 ? 'hidden' : ''; }
      if (tag) { const q = spring(t - tag0, 2.4, .62); set(tag, { s: .5 + .5 * q, y: 16 * U * (1 - q), o: seg(t, tag0, tag0 + .1) }); }
      cur?.(t, [{ t: t2 - .1, x: W * .82, y: H * 1.02 }, { t: click - .1, x: R.x + R.w * .56, y: R.y + R.h * .6, dur: .85 }, { t: click - .06, x: R.x + R.w * .56, y: R.y + R.h * .6, click: 1 }], Math.sqrt(z) * 1.05);
      cap?.play(t); if (cap && R) cap.el.style.opacity = f2(1 - seg(t, t2 - .05, t2 + .3));
    },
  };
  return me;
};

/* ---- small moving drawings for cards: they show the idea, never data ---- */
const ART = {
  bars(g, w, hh, T, k) { const n = 6, b = w / (n * 1.7), r = [...Array(n)].map((_, i) => g.appendChild(svg('rect', { x: w * .5 + (i - n / 2) * b * 1.6 + b * .3, width: b, rx: b * .3, fill: i === n - 1 ? T.a : T.faint }))); const v = r.map((_, i) => hh * (.2 + .5 * (i / (n - 1)) ** 1.3 + .1 * rand(k, i))); return t => r.forEach((e, i) => { const q = v[i] * spring(t - i * .05, 1.8, .7); e.setAttribute('height', f2(q)); e.setAttribute('y', f2(hh * .86 - q)); }); },
  line(g, w, hh, T, k) { const p = [...Array(7)].map((_, i) => [w * (.12 + .76 * i / 6), hh * (.78 - .56 * (i / 6) ** 1.4 - (i % 2 ? .07 : -.03) + .06 * rand(k, i))]), d = smooth(p), e = g.appendChild(svg('path', { d, fill: 'none', stroke: T.a, 'stroke-width': w * .022, 'stroke-linecap': 'round', pathLength: 1, 'stroke-dasharray': '1 1' })), o = g.appendChild(svg('circle', { r: w * .034, fill: T.a, cx: p[6][0], cy: p[6][1] })); return t => { const q = E.io(seg(t, 0, .9)); e.setAttribute('stroke-dashoffset', f2(1 - q)); o.setAttribute('transform-origin', `${p[6][0]} ${p[6][1]}`); o.setAttribute('transform', `scale(${f2(Math.max(.001, spring(t - .8, 2.4, .5)))})`); }; },
  wave(g, w, hh, T, k) { const n = 17, b = w * .72 / n, r = [...Array(n)].map((_, i) => g.appendChild(svg('rect', { x: w * .14 + i * b + b * .2, width: b * .56, rx: b * .28, fill: i % 4 === 1 ? T.a : T.faint }))); return t => r.forEach((e, i) => { const q = hh * (.1 + .5 * Math.abs(Math.sin(i * .9 + t * 5 + rand(k, i))) * Math.sin(Math.PI * (i + .5) / n)) * E.out(seg(t, i * .015, .3 + i * .015)); e.setAttribute('height', f2(q)); e.setAttribute('y', f2(hh / 2 - q / 2)); }); },
  nodes(g, w, hh, T) { const p = [[.2, .28], [.2, .74], [.5, .5], [.8, .3], [.8, .72]].map(([x, y]) => [x * w, y * hh]), l = [[0, 2], [1, 2], [2, 3], [2, 4]].map(([a, b]) => g.appendChild(svg('path', { d: `M${p[a]}C${(p[a][0] + p[b][0]) / 2} ${p[a][1]} ${(p[a][0] + p[b][0]) / 2} ${p[b][1]} ${p[b]}`, fill: 'none', stroke: T.faint, 'stroke-width': w * .014, pathLength: 1, 'stroke-dasharray': '1 1' }))), c = p.map((q, i) => g.appendChild(svg('circle', { cx: q[0], cy: q[1], fill: i === 2 ? T.a : T.card, stroke: i === 2 ? T.a : T.faint, 'stroke-width': w * .014 }))), dot = l.map(() => g.appendChild(svg('circle', { r: w * .018, fill: T.a }))); return t => { l.forEach((e, i) => { e.setAttribute('stroke-dashoffset', f2(1 - E.io(seg(t, .1 + i * .08, .5 + i * .08)))); const L = e.getTotalLength(), q = e.getPointAtLength(L * ((t * .8 + i * .27) % 1)); dot[i].setAttribute('cx', f2(q.x)); dot[i].setAttribute('cy', f2(q.y)); dot[i].setAttribute('opacity', t > .6 ? 1 : 0); }); c.forEach((e, i) => e.setAttribute('r', f2(w * (i === 2 ? .085 : .05) * Math.max(0, spring(t - i * .05, 2.2, .6))))); }; },
  lines(g, w, hh, T, k) { const r = [.62, .74, .5, .68, .4].map((q, i) => g.appendChild(svg('rect', { x: w * .14, y: hh * (.2 + i * .135), height: hh * .062, rx: hh * .031, fill: i === 2 ? T.a : T.faint }))), v = [.62, .74, .5, .68, .4]; return t => r.forEach((e, i) => e.setAttribute('width', f2(w * v[i] * E.out(seg(t, i * .11, i * .11 + .35))))); },
  grid(g, w, hh, T, k) { const n = 5, m = 3, s = Math.min(w * .8 / n, hh * .74 / m), r = []; for (let y = 0; y < m; y++) for (let x = 0; x < n; x++) r.push(g.appendChild(svg('rect', { x: w / 2 + (x - n / 2) * s + s * .08, y: hh / 2 + (y - m / 2) * s + s * .08, width: s * .84, height: s * .84, rx: s * .2 }))); return t => r.forEach((e, i) => { const on = rand(k, i, Math.floor(t / .5 + rand(k, i))) < .34; e.setAttribute('fill', on ? T.a : T.faint); e.setAttribute('opacity', f2((on ? 1 : .55) * seg(t, i * .018, i * .018 + .15))); }); },
  ring(g, w, hh, T) { const r = Math.min(w, hh) * .31, L = TAU * r, sw = r * .3; g.append(svg('circle', { cx: w / 2, cy: hh / 2, r, fill: 'none', stroke: T.faint, 'stroke-width': sw, opacity: .6 })); const e = g.appendChild(svg('circle', { cx: w / 2, cy: hh / 2, r, fill: 'none', stroke: T.a, 'stroke-width': sw, 'stroke-linecap': 'round', 'stroke-dasharray': L, transform: `rotate(-90 ${w / 2} ${hh / 2})` })), ck = g.appendChild(svg('path', { d: `M${w / 2 - r * .34} ${hh / 2 + r * .02}l${r * .26} ${r * .26}l${r * .46} -${r * .5}`, fill: 'none', stroke: T.a, 'stroke-width': r * .17, 'stroke-linecap': 'round', 'stroke-linejoin': 'round', pathLength: 1, 'stroke-dasharray': '1 1' })); return t => { e.setAttribute('stroke-dashoffset', f2(L * (1 - E.io(seg(t, 0, .8))))); ck.setAttribute('stroke-dashoffset', f2(1 - E.out(seg(t, .72, .95)))); ck.setAttribute('opacity', t > .72 ? 1 : 0); }; },
  layers(g, w, hh, T) { const s = Math.min(w, hh) * .5, r = [0, 1, 2].map(i => g.appendChild(svg('rect', { x: -s * .72, y: -s * .45, width: s * 1.44, height: s * .9, rx: s * .13, fill: i === 2 ? T.a : T.card, stroke: i === 2 ? T.a : T.faint, 'stroke-width': s * .03 }))); return t => r.forEach((e, i) => { const p = spring(t - i * .09, 1.7, .65); e.setAttribute('transform', `translate(${f2(w / 2 + (i - 1) * s * .2 * p)} ${f2(hh / 2 + (1 - i) * s * .19 * p + (1 - p) * s * .5)}) rotate(${f2((i - 1) * 7 * p)})`); e.setAttribute('opacity', f2(seg(t, i * .09, i * .09 + .12))); }); },
  tap(g, w, hh, T) { const bw = w * .5, bh = hh * .27, b = g.appendChild(svg('rect', { x: -bw / 2, y: -bh / 2, width: bw, height: bh, rx: bh * .42, fill: T.a })), o = g.appendChild(svg('circle', { fill: 'none', stroke: T.a, 'stroke-width': w * .012 })), m = g.appendChild(svg('path', { d: 'M0 0L15 10.500L8.600 11.400L5.200 17Z', fill: '#0b0b0c', stroke: '#fff', 'stroke-width': 1.6, 'stroke-linejoin': 'round' })); return t => { const u = (t - .5) % 1.6, pr = u > 0 && u < .22 ? 1 - Math.abs(u / .11 - 1) : 0, p = E.out5(seg(t, 0, .5)); b.setAttribute('transform', `translate(${w / 2} ${hh * .46}) scale(${f2(1 - .07 * pr)})`); m.setAttribute('transform', `translate(${f2(w * (.82 - .24 * p))} ${f2(hh * (.95 - .45 * p))}) scale(${f2(w / 150 * (1 - .12 * pr))})`); const q = seg(u, .1, .7); o.setAttribute('cx', w * .58); o.setAttribute('cy', hh * .5); o.setAttribute('r', f2(w * .2 * E.out(q))); o.setAttribute('opacity', f2(t > .5 ? .7 * (1 - q) : 0)); }; },
  talk(g, w, hh, T) { const r = [[.12, .2, .5, .22, 0], [.4, .47, .48, .22, 1], [.12, .74, .34, .15, 0]].map(([x, y, a, b, m], i) => { const e = svg('g', {}, svg('rect', { x: 0, y: 0, width: w * a, height: hh * b, rx: hh * .08, fill: m ? T.a : T.faint }), svg('rect', { x: w * .05, y: hh * b * .5 - hh * .015, width: w * a * .6, height: hh * .03, rx: hh * .015, fill: m ? T.onA : T.card })); g.append(e); return [e, x * w, y * hh, m]; }); return t => r.forEach(([e, x, y, m], i) => { const p = spring(t - i * .22, 2, .62); e.setAttribute('transform', `translate(${f2(x + (m ? 1 : -1) * w * .1 * (1 - p))} ${f2(y - hh * .09)}) scale(${f2(Math.max(.01, .7 + .3 * p))})`); e.setAttribute('opacity', f2(seg(t, i * .22, i * .22 + .1))); }); },
};
const ARTOF = [[/chart|trend|bar|sign|dollar|coin|wallet/, 'bars'], [/activity|line|growth|rocket|zap|gauge/, 'line'], [/audio|mic|music|volume|voice|radio|podcast/, 'wave'], [/share|network|git|workflow|link|plug|route|split|merge|cable|webhook|blocks|puzzle/, 'nodes'], [/file|text|book|pen|type|code|terminal|list|note|edit|scroll|align/, 'lines'], [/grid|layout|calendar|table|database|box|server|cpu|qr/, 'grid'], [/clock|timer|shield|check|lock|badge|target|eye|search|key/, 'ring'], [/layer|copy|image|film|video|clapper|folder|camera|scissors|crop|frame|palette|brush/, 'layers'], [/mouse|pointer|hand|click|sparkle|wand|touch|play/, 'tap'], [/message|bot|mail|user|phone|chat|bell/, 'talk']];
const artOf = name => ART[name] ? name : /^brand:/.test(name || '') ? null : (ARTOF.find(([r]) => r.test(name || '')) || [])[1];
function art(name, w, hh, c, key, sign) {                                  // sign: the icon itself, also when there is a drawing for it
  const known = sign ? null : artOf(name);
  if (!known && name in FILM.icons) {
    const S = Math.min(w, hh) * .46, T = c.T.face, ic = icon(name, S, 1.7), rings = [1.5, 2.2, 2.9].map((k, i) => h('div', { style: { position: 'absolute', left: w / 2 - S * k / 2, top: hh / 2 - S * k / 2, width: S * k, height: S * k, borderRadius: '50%', border: `${2.5 * U}px solid ${T.faint}`, opacity: .55 - .16 * i } })), at = h('div', { style: { position: 'absolute', left: w / 2 - S / 2, top: hh / 2 - S / 2, width: S, height: S, color: T.a } }, ic), el = h('div', { style: { position: 'absolute', left: 0, top: 0, width: w, height: hh } }, rings, at), lines = ic.getAttribute('fill') === 'none';
    return { el, big: 1, draw: t => { const p = spring(t, 1.9, .62); at.style.transform = `scale(${f2(Math.max(.01, .55 + .45 * p))}) rotate(${f2(-10 * (1 - p))}deg)`; at.style.opacity = f2(seg(t, 0, .12)); if (lines) drawIcon(ic, E.io(seg(t, .02, .7))); rings.forEach((e, i) => { const q = spring(t - .06 - i * .07, 1.4, .8); e.style.transform = `scale(${f2(Math.max(.01, .6 + .4 * q + .02 * Math.sin(t * 1.7 + i)))})`; }); } };
  }
  const kind = known || Object.keys(ART)[Math.floor(rand(key) * 10)], el = svg('svg', { viewBox: `0 0 ${w} ${hh}`, style: `position:absolute;left:0;top:0;width:${w}px;height:${hh}px` }); return { el, draw: ART[kind](el, w, hh, c.T.face, key) };
}
function smooth(p) { let d = `M${p[0].map(f2)}`; for (let i = 0; i < p.length - 1; i++) { const [a, b, q, e] = [p[i - 1] || p[i], p[i], p[i + 1], p[i + 2] || p[i + 1]]; d += `C${f2(b[0] + (q[0] - a[0]) / 6)} ${f2(b[1] + (q[1] - a[1]) / 6)} ${f2(q[0] - (e[0] - b[0]) / 6)} ${f2(q[1] - (e[1] - b[1]) / 6)} ${f2(q[0])} ${f2(q[1])}`; } return d; }

/* ---- several things: a deck that opens, a carousel, or a grid ---- */
K.cards = (s, c) => {
  const it = s.cards.map(item), n = it.length, shots = it.map(q => FILM.shots[q.img]), ar = shots.every(Boolean) ? shots.reduce((a, p) => a + p.w / p.h, 0) / n : 1, tall = ar < .82; // phone screenshots, posters: the card takes the shape of the pictures
  const lay = tall && s.style === 'grid' ? 'row' : s.style || c.fresh('cards', P || n <= 4 || tall ? ['row', 'carousel'] : ['carousel', 'grid']), cap = topline(c, s.say), cy = cap ? H * (P ? .56 : .59) : H / 2, gap = 34 * U;
  const wide = !tall && (lay === 'grid' || (P && lay === 'row')), cols = tall ? (P ? (n > 4 ? 3 : 2) : n) : lay === 'grid' ? (P ? 1 : Math.ceil(n / 2)) : P ? 1 : n, rowsN = Math.ceil(n / cols), room = H * (cap ? (P ? .7 : .66) : .84);
  let w = lay === 'carousel' ? (P ? W * .74 : 640 * U) : Math.min((wide ? 560 : 440) * U * (P ? 1.7 : 1), (W * .9 - gap * (cols - 1)) / cols), bare = !it.some(q => q.text), hh = lay === 'carousel' ? (P ? w * 1.05 : 500 * U) : wide ? Math.min((P ? 340 : 230) * U, (room - gap * (rowsN - 1)) / rowsN) : Math.min(w * (bare ? 1.08 : 1.24), room);
  const foot = (tall ? (bare ? 116 : 176) : bare ? 150 : P ? 290 : 214) * U; if (tall) { w = Math.min(lay === 'carousel' ? W * .62 : (W * .92 - gap * (cols - 1)) / cols, ((lay === 'carousel' ? room * .94 : (room - gap * (rowsN - 1)) / rowsN) - foot) * ar); hh = w / ar + foot; }
  const signs = it.filter(q => q.icon && !FILM.shots[q.img]), sign = 2 * signs.filter(q => artOf(q.icon)).length < signs.length;      // most of them are signs: then all are, so that a row is of one kind
  const cards = it.map((q, i) => {
    const o = dress(q, c), e = h('div.card', { style: q.accent ? faceVars(o.T) : {} }), inn = h('div.inner', { style: { overflow: 'hidden' } }), ah = wide ? hh : hh - foot, aw = wide ? w * .36 : w, ax = wide ? w - aw : 0; e.append(inn); c.cam.append(e); box(e, 0, 0, w, hh);
    const pic = q.img && FILM.shots[q.img], a = pic ? null : art(q.icon, aw, ah, o, c.key + i, sign), top = h('div', { style: { position: 'absolute', left: ax, top: 0, width: aw, height: ah, background: `linear-gradient(160deg, ${o.T.face.soft}, ${o.T.face.sunk})`, overflow: 'hidden' } }, pic ? h('img', { src: pic.src, style: { width: '100%', height: '100%', objectFit: 'cover', objectPosition: '50% 0' } }) : a.el); inn.append(top);
    const fs = (tall ? clamp(w / (330 * U) * 32, 26, 40) : lay === 'carousel' ? (P ? 56 : 44) : wide ? (P ? clamp(hh / U / 6.3, 38, 54) : 38) : clamp(w / (440 * U) * 36, 26, 38)) * U, ic = !wide && q.icon && !a?.big && h('div.sq', { style: { position: 'absolute', left: 30 * U, top: ah - 36 * U, width: 72 * U, height: 72 * U, background: 'var(--a)', color: 'var(--onA)', zIndex: 2, boxShadow: `0 0 0 ${6 * U}px var(--card)` } }, icon(q.icon, 38 * U)); if (ic) inn.append(ic);
    const tx = h('div', { 'data-t': 1, 'data-bleed': lay === 'carousel' ? 1 : null, style: { position: 'absolute', left: 32 * U, right: wide ? aw + 20 * U : 28 * U, ...(wide ? { top: 0, bottom: 0, display: 'flex', flexDirection: 'column', justifyContent: 'center' } : { top: ah + (ic ? 52 : tall ? 24 : 34) * U }), textAlign: 'left', fontSize: fs, fontWeight: 620, letterSpacing: '-.03em', lineHeight: 1.14 } }, h('div', { text: q.title }), q.text ? h('div', { text: q.text, style: { fontSize: fs * .68, fontWeight: 460, color: 'var(--dim)', marginTop: 8 * U, letterSpacing: '-.015em', lineHeight: 1.28 } }) : null); inn.append(tx);
    if (tx.scrollHeight > hh - (wide ? 0 : ah) - 30 * U || [...tx.children].some(x => x.scrollWidth > tx.clientWidth + 2)) tx.style.fontSize = fs * .8 + 'px'; return { e, a, i };
  });
  const pos = cards.map((_, i) => { const r = Math.floor(i / cols), k = i % cols, inRow = r === rowsN - 1 ? n - r * cols : cols; return [W / 2 + (k - (inRow - 1) / 2) * (w + gap), cy + (r - (rowsN - 1) / 2) * (hh + gap)]; });
  const t1 = c.lead + c.beat * 1.5, step = c.beat * (lay === 'carousel' ? 1.5 : 1) * (c.beat < .45 ? 1.5 : 1), tH = t1 + c.beat * (lay === 'carousel' ? 1.5 : 1), at = c.cue(it.map(q => q.title), i => tH + (i - (lay === 'carousel')) * step), tS = Math.min(t1, Math.max(.35, at(0) - .3)), end = at(n - 1) + step + .55, need = Math.max(end, cap ? readTime(cap.n) + .4 : 0);
  return {
    need, words: (cap ? cap.n : 0) + it.reduce((a, q) => a + countWords(q.title), 0), energy: 1.5, in: cards[0].e, out: lay === 'carousel' ? cards[n - 1].e : null, settle: T => lay === 'carousel' ? T - .4 : Math.max(tS + .8, at(0) + .1),
    cues: [[.02, 'whoosh3', -21], ...(lay === 'carousel' ? cards.slice(1).map((_, i) => [at(i + 1) - .05, 'whoosh3', -21, { rate: 1.1 + .05 * i }]) : [[tS - .04, 'whoosh', -20], ...cards.map((_, i) => [at(i), 'pop2', -18, { rate: .9 + .09 * i }])])],
    draw(t, T) {
      aim(c.cam, camera(t, [[-1, { z: 1.05 }], [t1, { z: lay === 'carousel' ? 1.02 : 1 }, .6]], T, { drift: .03 }));
      if (lay === 'carousel') { let q = 0; for (let i = 1; i < n; i++) q += spring(t - at(i), 1.6, .82); const a = spring(t, 1.1, .9); cards.forEach(({ e, a: A, i }) => { const d = i - q, k = Math.abs(d); set(e, { p: 1800 * U, x: W / 2 - w / 2 + Math.sign(d) * (Math.min(k, 1) * w * .86 + Math.max(0, k - 1) * w * .5), y: cy - hh / 2 + (1 - a) * H * .5 + 14 * U * Math.min(k, 2), ry: clamp(-d, -1.4, 1.4) * 26, s: 1 - .17 * Math.min(k, 2), o: clamp(2.4 - k), r: (1 - a) * 6 }); e.style.zIndex = 20 - Math.round(k * 4); e.firstChild.style.filter = k > .03 ? `brightness(${f2(1 - .16 * Math.min(k, 1.5))})` : ''; A?.draw(Math.max(0, t - (i ? at(i) : .35))); }); }
      else cards.forEach(({ e, a: A, i }) => { const inn = spring(t - i * .03, 1.25, .86), sp = spring(t - tS + .05 - i * .035, 1.45, .8), on = spring(t - at(i), 2.1, .85) - spring(t - (i < n - 1 ? at(i + 1) : end - .5), 2.1, 1), any = seg(t, at(0), at(0) + .2) * (1 - seg(t, end - .5, end - .2)), m = (n - 1) / 2, x = lerp(W / 2 + (i - m) * 26 * U, pos[i][0], sp), y = lerp(cy + Math.abs(i - m) * 14 * U, pos[i][1], sp); set(e, { x: x - w / 2, y: y - hh / 2 + (1 - inn) * H * .62 - 20 * U * on, r: (i - m) * 7 * (1 - sp), s: (.9 + .1 * sp) * (1 + .045 * on), o: 1 - .42 * any * (1 - clamp(on)) }); e.style.zIndex = 10 + (on > .3 ? 9 : 0) + i * (sp < .5); A?.draw(Math.max(0, t - tS - .1 - i * .06)); });
      cap?.play(t);
    },
  };
};

/* ---- lines that get ticked ---- */
K.list = (s, c) => {
  const it = s.list.map(item), n = it.length, cap = topline(c, s.say), rh = Math.min(132 * U, H * (cap ? .62 : .78) / n), fs = Math.min(rh * .5, base() * .066), x0 = [], cy = cap ? H * .58 : H / 2;
  const rows = it.map((q, i) => { const bd = h('div.sq', { style: { width: fs * 1.25, height: fs * 1.25, borderRadius: '50%', background: 'var(--a)', color: 'var(--onA)', flex: 'none' } }, icon(q.icon || 'check', fs * .74, 2.6)), tx = h('span', { text: q.title }), e = h('div.row.t.cap', { style: { fontSize: fs, gap: fs * .5, textAlign: 'left' } }, bd, tx); c.cam.append(e); return { e, bd, tx }; });
  let mw = Math.max(...rows.map(r => r.e.getBoundingClientRect().width)); if (mw > W * .86) { rows.forEach(r => { r.e.style.fontSize = fs * W * .86 / mw + 'px'; }); mw = W * .86; } rows.forEach((r, i) => { r.e.style.left = (W - mw) / 2 + 'px'; r.e.style.top = cy + (i - (n - 1) / 2) * rh - r.e.getBoundingClientRect().height / 2 + 'px'; });
  const t1 = cap ? c.lead + c.beat * 2 : 0, step = c.beat, at = c.cue(it.map(q => q.title), i => t1 + (i || t1 ? c.lead * !t1 : 0) + i * step), yOf = i => cy + (i - (n - 1) / 2) * rh, end = Math.max(at(n - 1) + 1.1, readTime(rows.length * 3)), keys = [[-1, { y: cap ? H / 2 : yOf(0), z: cap ? 1 : 1.32 }]]; if (!cap) { for (let i = 1; i < n; i++) keys.push([at(i) - .05, { y: yOf(i), z: 1.32 }, 1.3]); keys.push([at(n - 1) + .3, { y: H / 2, z: 1 }, .9]); }
  return {
    need: end, words: (cap ? cap.n : 0) + it.reduce((a, q) => a + countWords(q.title), 0), energy: 1.3, cues: rows.map((_, i) => [at(i) + .12, 'pop', -18, { rate: .92 + .07 * i }]),
    draw(t, T) { aim(c.cam, camera(t, keys, T, { drift: .03 })); cap?.play(t); rows.forEach((r, i) => { const u = t - at(i), p = spring(u, 1.9, .9), q = spring(u - .08, 2.6, .55), past = i < n - 1 ? seg(t, at(i + 1), at(i + 1) + .25) * (1 - E.io(seg(t, at(n - 1) + .3, at(n - 1) + .7))) : 0; set(r.e, { x: 60 * U * (1 - p), o: seg(u, 0, .14) * (1 - .55 * past), b: 9 * U * (1 - seg(u, 0, .2)) }); set(r.bd, { s: Math.max(.01, q) }); drawIcon(r.bd.firstChild, E.out(seg(u, .14, .4))); }); },
  };
};

/* ---- a chart from real numbers. With a voice the bars come when they are said, and a line runs to each of its notes at the moment of the word ---- */
const nice = x => { const k = 10 ** Math.floor(Math.log10(x)); return [1, 2, 5, 10].find(q => q * k >= x * .999) * k; };
K.chart = (s, c) => {
  const v = s.chart.map(Number), n = v.length, bars = (s.type || (n <= 7 ? 'bars' : 'line')) === 'bars', cap = topline(c, s.say), scale = s.axis != null, cw = W * (P ? scale ? .75 : .84 : .7), ch = H * (P ? .4 : .5), x0 = P && scale ? W * .16 : (W - cw) / 2, y0 = H * (P && c.vo ? .49 : cap ? .6 : .52) + ch / 2;      // tall: room for the scale at the left and for the captions below
  const hi = Math.max(s.axis ?? 0, ...v), mn = Math.min(s.axis ?? 0, ...v), st = scale && nice((hi - mn || 1) / 4), mx = st ? mn + st * Math.ceil((hi - mn) / st - 1e-9 || 1) : (hi || (mn ? 0 : 1)) * 1.12, X = i => bars ? cw * (i + .5) / n : cw * i / (n - 1), Y = q => ch - ch * (q - mn) / (mx - mn);
  const g = svg('svg', { viewBox: `0 0 ${cw} ${ch}`, style: `position:absolute;left:${x0}px;top:${y0 - ch}px;width:${cw}px;height:${ch}px;overflow:visible` }); c.cam.append(g);
  const rows = st ? [...Array(Math.round((mx - mn) / st) + 1)].map((_, i) => mx - st * i) : [0, .25, .5, .75, 1].map(q => mx - (mx - mn) * q), grid = rows.map(q => g.appendChild(svg('line', { x1: 0, x2: cw, y1: Y(q), y2: Y(q), stroke: c.T.line, 'stroke-width': 2 * U })));
  const small = (text, x, y, ax, ay) => { const e = h('div.mono', { text, 'data-t': 1, style: { fontSize: 34 * U, color: 'var(--dim)' } }); c.cam.append(e); place(e, x, y, ax, ay); return e; }, yl = st ? rows.map(q => small(q.toLocaleString('en', hi >= 1e4 ? { notation: 'compact' } : {}), x0 - 24 * U, y0 - ch + Y(q), 1, .5)) : [];
  const from = +s.x?.[0], years = s.x?.length === 2 && n > 2 && s.x[1] - from === n - 1, xs = years ? v.map((_, i) => String(from + i)) : (s.x || []).map(String), gap = years && nice((n - 1) / (P ? 4 : 7));      // x: [1959, 2025] names every value
  const xl = years ? xs.map((q, i) => i === 0 || i === n - 1 || (from + i) % gap === 0 && Math.min(i, n - 1 - i) > gap * .6 ? small(q, x0 + X(i), y0 + 40 * U) : null).filter(Boolean) : xs.map((q, i) => small(q, x0 + (xs.length === n ? X(i) : cw * i / Math.max(1, xs.length - 1)), y0 + 40 * U));
  const pts = v.map((q, i) => [X(i), Y(q)]), id = 'gr' + c.i, zero = Y(0), m = bars ? s.mark ?? n - 1 : n - 1, up = i => v[i] >= v[Math.max(0, i - 1)]; let path, area, head, rects = [], len = 0;
  if (bars) { const bw = cw / n * .62; rects = v.map((q, i) => g.appendChild(svg('rect', { x: X(i) - bw / 2, width: bw, rx: bw * .12, fill: i === m ? c.T.a : c.T.faint }))); }
  else { const d = smooth(pts); g.append(svg('defs', {}, svg('linearGradient', { id, x1: 0, y1: 0, x2: 0, y2: 1 }, svg('stop', { offset: 0, 'stop-color': c.T.a, 'stop-opacity': .38 }), svg('stop', { offset: 1, 'stop-color': c.T.a, 'stop-opacity': 0 })), svg('clipPath', { id: id + 'c' }, svg('rect', { x: -40, y: -400, width: 10, height: ch + 800 })))); area = g.appendChild(svg('path', { d: d + `L${cw} ${ch}L0 ${ch}Z`, fill: `url(#${id})`, 'clip-path': `url(#${id}c)` })); path = g.appendChild(svg('path', { d, fill: 'none', stroke: c.T.a, 'stroke-width': 9 * U, 'stroke-linecap': 'round', 'stroke-linejoin': 'round' })); len = path.getTotalLength(); }
  const notes = Object.entries(s.notes || {}).map(([k, q]) => ({ k, q, i: xs.indexOf(k) })).filter(q => q.i >= 0).sort((p, q) => p.i - q.i);
  for (const q of notes) {      // on a line: a small flag at the point, on the side where the line is lower
    const [x, y] = pts[q.i]; q.e = h('div', { style: { whiteSpace: 'nowrap' } }, bars ? [] : [h('div.mono', { text: q.k, 'data-t': 1, style: { fontSize: 34 * U, color: 'var(--dim)' } })]); q.e.append(h('div.t', { text: q.q, 'data-t': 1, style: { fontSize: 52 * U, position: 'relative' } })); c.cam.append(q.e);
    if (bars) { place(q.e, x0 + x, y0 - ch + Math.min(y, zero) - 12 * U, .5, 1); continue; }
    const r = q.e.getBoundingClientRect(), left = up(q.i) && x > r.width; q.e.style.textAlign = left ? 'right' : 'left'; place(q.e, x0 + x + (left ? -16 : 16) * U, y0 - ch + y - 44 * U, left ? 1 : 0, 1); q.p = g.appendChild(svg('path', { d: `M${f2(x)} ${f2(y - 44 * U - r.height)}V${f2(y)}`, stroke: c.T.a, 'stroke-width': 4 * U })); q.c = g.appendChild(svg('circle', { cx: x, cy: y, r: 11 * U, fill: c.T.a }));
  }
  if (!bars) head = g.appendChild(svg('circle', { r: 17 * U, fill: c.T.card, stroke: c.T.a, 'stroke-width': 9 * U }));
  const tag = s.value && h('div.tag', { text: s.value, 'data-t': 1, style: { fontSize: 54 * U } }); if (tag) { c.cam.append(tag); const q = tag.getBoundingClientRect(); place(tag, clamp(x0 + pts[m][0], q.width / 2 + W * .03, W * .97 - q.width / 2), y0 - ch + Math.min(pts[m][1], bars ? zero : ch) - 84 * U); }
  /* times */
  const names = bars ? (xs.length === n ? xs : v.map(String)) : [...notes.map(q => `${q.k} ${q.q}`), ...(tag ? [s.value] : [])], at = c.vo && names.length ? c.cue(names, null) : null, t0 = c.vo && !bars ? Math.max(.1, c.v0) : c.lead + c.beat, nb = notes.length;
  const tb = v.map((_, i) => at ? at(i) : t0 - .1 + c.beat * 2 * i / n), stops = [[t0, 0]]; let t1;
  if (bars) t1 = tb[m] + .4;
  else {
    const reach = i => { let a = 0, b = len; for (let k = 0; k < 24; k++) path.getPointAtLength((a + b) / 2).x < pts[i][0] ? a = (a + b) / 2 : b = (a + b) / 2; return b; };
    notes.forEach((q, j) => { q.t = Math.max(at ? at(j) : t0 + c.beat * 2 * (j + 1), stops[j][0] + (q.i ? .4 : 0)); stops.push([q.t, q.i ? reach(q.i) : 0]); });
    t1 = Math.max(at && tag && !(at.guess && !nb) ? at(nb) : c.vo ? c.v0 + c.vo.dur * (tag ? .6 : .85) : t0 + c.beat * (nb ? 2 * nb + 2 : 3), stops[nb][0] + .6); stops.push([t1, len]);
  }
  const end = Math.max(t1 + 1.25, bars ? tb[n - 1] + 1 : 0, cap ? readTime(cap.n) + .5 : 0), run = t => stops.reduce((l, [b, to], j) => j && t > stops[j - 1][0] ? lerp(stops[j - 1][1], to, E.io(seg(t, stops[j - 1][0], b))) : l, 0);
  return {
    need: end, words: (cap ? cap.n : 2) + nb, energy: 1.6, cues: [...(bars ? tb.map((b, i) => [b + .1, 'tick2', -20, { rate: .85 + .06 * i }]) : c.vo ? notes.map((q, i) => [q.t, 'tick2', -18, { rate: .95 + .06 * i }]) : [[t0, 'riser', -24, { rate: 1.2, secs: t1 - t0 }]]), ...(tag ? [[t1, 'pop', -13], [t1, 'glass', -20]] : [])],
    draw(t, T) {
      const l = bars ? 0 : run(t), q = bars ? null : path.getPointAtLength(l), near = bars || cap ? 0 : E.io(seg(t, t0 - .3, t0 + .9)) * (1 - E.io(seg(t, t1 - .3, t1 + .9)));      // without a title the camera goes with the line
      aim(c.cam, camera(t, near ? [[-1, { x: lerp(W / 2, x0 + q.x, near), y: lerp(H / 2, y0 - ch + q.y, near), z: 1 + .5 * near }]] : [[-1, { z: cap || !bars ? 1 : 1.12 }], [0, { z: 1 }, .6]], T, { drift: .03 })); cap?.play(t); grid.forEach((e, i) => e.setAttribute('x2', f2(cw * E.expo(seg(t, i * .04, .7 + i * .04)))));
      [...yl, ...xl].forEach((e, i) => set(e, { o: seg(t, .1 + i * .04, .3 + i * .04), y: 10 * U * (1 - seg(t, .1 + i * .04, .4 + i * .04)) }));
      if (bars) rects.forEach((e, i) => { const k = Math.max(0, Math.abs(zero - pts[i][1]) * spring(t - tb[i], 1.7, .72)); e.setAttribute('height', f2(k)); e.setAttribute('y', f2(v[i] < 0 ? zero : zero - k)); });
      else { path.setAttribute('stroke-dasharray', `${f2(l)} ${f2(len * 2)}`); path.setAttribute('opacity', l > 0 ? 1 : 0); g.querySelector('clipPath rect').setAttribute('width', f2(q.x + 40)); head.setAttribute('cx', f2(q.x)); head.setAttribute('cy', f2(q.y)); head.setAttribute('opacity', seg(t, t0 - .1, t0)); }
      for (const q of notes) { const u = t - (bars ? tb[q.i] + .15 : q.t), k = spring(u, 2.1, .7); set(q.e, { y: 22 * U * (1 - k), o: seg(u, 0, .14) }); q.p?.setAttribute('opacity', f2(seg(u, 0, .14))); q.c?.setAttribute('r', f2(11 * U * Math.max(0, k))); }
      if (tag) { const q = spring(t - t1 + .04, 2.3, .55); set(tag, { s: Math.max(.01, .4 + .6 * q), y: 30 * U * (1 - q), o: seg(t, t1 - .04, t1 + .06) }); }
    },
  };
};

/* ---- things that connect to the product ---- */
K.hub = (s, c) => {
  const it = s.hub.map(item), n = it.length, cap = topline(c, s.say), cy = cap ? H * (P ? .55 : .575) : H / 2, rx = W * (P ? .33 : .335), ry = H * (cap ? (P ? .24 : .27) : (P ? .3 : .34)), big = n < 7 && !P ? 1.35 : 1, S = 168 * U * big, B = FILM.brief, F = 34 * U * big;
  const g = svg('svg', { viewBox: `0 0 ${W} ${H}`, style: `position:absolute;left:0;top:0;width:${W}px;height:${H}px;overflow:visible` }); c.cam.append(g);
  const mk = B.logo ? h('img', { src: FILM.icons[B.logo], style: { width: S * .56, height: S * .56, objectFit: 'contain' } }) : B.icon ? icon(B.icon, S * .5) : h('span', { text: B.name[0], style: { fontSize: S * .56, fontWeight: 700, letterSpacing: '-.04em' } }), hub = h('div.sq', { style: { width: S, height: S, left: W / 2 - S / 2, top: cy - S / 2, borderRadius: `calc(${S * .27}px*var(--rd))`, background: B.logo ? 'var(--card)' : 'var(--a)', color: 'var(--onA)', boxShadow: film.look.sh ? '' : `0 ${30 * U}px ${80 * U}px ${-20 * U}px var(--a)`, zIndex: 9 } }, mk); c.cam.append(hub);
  const chips = it.map((q, i) => { const a = -Math.PI / 2 + TAU * (i + .5) / n + (n % 2 ? .0 : 0), x = W / 2 + Math.cos(a) * rx, y = cy + Math.sin(a) * ry * (Math.abs(Math.cos(a)) < .3 ? 1.04 : 1), e = h('div.card.row', { 'data-t': 1, style: { gap: 16 * U, fontSize: F, fontWeight: 580, letterSpacing: '-.025em', padding: `${18 * U}px ${q.title ? 30 * U : 22 * U}px ${18 * U}px ${22 * U}px`, whiteSpace: 'nowrap', borderRadius: `calc(${26 * U}px*var(--rd))` } }, q.icon ? h('span', { style: { color: q.icon.startsWith('brand:') ? 'var(--ink)' : 'var(--a)' } }, icon(q.icon, 46 * U * big)) : null, q.title ? h('span', { text: q.title }) : null); c.cam.append(e); const r = e.getBoundingClientRect(); place(e, clamp(x, r.width / 2 + W * .035, W * .965 - r.width / 2), y); return { e, x: e.box, i }; });
  const L = chips.map(({ e, i }) => { const x = parseFloat(e.style.left) + e.offsetWidth / 2, y = parseFloat(e.style.top) + e.offsetHeight / 2, p = g.appendChild(svg('path', { d: `M${x} ${y}C${lerp(x, W / 2, .5)} ${y} ${lerp(x, W / 2, .45)} ${cy} ${W / 2} ${cy}`, fill: 'none', stroke: c.T.faint, 'stroke-width': 3.500 * U })), len = p.getTotalLength(), dots = [0, 1].map(() => g.appendChild(svg('circle', { r: 9 * U, fill: c.T.a }))); return { p, len, dots, x, y }; });
  const t1 = c.lead + c.beat, at = c.cue(it.map(q => q.title || (q.icon || '').replace('brand:', '')), i => t1 + i * c.beat * (n > 5 ? .25 : .5)), all = at(n - 1) + .4, end = Math.max(all + 1.5, cap ? readTime(cap.n) + .6 : 0);
  return {
    need: end, words: (cap ? cap.n : 0) + it.reduce((a, q) => a + countWords(q.title), 0) * .5, energy: 1.5, hit: hub, cues: [[c.lead, 'drop', -16], ...chips.map((_, i) => [at(i), 'pop', -20, { rate: .9 + .06 * i }]), [all + .35, 'glass', -23]],
    draw(t, T) {
      aim(c.cam, camera(t, [[-1, { x: W / 2, y: cy, z: 1.5 }], [t1 - .1, { x: W / 2, y: H / 2, z: 1 }, .8]], T, { drift: .03 })); cap?.play(t); const beatIn = Math.exp(-6 * ((t - all) / c.beat % 1)) * (t > all);
      const q = spring(t, 2, .6); set(hub, { s: Math.max(.01, q) * (1 + .06 * beatIn), r: -30 * (1 - q) });
      chips.forEach(({ e, i }) => { const u = t - at(i), p = spring(u, 2, .62), fx = (W / 2 - L[i].x) * (1 - p), fy = (cy - L[i].y) * (1 - p); set(e, { x: fx, y: fy + 7 * U * wobble(t, c.key + i, .22), s: Math.max(.01, .3 + .7 * p), o: seg(u, 0, .1) }); L[i].p.setAttribute('stroke-dasharray', `${f2(L[i].len * E.out(seg(u, .05, .45)))} 99999`); L[i].p.setAttribute('opacity', u > .05 ? 1 : 0); L[i].dots.forEach((d, k) => { const a = ((t - all) / (c.beat * 2) + k * .5 + i * .13) % 1, on = t > all && a > 0, z = on ? L[i].p.getPointAtLength(L[i].len * E.io(a)) : { x: 0, y: 0 }; d.setAttribute('cx', f2(z.x)); d.setAttribute('cy', f2(z.y)); d.setAttribute('opacity', on ? f2(Math.sin(Math.PI * a)) : 0); }); });
    },
  };
};

/* ---- before and after ---- */
K.versus = (s, c) => {
  const pair = s.versus.map(q => typeof q === 'string' ? [q] : q), both = s.style === 'both', Ts = [c.T, c.T === c.T.set.accent ? c.T.set.dark : c.T.set.accent], pw = P ? W : W / 2, ph = P ? H / 2 : H;
  const side = pair.map(([a, b], i) => { const T = Ts[i], e = h('div', { style: { left: 0, top: 0, width: W, height: H, color: T.ink, '--a': T.a, '--a2': T.a2, '--onA': T.onA, '--ink': T.ink, '--dim': T.dim, '--card': T.card, '--line': T.line } }, i ? h('div', { style: { position: 'absolute', inset: '-6%', background: T.bg } }) : null), x = i && !P ? W * .75 : P ? W / 2 : W * .25, y = P ? (i ? (H / 2 + c.floor) / 2 : H * .25) : H / 2, big = text(b || a), small = b ? h('div.t.sub', { text: a, style: { fontSize: base() * .042 } }) : null; c.cam.append(e); e.append(big.el); big.em = fit(big.el, base() * .108, pw * .8, (P && i ? c.floor - H / 2 : ph) * .6); measureSlots(big); place(big, x, y + (small ? 30 * U : 0)); if (small) { e.append(small); place(small, x, big.box.y - 44 * U); } const lines = {}; if (!i && !both) for (const w of big.words) { const r = w.el.getBoundingClientRect(), k = Math.round(r.top / (big.em * .6)), q = lines[k] ||= { l: 1e9, r: 0, y: r.top + r.height * .55 }; q.l = Math.min(q.l, r.left); q.r = Math.max(q.r, r.right); } const st = Object.values(lines).map(q => { const b = h('div', { style: { position: 'absolute', height: Math.max(5 * U, big.em * .07), borderRadius: '99px', background: 'var(--ink)', transformOrigin: '0 50%', left: q.l - 8 * U - big.box.x, width: q.r - q.l + 16 * U, top: q.y - big.box.y } }); big.el.append(b); return b; }); return { e, big, small, st, x, y }; });
  const [A, Bb] = side; wordTimes(A.big.words, c.beat, 0, undefined, c.lead); const tA = A.big.words.at(-1).at + .35; let t1 = c.lead + Math.ceil((Math.max(tA, .8) + .1 - c.lead) / c.beat) * c.beat; if (c.vo) t1 = Math.max(.9, c.vo.marks?.length ? c.v0 + c.vo.marks.at(-1) - .3 : c.v0 + c.vo.dur * .48); wordTimes(Bb.big.words, c.beat, t1 + .06); if (HEAR && Bb.big.words[0].at < t1 || Bb.big.words[0].at > t1 + 1) t1 = Math.max(.9, Bb.big.words[0].at - .2); const tB = Bb.big.words.at(-1).at + .35, end = tB + Math.max(.9, readTime(countWords(plain(pair[1].join(' ')))) * .7);
  return {
    need: end, words: pair.flat().reduce((a, x) => a + countWords(x), 0), energy: 1.5, cues: [[t1 - .1, 'whoosh', -15], [t1 + .05, 'thud', -15]], settle: T => T - .35, under: t => t < t1 ? Ts[0] : P ? Ts[1] : null,
    draw(t, T) {
      const p = E.io5(seg(t, t1 - .25, t1 + .35)), q = 1 - .5 * p; aim(c.cam, camera(t, [[-1, { z: 1 }]], T, { drift: 0 })); Bb.e.style.clipPath = P ? `inset(${f2(q * 100)}% -6% -6% -6%)` : `inset(-6% -6% -6% ${f2(q * 100)}%)`; Bb.e.style.visibility = p > 0 ? '' : 'hidden'; if (p > 0 && p < 1) extraSpeed = Math.max(extraSpeed, 25 * U);
      playText(A.big, t, 'blur', A.big.em); const sh = 1 - p; set(A.big.el, { x: P ? 0 : W * .25 * sh, y: P ? H * .25 * sh : 0, s: 1 + .25 * sh, o: both ? 1 : 1 - .5 * p }); if (A.small) set(A.small, { x: P ? 0 : W * .25 * sh, y: (P ? H * .25 * sh : 0) - 14 * U * sh, s: 1 + .25 * sh, o: seg(t, 0, .2) * (both ? 1 : 1 - .4 * p) }); A.st.forEach((e, i) => { e.style.transform = `scaleX(${f2(E.io(seg(t, t1 + .1 + i * .14, t1 + .4 + i * .14)))})`; });
      playText(Bb.big, t, 'blur', Bb.big.em); set(Bb.big.el, { s: .9 + .1 * spring(t - t1, 1.4, .8) }); if (Bb.small) set(Bb.small, { o: seg(t, t1 + .05, t1 + .25) });
    },
  };
};

/* ---- one large switch: a cursor turns it on, and the whole frame changes from there ---- */
K.switch = (s, c) => {
  const Ts = [c.T, c.T === c.T.set.accent ? c.T.set.dark : c.T.set.accent], w = Math.min(base() * .46, W * .5), hh = w * .54, gap = hh * .1, kn = hh - 2 * gap, X = W / 2, Y = H * .5, on = s.say ? text(s.say) : null;
  const side = Ts.map((T, i) => {
    const e = h('div', { style: { left: 0, top: 0, width: W, height: H, color: T.ink, '--a': T.a, '--a2': T.a2, '--onA': T.onA, '--ink': T.ink, '--dim': T.dim, '--card': T.card, '--line': T.line, '--bg': T.bg } }, i ? h('div', { style: { position: 'absolute', inset: '-25%', background: T.bg } }) : null), name = text(s.switch);
    const track = h('div', { style: { position: 'absolute', left: X - w / 2, top: Y - hh / 2, width: w, height: hh, borderRadius: hh, background: i ? T.lit : T.faint, boxShadow: `inset 0 ${3 * U}px ${14 * U}px rgba(0,0,0,.14)` } }), knob = h('div', { style: { position: 'absolute', left: X - w / 2 + gap, top: Y - kn / 2, width: kn, height: kn, borderRadius: kn, background: i ? T.onLit : '#fff', boxShadow: `0 ${8 * U}px ${26 * U}px rgba(0,0,0,.28)` } });
    c.cam.append(e); e.append(name.el, track, knob); name.em = fit(name.el, base() * .105, W * .84, H * .2); measureSlots(name); place(name, X, Y - hh / 2 - (P ? .1 : .085) * H, .5, 1); return { e, name, knob };
  });
  side.forEach(q => wordTimes(q.name.words, c.beat, 0, undefined, c.lead)); let t1 = Math.max(1.1, c.lead + 2 * c.beat);
  if (c.vo) t1 = Math.max(.9, c.vo.marks?.length ? c.v0 + c.vo.marks[0] - .05 : c.v0 + c.vo.dur * .45);
  if (on) { side[1].e.append(on.el); on.em = fit(on.el, base() * .085, W * .84, H * .18); measureSlots(on); place(on, X, Y + hh / 2 + (P ? .1 : .075) * H, .5, 0); wordTimes(on.words, c.beat, t1 + .35); if (HEAR && on.words[0].at > t1 + 1.2) t1 = Math.max(.9, on.words[0].at - .5); else if (HEAR && on.words[0].at < t1 + .2) t1 = Math.max(.9, on.words[0].at - .2); }
  const cur = cursor(c, 74 * U), end = on ? on.words.at(-1).at + Math.max(.9, readTime(on.n) * .7) : t1 + 1.4, far = Math.hypot(W, H) * .75;
  return {
    need: end, words: countWords(s.switch) + countWords(s.say || ''), energy: 1.8, cues: [[t1, 'click', -13], [t1 + .04, 'thud', -13], [t1 + .1, 'whoosh', -16]], settle: T => T - .35, under: t => Ts[+(t > t1 + .3)],
    draw(t, T) {
      const p = spring(t - t1 - .04, 2.3, .72), push = Math.sin(Math.PI * clamp(p)) * .22, r = E.io(seg(t, t1 + .04, t1 + .62)) * far, x = (w - 2 * gap - kn) * p;
      aim(c.cam, camera(t, [[-1, { y: Y, z: P ? 1.18 : 1.42 }], [t1 + .05, { y: H / 2, z: P ? 1 : 1.12 }, 1.3]], T));
      side.forEach((q, i) => { playText(q.name, t, 'blur', q.name.em, -1, c.beat); set(q.knob, { x, sx: 1 + push, sy: 1 - push * .35, s: 1 - .06 * Math.exp(-14 * Math.abs(t - t1)) }); });
      side[1].e.style.clipPath = `circle(${f2(r)}px at ${f2(X - w / 2 + gap + kn / 2 + x)}px ${f2(Y)}px)`; side[1].e.style.visibility = r > 0 ? '' : 'hidden'; side[0].e.style.visibility = r < far ? '' : 'hidden'; if (r > 0 && r < far) extraSpeed = Math.max(extraSpeed, 20 * U);
      if (on) playText(on, t, 'blur', on.em, -1, c.beat);
      cur(t, [{ t: .25, x: W * .74, y: H * .8 }, { t: t1, x: X - w / 2 + gap + kn * .58, y: Y + kn * .12, click: 1 }, { t: t1 + 1, x: X + w * .72, y: Y + hh * .62, dur: .7 }]);
    },
  };
};

/* ---- a conversation: "> text" is the answer ---- */
K.chat = (s, c) => {
  const cap = topline(c, s.say), few = s.chat.length < 3 ? 1.55 : s.chat.length < 4 ? 1.25 : 1, F = (P ? 42 : 40) * U * few, bw = Math.min(W * .88, 1080 * U * Math.sqrt(few)), x0 = (W - bw) / 2, top = cap ? cap.box.y + cap.box.h + 60 * U : H * .16; let y = top, t = c.lead * 0;
  const ms = s.chat.map((raw, i) => { const me = !/^\s*>/.test(raw), str = raw.replace(/^\s*>\s*/, ''), b = text(str), e = h('div.bubble', { style: { position: 'absolute', fontSize: F, maxWidth: bw * .8, color: me ? c.T.onLit : c.T.face.ink, boxShadow: me ? '' : `0 0 0 ${1.500 * U}px var(--line), 0 ${20 * U}px ${50 * U}px ${-20 * U}px rgba(0,0,0,.25)`, transformOrigin: me ? '100% 100%' : '0% 100%' } }, b.el), dots = !me && h('div.bubble.row.face', { style: { position: 'absolute', fontSize: F, gap: 12 * U, background: 'var(--card)', boxShadow: `0 0 0 ${1.500 * U}px var(--line)`, height: F * 1.3 + F * 1.44 } }, [0, 1, 2].map(() => h('div', { style: { width: 15 * U, height: 15 * U, borderRadius: '50%', background: 'var(--dim)' } })));
    Object.assign(b.el.style, { position: 'relative', textAlign: 'left', fontFamily: 'var(--small)', fontWeight: 490, letterSpacing: '-.02em', lineHeight: 1.32, fontSize: 'inherit', maxWidth: '100%', textWrap: 'pretty' }); e.style.setProperty('--a', me ? c.T.onLit : c.T.face.a); e.style.background = me ? c.T.lit : c.T.card; c.cam.append(e); const r = e.getBoundingClientRect(); e.style.left = (me ? x0 + bw - r.width : x0) + 'px'; e.style.top = y + 'px'; if (dots) { c.cam.append(dots); dots.style.left = x0 + 'px'; dots.style.top = y + 'px'; }
    const n = countWords(str), wait = me ? 0 : c.beat * 1.5, q = { e, dots, b, me, y, h: r.height, t0: t, at: t + wait, n }; if (!me) wordTimes(b.words, c.beat, q.at + .02, .42); y += r.height + 26 * U; t = q.at + (me ? Math.max(c.beat * 1.5, readTime(n) * .7) : Math.max(b.words.at(-1).at - q.at + .5, readTime(n) * .75)); t = c.lead + Math.ceil((t - c.lead) / (c.beat / 2)) * c.beat / 2; return q; });
  if (c.vo) { const at = c.cue(s.chat.map(x => x.replace(/^\s*>\s*/, ''))); ms.forEach((q, i) => { const d = Math.max(at(i), i ? ms[i - 1].at + .35 : 0) - q.at; q.at += d; q.t0 = q.me ? q.at : Math.max(q.t0 + d, i ? ms[i - 1].at + .25 : 0); if (q.b.words[0].at < q.at || q.b.words[0].at > q.at + .6) q.b.words.forEach(w => w.at += d); }); }
  const free = (cap ? H * .94 : H * .92) - (y - 26 * U), down = free > 0 ? free / 2 * (cap ? 1 : .84) : 0; if (down) for (const q of ms) { q.y += down; q.e.style.top = q.y + 'px'; if (q.dots) q.dots.style.top = q.y + 'px'; }
  const keys = [[-1, { y: H / 2, z: cap ? 1 : 1.16 }], [0, { y: H / 2, z: cap ? 1 : 1.04 }, .5]]; ms.forEach((q, i) => { const bot = q.y + q.h; if (i && bot > H * .9) keys.push([q.t0 - .05, { y: Math.max(H / 2, bot + H * .1 - H / 2), z: cap ? 1 : 1.04 }, 1.2]); });
  return {
    need: Math.max(t + .55, ms.at(-1).at + readTime(ms.at(-1).n) + 1.1), words: ms.reduce((a, q) => a + q.n, 0) + (cap ? cap.n : 0), energy: 1.1, cues: ms.map(q => [q.at, q.me ? 'pop2' : 'pop', -16, { rate: q.me ? 1.1 : .9 }]), settle: T => T - .3,
    draw(t, T) { aim(c.cam, camera(t, keys, T, { drift: .03 })); cap?.play(t); ms.forEach(q => { q.e.dataset.bleed = 1; const u = t - q.at, p = spring(u, 2.1, .68); set(q.e, { s: Math.max(.01, .55 + .45 * p), y: 34 * U * (1 - p), o: seg(u, 0, .09) }); if (q.b.words[0].at) q.b.words.forEach(w => IN.blur(w, t - w.at, F)); if (q.dots) { const v = t - q.t0, d = spring(v, 2.2, .7); set(q.dots, { s: Math.max(.01, d), o: seg(v, 0, .08) * (u < 0 ? 1 : 0) }); [...q.dots.children].forEach((x, k) => { x.style.transform = `translateY(${f2(-9 * U * Math.max(0, Math.sin(v * 11 - k * .8)))}px)`; }); } }); },
  };
};

/* ---- a terminal: "$ " lines are typed, the others are printed ---- */
K.code = (s, c) => {
  const cap = topline(c, s.say), D = c.T.set.dark, longest = Math.max(...s.code.map(x => x.length)), few = s.code.length < 7, room = W * (P ? .92 : few ? .86 : .76), F = Math.min((few ? 58 : 44) * U, (room - 96 * U) / longest / .575, H * (cap ? .5 : .62) / s.code.length / 1.72), bw = Math.min(room, Math.max(1080 * U, longest * F * .575 + 130 * U)), lh = F * 1.72, bh = 66 * U + s.code.length * lh + 76 * U, y0 = (cap ? H * .59 : H / 2) - bh / 2, x0 = (W - bw) / 2;
  const inn = h('div.inner', { style: { overflow: 'hidden' } }, h('div.chrome', { style: { background: D.card, borderColor: D.line, color: D.dim, height: 58 * U } }, [0, 1, 2].map(() => h('i', { style: { background: D.faint } })), h('span', { text: s.title || '', style: { position: 'absolute', left: 0, right: 0, textAlign: 'center' } }))), win = h('div.browser', { style: { background: D.bg, '--line': D.line } }, inn); c.cam.append(win); box(win, x0, y0, bw, bh);
  let t = c.lead + .25; const cu = [], rows = s.code.map((raw, i) => { const typed = raw.startsWith('$ '), ok = /^\s*[✓✔]/.test(raw), e = h('div.code', { 'data-t': 1, style: { position: 'absolute', left: 48 * U, top: 66 * U + 32 * U + i * lh, fontSize: F, lineHeight: lh + 'px', color: typed ? D.ink : ok ? D.ink : D.dim } }); let ch = []; if (typed) { e.append(h('span', { text: '$ ', style: { color: D.a } })); ch = [...raw.slice(2)].map(x => { const q = h('span', { text: x }); e.append(q); return q; }); } else if (ok) { const m = /^(\s*)([✓✔])(.*)$/.exec(raw); e.append(m[1], h('span', { text: '✓', style: { color: D.a, fontWeight: 700 } }), m[3]); } else e.textContent = raw || ' '; inn.append(e);
    const at = t; let ts = []; if (typed) { const cps = clamp(ch.length / 1.3, 22, 60); ts = ch.map((x, k) => at + k / cps); ts.forEach((q, k) => k % 2 || cu.push([q, 'tick', -26, { rate: .85 + .25 * rand(c.key, k) }])); t = at + ch.length / cps + .3; cu.push([t - .08, 'click2', -19]); t += c.beat * .5; } else { cu.push([at, ok ? 'pop2' : 'tick2', ok ? -20 : -25]); t += ok ? c.beat * .75 : c.beat * .4; } return { e, ch, ts, at, typed, y: y0 + 98 * U + (i + .5) * lh, x1: x0 + 48 * U + Math.min(bw * .5, (raw.length + 2) * F * .55) }; });
  const caret = h('div.caret', { style: { position: 'absolute', margin: 0, background: D.a, width: F * .55 + 'px', height: F * 1.15 + 'px', borderRadius: 3 * U + 'px' } }); inn.append(caret); const z0 = P ? 1.25 : cap ? 1 : 1.75, first = rows[0], end = Math.max(t + .75, cap ? readTime(cap.n) + .5 : 0), cw = F * .565;
  const keys = [[-1, z0 > 1 ? { x: x0 + W / 2 / z0 - 40 * U, y: first.y + 60 * U, z: z0 } : { z: 1 }]]; if (z0 > 1) keys.push([(first.ts.at(-1) || first.at) + .15, { x: W / 2, y: H / 2, z: 1.04 }, .85]);
  const me = {
    need: end, words: Math.min(14, countWords(s.code.join(' ')) * .4), energy: 1.2, in: win, out: win, cues: cu,
    draw(t, T) { const p = spring(t + .04, 1.1, .92); aim(c.cam, camera(t, keys, T, { drift: .03 })); me.z = 1; cap?.play(t); set(win, { p: 2000 * U, y: H * .3 * (1 - p), rx: 16 * (1 - p), s: .94 + .06 * p, o: seg(t, -.02, .1) }); let cx = 0, cy = 0; rows.forEach((r, i) => { const on = t >= r.at; r.e.style.visibility = on || r.typed && i === 0 ? '' : 'hidden'; if (r.typed) { let k = 0; r.ch.forEach((q, j) => { const v = t + STILL >= r.ts[j]; q.style.opacity = v ? 1 : 0; if (v) k = j + 1; }); if (on || i === 0) { cx = (k + 2) * cw; cy = i; } } else if (on) { cx = 0; cy = i + 1; } }); const k = r => 66 * U + 32 * U + r * lh + (lh - F * 1.15) / 2; caret.style.left = 48 * U + cx + 3 * U + 'px'; caret.style.top = k(Math.min(cy, rows.length - 1)) + 'px'; caret.style.opacity = cy < rows.length && ((t * 1.8) % 1 < .6 || rows[cy]?.typed && t < (rows[cy].ts.at(-1) || 0)) ? 1 : 0; },
  };
  const cw0 = rows.find(r => r.typed && r.ch.length); if (cw0) { const a = cw0.ch[0].getBoundingClientRect(), b = cw0.ch.at(-1).getBoundingClientRect(); me.cw = (b.right - a.left) / cw0.ch.length; } const real = me.cw; if (real) { const d0 = me.draw; me.draw = (t, T) => { d0(t, T); caret.style.left = 48 * U + (parseFloat(caret.style.left) - 48 * U - 3 * U) / cw * real + 3 * U + 'px'; }; }
  return me;
};

/* ---- many things at once: a tilted wall that keeps moving ---- */
K.wall = (s, c) => {
  const cols = P ? 3 : 5, w = W * (P ? .4 : .27), g = 26 * U, srcs = s.wall, hs = srcs.map(q => FILM.shots[q] ? w * clamp(FILM.shots[q].h / FILM.shots[q].w, .56, 1.3) : w * .56), wall = h('div', { style: { left: 0, top: 0, width: W, height: H, transformStyle: 'preserve-3d' } }), tr = []; c.cam.append(wall);
  for (let k = 0; k < cols; k++) { const lane = h('div', { style: { position: 'absolute', left: W / 2 + (k - cols / 2) * (w + g), top: 0, width: w } }); let y = 0, i = 0; while (y < H * 2.6 && i < 40) { const j = (k * 3 + i * (1 + k % 2) + i) % srcs.length, q = srcs[j], sh = FILM.shots[q], T = [c.T.set.light, c.T.set.accent, c.T.set.dark, c.T.set.tint][(k + i * 2 + j) % 4], e = h('div', { style: { position: 'absolute', left: 0, top: y, width: w, height: hs[j], borderRadius: `calc(${22 * U}px*var(--rd))`, overflow: 'hidden', background: T.bg, color: T.ink, boxShadow: `0 ${20 * U}px ${50 * U}px ${-20 * U}px rgba(0,0,0,.4)`, display: 'flex', alignItems: 'flex-end', padding: sh ? 0 : 26 * U, fontSize: 36 * U, fontWeight: 620, letterSpacing: '-.035em', lineHeight: 1.08, textAlign: 'left' } }, sh ? h('img', { src: sh.src, style: { width: '100%', height: '100%', objectFit: 'cover', objectPosition: '50% 0' } }) : h('span', { text: q })); lane.append(e); y += hs[j] + g; i++; } wall.append(lane); tr.push({ lane, len: y }); }
  const b = s.say && caption(s.say, c, { cls: 'big' }), scrim = b && h('div', { style: { left: 0, top: 0, width: W, height: H, background: `radial-gradient(ellipse 60% 46% at 50% 50%, ${c.T.bg} 34%, transparent)` } }); if (b) { c.cam.append(scrim, b.el); b.place(sizeOf(countWords(s.say)), W * (P ? .84 : .62), H * .5); place(b, W / 2, H / 2); b.time(c.lead + c.beat); } const end = b ? b.done + .9 : 2.4;
  return { need: end, words: b ? countWords(s.say) : 0, energy: 1.8, cues: [[0, 'whoosh_long', -20]], draw(t, T) { aim(c.cam, camera(t, [[-1, { z: 1.25 }], [0, { z: 1 }, .5]], T)); const p = E.out5(seg(t, -.1, 1.6)); wall.style.transformOrigin = '50% 50%'; set(wall, { p: 1700 * U, rx: 30, r: -13, s: 1.12, o: b ? 1 - .35 * seg(t, c.lead + c.beat - .1, c.lead + c.beat + .4) : 1 }); tr.forEach(({ lane, len }, k) => { const d = k % 2 ? 1 : -1; set(lane, { y: -len / 2 + H / 2 + d * (H * .55 * (1 - p) - 62 * U * t) }); }); if (b) { scrim.style.opacity = f2(.94 * seg(t, c.lead + c.beat - .1, c.lead + c.beat + .4)); b.play(t); } } };
};

/* ---- footage; launch.py has already cut it into frames ---- */
/* the frames of a video or of Blender; the last 24 are kept */
const reel = q => { const seen = new Map(); return k => { if (!seen.has(k)) { if (seen.size > 24) seen.delete(seen.keys().next().value); seen.set(k, fetch(`${q().dir}/${String(k + 1).padStart(5, '0')}.jpg`).then(a => a.blob()).then(createImageBitmap)); } return seen.get(k); }; };
K.clip = (s, c) => {
  const q = FILM.clips[c.i], card = s.frame === 'card', cap = card ? topline(c, s.say) : null, r = q.w / q.h, mw = W * (P ? .92 : .74), mh = H * (cap ? .64 : .8), fw = card ? Math.min(mw, mh * r) : W, fh = card ? fw / r : H, x = (W - fw) / 2, y = card ? (cap ? cap.box.y + cap.box.h + 44 * U : (H - fh) / 2) : 0, cv = h('canvas', { width: q.w, height: q.h, style: { width: '100%', height: '100%', objectFit: 'cover', display: 'block' } }), fr = h(card ? 'div.browser' : 'div', { style: { overflow: 'hidden' } }, h('div.inner', { style: { overflow: 'hidden' } }, cv)), g = cv.getContext('2d'), load = reel(() => q); c.cam.append(fr); box(fr, x, y, fw, fh);
  const low = !card && s.say ? caption(s.say, c) : null, up = P && !!c.vo, shade = low && (up ? topShade() : h('div', { style: { left: -20, right: -20, bottom: -20, height: H * .52, background: 'linear-gradient(transparent, rgba(0,0,0,.72))', width: W + 40 } })); if (low) { c.wrap.append(shade, low.el); shade.style.position = 'absolute'; onPicture(low.el); low.place(base() * (P ? .108 : .078), W * .84, H * .3); place(low, W / 2, H * (up ? .24 : P ? .76 : .83)); low.time(c.lead); }
  return { need: q.n / q.fps + .05, words: s.say ? countWords(s.say) : 0, energy: 1.4, in: card ? fr : null, out: card ? fr : null, notes: (s.say && readTime(countWords(s.say)) > q.n / q.fps + .4) ? ['the clip is too short for its words'] : [], cues: [], draw(t, T) { aim(c.cam, camera(t, [[-1, { z: 1 }]], T, { drift: card ? .04 : .06 })); if (card) { const p = spring(t + .05, 1.1, .92); set(fr, { p: 2000 * U, y: H * .3 * (1 - p), rx: 18 * (1 - p), s: .93 + .07 * p, o: seg(t, 0, .1) }); } cap?.play(t); low?.play(t); const k = clamp(picNo(t, q.fps), 0, q.n - 1); return load(k).then(b => g.drawImage(b, 0, 0, q.w, q.h)); } };
};

/* ---- a thing in a real place, for a film that has "real": the page says what it is, when each word comes and in which colours; blend.py draws the frames ---- */
K.blender = (s, c) => {
  const v = s.blender, B = FILM.brief, T = c.T, kind = /\.(glb|gltf|obj|stl|ply|fbx|usdz)$/i.test(v) ? 'model' : v === 'logo' ? 'logo' : FILM.shots[v] ? 'device' : 'title', cap = topline(c, s.say), cv = h('canvas', { style: { left: 0, top: 0, width: '100%', height: '100%' } }), g = cv.getContext('2d'), load = reel(() => FILM.blends[c.i]);
  c.bg.append(cv); if (cap && !/^(studio|stage)$/.test(s.set || B.real.set)) { c.bg.append(topShade()); onPicture(cap.el); }
  const parts = kind === 'title' ? plain(v).split(/\s+/) : [''], soon = i => c.lead + .1 + i * .2, said = c.cue(parts, soon), cue = said.guess ? soon : said, at = parts.map((_, i) => Math.max(.02, cue(i))), last = at[at.length - 1], rgb = q => /(\d+),\s*(\d+),\s*(\d+)/.exec(q).slice(1).map(x => x / 255), material = s.material || B.real.material || (kind === 'title' ? 'chrome' : 'plastic');
  return { need: Math.max(last + 1.6, kind === 'title' ? 0 : 3.8, cap ? readTime(cap.n) : 0), words: cap ? cap.n : 0, energy: 1.8, heavy: 1, settle: () => last + 1.1, cues: kind === 'title' ? at.map(t => [t + .08, 'thud', -15]) : [[c.lead, 'whoosh3', -18], [c.lead + .5, 'glass', -22]],
    job: secs => ({ kind, secs, material, at, text: kind === 'title' ? v : '', font: FILM.font ? 'Own' : film.look.font, colours: { ground: rgb(T.bg), ink: rgb(T.ink), a: rgb(T.a), a2: B.accent2 ? rgb(T.a2) : null }, room: cap ? [.78, .5] : [.8, .64], up: cap ? -.1 : 0 }),
    draw(t) { cap?.play(t); const q = FILM.blends?.[c.i]; if (!q) return; const k = clamp(picNo(t, q.fps), 0, q.n - 1); if (film.dry) { film.dry.push([c.i, k]); return; } if (cv.width !== q.w) { cv.width = q.w; cv.height = q.h; } return load(k).then(b => g.drawImage(b, 0, 0, q.w, q.h)); } };
};

/* ---- end card: name, one line, one action, then stillness ---- */
K.logo = (s, c) => {
  const B = FILM.brief, src = B.logo && FILM.icons[B.logo], hasMark = !!(src || B.icon), S = 170 * U, line = typeof s.logo === 'string' ? s.logo : '', T = c.T, rad = S * .27 * film.look.rd, held = film.scenes.at(-1)?.kind === 'pin';
  const nm = text(B.name, { letters: true, cls: 'fx-wave' }); c.cam.append(nm.el); const fs = base() * (hasMark && !P ? .17 : .2), room = one => { nm.el.style.whiteSpace = one ? 'nowrap' : ''; return nm.em = fit(nm.el, fs, W * (P ? .86 : hasMark ? .6 : .8), H * .3); };
  if (room(1) < fs * .5) { room(0); const x = nm.words.map(w => w.el.getBoundingClientRect()); nm.el.style.width = Math.max(...x.map(r => r.right)) - Math.min(...x.map(r => r.left)) + 2 + 'px'; }      // the name stands on one line; only a very long one gets two, and the mark stays beside it
  const nw = nm.el.getBoundingClientRect().width, cy = H * (line || s.cta ? (P ? .42 : .4) : .5), gap = 40 * U, tot = nw + (hasMark && !P ? S + gap : 0);
  const nx = (W - tot) / 2 + (hasMark && !P ? S + gap : 0), ny = P && hasMark ? cy + Math.max(S * .72, S * .32 + nm.el.getBoundingClientRect().height / 2) : cy; place(nm, nx, ny, 0, .5); const mx = P ? W / 2 - S / 2 : (W - tot) / 2, my = P ? cy - S * .75 : cy - S / 2;
  const tile = hasMark && h('div.sq', { style: { left: mx, top: my, width: S, height: S, borderRadius: rad + 'px', background: 'var(--a)', color: 'var(--onA)', zIndex: 9 } }, src ? null : icon(B.icon, S * .54, 2.1)), im = src && h('img', { src, style: { left: mx, top: my, width: S, height: S, objectFit: 'contain', zIndex: 10 } }), nD = 26, dots = hasMark ? [...Array(nD * 2)].map((_, i) => { const e = h('div', { style: { left: 0, top: 0, width: 15 * U, height: 15 * U, borderRadius: '50%', background: i % 3 ? 'var(--a)' : 'var(--hot)' } }); c.cam.append(e); return e; }) : []; if (tile) c.cam.append(tile); if (im) c.cam.append(im);
  const t1 = hasMark ? .3 + c.lead : 0; nm.words.forEach((w, i) => { w.at = t1 + i * .12; }); const t2 = c.lead + Math.ceil((t1 + .5) / c.beat) * c.beat, tl = line && caption(line, c, { fx: 'blur' }); if (tl) { c.cam.append(tl.el); tl.place(base() * .062, W * (P ? .84 : .66), H * .18); place(tl, W / 2, ny + nm.box.h / 2 + 40 * U, .5, 0); tl.time(t2); }
  const t3 = tl ? Math.max(tl.done - .1, t2 + c.beat) : t2, url = (q => q === s.cta ? '' : q)(s.url || B.url), bt = s.cta && h('div.btn', { 'data-t': 1, style: { fontSize: 42 * U } }, h('span', { text: s.cta }), icon('arrow-right')), ub = url && h('div.t.cap', { text: url, style: { fontSize: (s.cta ? 34 : 44) * U, color: !s.cta ? 'var(--a)' : T.dark || film.look.land ? 'var(--ink)' : 'var(--dim)' } }); let y = tl ? tl.box.y + tl.box.h + 58 * U : ny + nm.box.h / 2 + 60 * U; if (bt) { c.cam.append(bt); place(bt, W / 2, y, .5, 0); y += bt.box.h + 30 * U; } if (ub) { c.cam.append(ub); place(ub, W / 2, y, .5, 0); }
  const cur = bt ? cursor(c) : null, click = t3 + .95, still = bt ? click + .3 : t3 + (ub ? .4 : .1), end = still + 1.35, bx = bt && bt.box;
  return {
    need: end, words: countWords(line) + 2, energy: 2, mark: tile || null, markRadius: rad, markFill: T.a, settle: () => end - .15,
    cues: [[t1 - .08, hasMark ? 'pop' : 'impact', -12], [t1, 'glass', -20], ...(bt ? [[t3, 'pop2', -17], [click, 'click', -10], [click + .06, 'chime', -19]] : [[t3, 'chime', -21]])],
    draw(t) {
      const tt = Math.min(t, still + 1), g = spring(t - t1, 1.6, .82), mid = P ? 0 : W / 2 - S / 2 - mx; aim(c.cam, camera(tt, [[-1, { z: 1.1 }], [0, { z: 1 }, .55]], 8, { drift: .012 }));
      if (tile) { const j = Math.exp(-7 * Math.max(0, t - .12)) * Math.sin(20 * Math.max(0, t - .12)) * .13; if (im) { set(tile, { x: mid * (1 - g), s: Math.max(.01, 1 - E.in(seg(t, .06, .26))), o: t < .27 && !held ? 1 : 0 }); set(im, { x: mid * (1 - g), s: held ? 1 : Math.max(.01, spring(t - .16, 2.3, .52)), r: held ? 0 : -24 * (1 - spring(t - .16, 1.8, .7)), o: held || t > .16 ? 1 : 0 }); } else { set(tile, { x: mid * (1 - g), s: 1 + j }); drawIcon(tile.firstChild, held ? 1 : E.out(seg(t, .08, .5))); } }
      dots.forEach((e, i) => { const k = i < nD ? 0 : 1, u = t - .14 - k * .05, p = E.out5(seg(u, 0, .75)), a = TAU * (i % nD + k * .5) / nD, r = S * (.55 + (1.15 + k * .55) * p); set(e, { x: mx + mid * (1 - g) + S / 2 + Math.cos(a) * r - 7.500 * U, y: my + S / 2 + Math.sin(a) * r - 7.500 * U, s: Math.max(.01, (1 - k * .3) * (1 - p) * 1.3), o: u > 0 && p < .985 ? 1 : 0 }); });
      nm.words.forEach(w => { IN.wave(w, t - w.at, nm.em); }); if (tile && !P) nm.el.style.transform = `translateX(${f2(-60 * U * (1 - g))}px)`;
      tl?.play(t); if (bt) { const q = spring(t - t3, 2.2, .6), pr = E.out(seg(t, click - .02, click + .05)) * (1 - spring(t - click - .05, 3, .7)); set(bt, { s: Math.max(.01, .6 + .4 * q) * (1 - .07 * pr), y: 24 * U * (1 - q), o: seg(t, t3, t3 + .1) }); bt.style.filter = pr > .02 ? `brightness(${f2(1 + .22 * pr)})` : ''; cur(tt, [{ t: t3 + .1, x: W * .74, y: H * 1.05 }, { t: click - .1, x: bx.cx + bx.w * .2, y: bx.cy + bx.h * .15, dur: .75 }, { t: click - .06, x: bx.cx + bx.w * .2, y: bx.cy + bx.h * .15, click: 1 }]); }
      if (ub) { const q = spring(t - t3 - .12, 1.8, .95); set(ub, { y: 18 * U * (1 - q), o: seg(t, t3 + .12, t3 + .35) }); }
    },
  };
};
