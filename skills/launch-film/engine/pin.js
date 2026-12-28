'use strict';
/* The logo stands still in the centre, and flat scenes cut around it on the beat.
   The form comes from viral-hook-launch (atharvamhaske) and launch-video-skill (SiddDevZ), both MIT. The scenes and the code are our own.
   All colours of the quick part are equally bright: only the hue changes, so the film does not flash. */
{
  const el = (b, style, ...kids) => { const e = h('div', { style: { position: 'absolute', ...style } }, ...kids); b.append(e); return e; };
  const draw = (b, ...kids) => { const g = svg('svg', { viewBox: `0 0 ${W} ${H}`, style: 'position:absolute;inset:0;width:100%;height:100%' }, ...kids); b.append(g); return g; };
  const disc = (r, fill, x = W / 2, y = H / 2, o = {}) => svg('circle', { cx: x, cy: y, r, fill, ...o });
  const turn = (e, deg) => e.setAttribute('transform', `rotate(${f2(deg)} ${W / 2} ${H / 2})`);
  const ring = (n, f) => [...Array(n)].map((_, i) => f(TAU * i / n, i));
  const tile = (b, s, name, bg, fg, x, y) => el(b, { left: x - s / 2, top: y - s / 2, width: s, height: s, borderRadius: s * .24, background: bg, color: fg, display: 'flex', alignItems: 'center', justifyContent: 'center' }, icon(name, s * .52, 2.1));
  /* a strong colour of this hue with a fixed brightness (relative luminance) */
  const even = (hue, C, Y) => { let a = 0, z = 1; for (let i = 0; i < 18; i++) { const m = (a + z) / 2; lumOf([m, C, hue]) < Y ? a = m : z = m; } return fitC([a, C, hue]); };

  /* Every scene: (box, g, q) => (u, d) => draws it u seconds after its cut; d: how long it stays.
     g: colours {bg, ink, hi, lo, two, all}; q: one item {icon, title}; S: size of the logo; A: all that they share */
  const SCENE = {
    plain: () => () => {},
    name(b, g, q, S, A) { const e = A.beside(b, A.name, S * .74, g.ink); return u => set(e, { x: -26 * U * (1 - E.out5(seg(u, 0, .3))) }); },
    thing(b, g, q, S, A) {
      const Z = P ? W * .62 : H * .6, x = P ? W / 2 : W * .245, y = P ? H * .25 : H / 2, e = el(b, { left: x - Z / 2, top: y - Z / 2, width: Z, height: Z, color: g.hi }, icon(q.icon, Z, 2.1)), w = q.title && A.beside(b, q.title, S * .62, g.ink);
      return (u, d) => { const p = E.out5(seg(u, 0, .35)); set(e, { x: P ? 0 : -60 * U * (1 - p) + 16 * U * u, y: P ? -60 * U * (1 - p) : 0, r: -5 * (1 - p) + 2.500 * u, s: .92 + .08 * p }); w && set(w, { x: 18 * U * (1 - p) }); };
    },
    rays(b, g) { const n = 16, R = Math.hypot(W, H), G = svg('g', {}, ring(n, a => svg('path', { d: `M${W / 2} ${H / 2}L${W / 2 + R * Math.cos(a)} ${H / 2 + R * Math.sin(a)}L${W / 2 + R * Math.cos(a + TAU / n / 2)} ${H / 2 + R * Math.sin(a + TAU / n / 2)}Z`, fill: g.two }))); draw(b, G); return u => turn(G, 14 * u); },
    target(b, g, q, S) { const r = [...Array(8)].map((_, i) => disc(1, i % 2 ? g.two : g.hi)); draw(b, ...r); return u => r.forEach((e, i) => e.setAttribute('r', f2((8 - i) * S * .82 - S * .2 + S * .55 * E.out(seg(u, 0, .5)) + S * .3 * u))); },
    flower(b, g, q, S) {
      const n = 11, G = svg('g', {}, ring(n, a => svg('ellipse', { cx: W / 2, cy: H / 2 - S * 1.75, rx: S * .58, ry: S * 1.25, fill: g.hi, transform: `rotate(${360 * a / TAU} ${W / 2} ${H / 2})` })));
      draw(b, G, disc(S * .98, g.two)); return u => { G.style.transformOrigin = '50% 50%'; G.style.transform = `rotate(${f2(20 * u)}deg) scale(${f2(.72 + .28 * spring(u, 2.2, .6))})`; };
    },
    record(b, g, q, S) {
      const R = Math.min(W, H) * .43, G = svg('g', {}, svg('path', { d: `M${W / 2} ${H / 2}L${W / 2 - R * .3} ${H / 2 - R}A${R} ${R} 0 0 1 ${W / 2 + R * .3} ${H / 2 - R}Z`, fill: '#fff', opacity: .13 }), svg('path', { d: `M${W / 2} ${H / 2}L${W / 2 - R * .3} ${H / 2 + R}A${R} ${R} 0 0 0 ${W / 2 + R * .3} ${H / 2 + R}Z`, fill: '#fff', opacity: .13 }));
      draw(b, disc(R, '#141216'), ...[.6, .69, .78, .87, .95].map(k => disc(R * k, 'none', W / 2, H / 2, { stroke: '#fff', 'stroke-opacity': .16, 'stroke-width': 2.5 * U })), G, disc(S * .98, g.hi)); return u => turn(G, 24 + 70 * u);
    },
    sun(b, g, q, S) {
      const D = disc(S * 1.62, g.hi);
      const wave = (y, a, fill) => { let d = `M${-W * .2} ${H / 2 + y * S}`; for (let i = -1; i < 9; i++) d += `q${W * .0875} ${(i % 2 ? 1 : -1) * a * U} ${W * .175} 0`; return svg('path', { d: d + `V${H * 1.1}H${-W * .2}Z`, fill }); };
      const L = [wave(.86, 78, g.two), wave(1.42, 64, g.mid), wave(2.1, 60, g.lo)]; draw(b, D, ...L);
      return u => { D.setAttribute('cy', f2(H / 2 + S * .3 * (1 - E.out(seg(u, 0, .5))))); L.forEach((e, i) => e.setAttribute('transform', `translate(${f2((i % 2 ? 1 : -1) * (24 + 26 * i) * U * u)} 0)`)); };
    },
    eye(b, g, q, S) {
      const w = Math.min(W * .47, S * 3.7), hh = S * 1.75, d = k => `M${W / 2 - w} ${H / 2}Q${W / 2} ${H / 2 - 2 * hh * k} ${W / 2 + w} ${H / 2}Q${W / 2} ${H / 2 + 2 * hh * k} ${W / 2 - w} ${H / 2}Z`, white = svg('path', { d: d(1), fill: '#fff' });
      draw(b, white, disc(S * 1.3, g.two), disc(S * .98, g.lo)); return u => white.setAttribute('d', d(.72 + .28 * spring(u, 2.4, .6)));
    },
    badge(b, g, q, S, A) {
      const R = S * 2.35, r = S * 1.68, fs = S * .34, dot = '  •  ', pt = (a, l) => `${W / 2 + l * Math.cos(a)} ${H / 2 + l * Math.sin(a)}`, id = 'round' + b.dataset.k, edge = ring(56, (a, i) => pt(a, i % 2 ? R : R * 1.075)).join('L');
      const list = [A.name, ...A.words], long = () => A.wide(list.join(dot) + dot, fs, 700); while (list.length > 1 && long() > TAU * r * 1.1) list.pop();      // as many words as go round once, else the same words again
      const line = (list.join(dot) + dot).repeat(Math.max(1, Math.round(TAU * r / long()))), G = svg('g', {}, svg('path', { d: `M${edge}Z`, fill: g.hi, stroke: g.hi, 'stroke-width': 16 * U, 'stroke-linejoin': 'round' }), svg('text', { fill: g.lo, 'font-size': fs, 'font-weight': 700, 'xml:space': 'preserve' }, svg('textPath', { href: '#' + id, textLength: TAU * r * .998 }, line)));
      draw(b, svg('defs', {}, svg('path', { id, d: `M${W / 2 - r} ${H / 2}a${r} ${r} 0 1 1 ${2 * r} 0a${r} ${r} 0 1 1 ${-2 * r} 0` })), G, disc(S * 1.36, 'none', W / 2, H / 2, { stroke: g.lo, 'stroke-width': 5 * U }));
      return u => turn(G, 26 * u);
    },
    stamp(b, g, q, S, A) {
      const w = S * 2.7, hh = S * 3.5, sheet = i => { const n = 9, m = 12, r = S * .085, dots = []; for (let k = 0; k <= n; k++) for (const y of [0, hh]) dots.push(svg('circle', { cx: w * k / n, cy: y, r, fill: g.bg })); for (let k = 1; k < m; k++) for (const x of [0, w]) dots.push(svg('circle', { cx: x, cy: hh * k / m, r, fill: g.bg })); return svg('svg', { viewBox: `0 0 ${w} ${hh}`, style: `width:${w}px;height:${hh}px;display:block` }, svg('rect', { width: w, height: hh, fill: '#fff' }), ...dots, svg('rect', { x: S * .24, y: S * .24, width: w - S * .48, height: hh - S * .48, fill: i ? g.two : g.mid })); };
      const all = [-2, -1, 1, 2, 0].map(k => { const e = el(b, { left: W / 2 - w / 2, top: H / 2 - hh / 2, width: w, height: hh }, sheet(k)), Q = A.icons[(k + 5) % A.icons.length]; if (k && Q) e.append(h('div', { style: { position: 'absolute', left: w / 2 - S * .75, top: hh / 2 - S * .75, color: g.hi } }, icon(Q, S * 1.5, 1.7))); return [e, k]; });
      return u => all.forEach(([e, k]) => set(e, { x: k * w * 1.1 * (.55 + .45 * E.out5(seg(u, 0, .45))), r: k * 1.6 * (1 - E.out(seg(u, 0, .5))) }));
    },
    clock(b, g, q, S) {
      const R = Math.min(W, H) * .41, tick = ring(12, a => svg('line', { x1: W / 2 + R * .86 * Math.cos(a), y1: H / 2 + R * .86 * Math.sin(a), x2: W / 2 + R * .95 * Math.cos(a), y2: H / 2 + R * .95 * Math.sin(a), stroke: g.lo, 'stroke-width': 12 * U, 'stroke-linecap': 'round' })), hand = (l, w, c) => svg('line', { x1: W / 2, y1: H / 2, x2: W / 2, y2: H / 2 - R * l, stroke: c, 'stroke-width': w * U, 'stroke-linecap': 'round' }), a = hand(.62, 26, g.lo), m = hand(.8, 16, g.two);
      draw(b, disc(R, g.hi), ...tick, a, m); return u => { turn(a, 300 + 22 * u); turn(m, 40 + 264 * E.io(seg(u, 0, .9)) + 30 * u); };
    },
    toggle(b, g, q, S) {
      const w = S * 4.7, hh = S * 2, t = el(b, { left: W / 2 - hh / 2, top: H / 2 - hh / 2, width: w, height: hh, borderRadius: hh / 2 }), k = el(b, { left: W / 2 - S * .84, top: H / 2 - S * .84, width: S * 1.68, height: S * 1.68, borderRadius: '50%', background: '#fff', boxShadow: `0 ${10 * U}px ${30 * U}px rgba(0,0,0,.22)` });
      return (u, d) => { const p = E.io(seg(u, d * .22, d * .22 + .22)); set(t, { x: -(w - hh) * p }); t.style.background = p > .5 ? g.two : g.lo; };
    },
    bar(b, g, q, S, A) {
      const hh = S * 1.5, w = W * .5 + S * .75 - W * (P ? .04 : .07), e = el(b, { left: W / 2 - S * .75, top: H / 2 - hh / 2, width: w, height: hh, borderRadius: hh / 2, background: '#fff', boxShadow: `0 ${18 * U}px ${50 * U}px rgba(0,0,0,.16)` }), s = hh * .66;
      let t; for (const x of A.asks) { t?.remove(); t = A.beside(b, x, S * .44, '#1b1b20', W / 2 - S * .75 + w - s - hh * .3, true); if (parseFloat(t.style.fontSize) > S * .27) break; } const full = t.textContent; el(e, { right: hh * .17, top: hh * .17, width: s, height: s, borderRadius: '50%', background: g.two, color: '#fff', display: 'flex', alignItems: 'center', justifyContent: 'center' }, icon('arrow-up', s * .5, 2.6));
      return (u, d) => { t.textContent = full.slice(0, Math.ceil(full.length * seg(u, -.05, d * .55))); };
    },
    note(b, g, q, S, A) {
      const w = P ? W * .5 + S * .66 - W * .04 : Math.min(W * .46, S * 5.3), hh = S * 1.42, e = [2, 1, 0].map(k => el(b, { left: W / 2 - S * .7 + k * 20 * U, top: H / 2 - hh / 2 + k * 40 * U, width: w - k * 40 * U, height: hh, borderRadius: S * .36, background: k ? `rgba(255,255,255,${k > 1 ? .32 : .58})` : '#fff', boxShadow: k ? '' : `0 ${18 * U}px ${50 * U}px rgba(0,0,0,.16)` })), x = S * 1.5;
      const m = w - x - S * .2; [[A.name, .3, 680, '#17171b'], [q.title || A.words[0] || '', .27, 460, '#55555f']].forEach(([s, z, wt, c], i) => A.fitLine(el(e[2], { left: x, top: hh * (i ? .52 : .2), fontSize: S * z, fontWeight: wt, color: c, whiteSpace: 'nowrap', letterSpacing: '-.02em', lineHeight: 1.1 }, s), m)); el(e[2], { right: S * .26, top: hh * .16, fontSize: S * .19, color: '#8a8a94' }, P ? '' : 'now');
      return u => e.forEach((x, i) => set(x, { y: i < 2 ? -34 * U * (2 - i) * (1 - E.out5(seg(u, 0, .4))) : 0 }));
    },
    dock(b, g, q, S, A) {
      const n = P ? 2 : 3, gap = S * 1.16, z = S * .92, w = gap * (2 * n + 1) + S * .3, hh = S * 1.62; el(b, { left: W / 2 - w / 2, top: H / 2 - hh / 2, width: w, height: hh, borderRadius: S * .42, background: g.ink === '#fff' ? 'rgba(255,255,255,.24)' : 'rgba(0,0,0,.08)' });
      const t = []; for (let k = -n; k <= n; k++) if (k) t.push([tile(b, z, A.icons[(k + 7) % A.icons.length], g.all[(k + 8) % g.all.length], '#fff', W / 2 + k * gap, H / 2), k]);
      const tip = el(b, { left: W / 2, top: H / 2 - S * 1.62, transform: 'translateX(-50%)', background: '#fff', color: '#17171b', fontSize: S * .27, fontWeight: 600, letterSpacing: '-.02em', padding: `${S * .12}px ${S * .26}px`, borderRadius: S * .2, whiteSpace: 'nowrap' }, A.name); el(b, { left: W / 2 - S * .09, top: H / 2 - S * 1.17, width: S * .18, height: S * .18, background: '#fff', transform: 'rotate(45deg)' }); tip.style.zIndex = 2;
      return (u, d) => t.forEach(([e, k]) => { const near = Math.exp(-(((k - lerp(-n, n, E.io(seg(u, 0, Math.max(.7, d))))) / 1.1) ** 2)); set(e, { s: 1 + .2 * near, y: -14 * U * near }); });
    },
    list(b, g, q, S, A) {
      const rh = S * 1.42, w = P ? W * .92 : S * 6.4, x0 = P ? W * .04 : W / 2 - S * .74; el(b, { left: P ? W / 2 - S * .74 : x0, top: H / 2 - rh / 2, width: P ? W * .5 + S * .7 : w, height: rh, borderRadius: S * .34, background: g.ink === '#fff' ? 'rgba(255,255,255,.2)' : 'rgba(0,0,0,.07)' });
      A.beside(b, A.name, S * .42, g.ink, W * .96, true); const e = [-3, -2, -1, 1, 2, 3].map(k => { const Q = A.list[(k + A.list.length * 3 + (k > 0 ? -1 : 0)) % A.list.length], r = el(b, { left: 0, top: 0, width: W, height: H, opacity: 1 - .2 * Math.abs(k) }); tile(r, S * .84, Q.icon || A.icons[(k + 6) % A.icons.length], g.all[(k + 7) % g.all.length], '#fff', W / 2, H / 2 + k * rh); const t = A.beside(r, Q.title || A.name, S * .42, g.ink, W * .96, true); t.style.top = parseFloat(t.style.top) + k * rh + 'px'; return [r, k]; });
      return u => e.forEach(([r, k]) => set(r, { y: k * 40 * U * (1 - E.out5(seg(u, 0, .45))), o: 1 - .2 * Math.abs(k) }));
    },
    orbit(b, g, q, S, A) {
      const n = 9, R = (P ? W : H) * .375, t = ring(n, (a, i) => [tile(b, S * .82, A.icons[i % A.icons.length], g.all[(i + 1) % g.all.length], '#fff', W / 2, H / 2), a]); const c = draw(b, disc(R, 'none', W / 2, H / 2, { stroke: g.ink, 'stroke-opacity': .28, 'stroke-width': 4 * U })); b.prepend(c);
      return u => { const p = .6 + .4 * spring(u, 1.7, .72); t.forEach(([e, a]) => set(e, { x: R * p * Math.cos(a + .55 * u), y: R * p * Math.sin(a + .55 * u) })); };
    },
    wall(b, g, q, S, A) {
      const n = P ? 9 : 5, rh = H / n, fs = rh * .98, rows = [...Array(n)].map((_, i) => { const w = [A.name, ...A.words][i % (A.words.length + 1)], e = el(b, { left: 0, top: i * rh, height: rh, lineHeight: rh + 'px', fontSize: fs, fontWeight: 760, letterSpacing: '-.045em', whiteSpace: 'pre', color: i % 2 ? g.hi : g.ink }, `${w}   `.repeat(Math.ceil(W * 2.4 / (fs * .5 * (w.length + 3))))); return [e, i]; });
      el(b, { left: W / 2 - S * .92, top: H / 2 - S * .92, width: S * 1.84, height: S * 1.84, borderRadius: S * .5, background: g.bg }); return u => rows.forEach(([e, i]) => set(e, { x: (i % 2 ? -1 : 1) * 210 * U * u - (i % 2 ? .1 : .55) * W * .8 }));
    },
    phone(b, g, q, S, A) {
      const p = S * .62, w = p * 4 + S * .34, hh = Math.min(H * .94, p * 9.2), top = H / 2 - hh / 2; el(b, { left: W / 2 - w / 2 - S * .09, top: top - S * .09, width: w + S * .18, height: hh + S * .18, borderRadius: S * .56, background: '#121216' }); const scr = el(b, { left: W / 2 - w / 2, top, width: w, height: hh, borderRadius: S * .47, background: g.two, overflow: 'hidden' });
      el(scr, { left: w / 2 - S * .32, top: S * .13, width: S * .64, height: S * .18, borderRadius: S * .1, background: '#121216' }); el(scr, { left: S * .26, top: S * .11, fontSize: S * .17, fontWeight: 650, color: '#fff' }, '9:41'); let i = 0; const t = [];
      for (let y = -3; y <= 4; y++) for (let x = -2; x < 2; x++) if (!(y >= 0 && y < 2 && x >= -1 && x < 1)) { i++; t.push(tile(b, p * .76, A.icons[(i * 5 + y + 9) % A.icons.length], g.all[(i * 3 + y + 9) % g.all.length], '#fff', W / 2 + (x + .5) * p, H / 2 + (y - .5) * p)); }
      return u => t.forEach((e, k) => { const m = spring(u - (k % 7) * .012, 2.6, .7); set(e, { s: .6 + .4 * m }); });
    },
    keys(b, g, q, S) {
      const p = S * 1.24, t = []; ['1234567890', 'QWERTYUIOP', 'ASDFGHJKL;', 'ZXCVBNM,./', '1234567890'].forEach((r, j) => [...r].forEach((x, i) => { const k = i - 4 - (j === 0 || j === 4 ? 1 : 0), X = W / 2 + (k + (j - 2) * .3) * p, y = H / 2 + (j - 2) * p, me = j === 2 && k === 0; if (X < -p || X > W + p) return; const e = el(b, { left: X - S * .56, top: y - S * .56, width: S * 1.12, height: S * 1.12, borderRadius: S * .26, background: me ? g.two : g.key, color: g.lo, boxShadow: me ? '' : `0 ${S * .07}px 0 ${g.lo}`, display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: S * .4, fontWeight: 600 }, me ? '' : x); t.push([e, Math.hypot(k, j - 2)]); }));
      return u => t.forEach(([e, r]) => { const v = u * 9 - r; set(e, { y: v > 0 && v < 1.6 ? S * .06 * Math.sin(v / 1.6 * Math.PI) : 0 }); });
    },
    month(b, g, q, S) {
      const p = S * 1.22, t = []; for (let y = -2; y <= 2; y++) for (let x = -3; x <= 3; x++) { const d = (y + 2) * 7 + x + 3 - 1, on = !x && !y, e = el(b, { left: W / 2 + x * p - S * .55, top: H / 2 + y * p - S * .55, width: S * 1.1, height: S * 1.1, borderRadius: S * .26, background: g.ink === '#fff' ? 'rgba(255,255,255,.17)' : 'rgba(0,0,0,.06)', color: g.ink, fontSize: S * .3, fontWeight: 600, padding: `${S * .14}px ${S * .18}px` }, on || d < 1 || d > 31 ? '' : String(d)); t.push([e, Math.abs(x) + Math.abs(y)]); }
      return u => t.forEach(([e, r]) => { const m = spring(u - r * .02, 2.4, .7); set(e, { s: .7 + .3 * m, o: seg(u, r * .015 - .04, r * .015 + .05) }); });
    },
    chips(b, g, q, S, A) {
      const hh = S * 1.06, p = S * 1.28, n = P ? 11 : 7, row = [...Array(n)].map((_, i) => { const e = el(b, { left: 0, top: H / 2 + (i - (n - 1) / 2) * p - hh / 2, height: hh, display: 'flex', gap: S * .2, whiteSpace: 'nowrap' }); for (let k = 0; k < 16; k++) { const w = A.words[(k + i * 2) % A.words.length] || A.name, on = (k * 3 + i) % 5 === 0; e.append(h('div', { style: { height: hh, lineHeight: hh + 'px', padding: `0 ${S * .42}px`, borderRadius: hh / 2, fontSize: S * .38, fontWeight: 600, letterSpacing: '-.02em', background: on ? g.hi : g.ink === '#fff' ? 'rgba(255,255,255,.17)' : 'rgba(0,0,0,.07)', color: on ? g.lo : g.ink } }, w)); } return e; });
      el(b, { left: W / 2 - S * .78, top: H / 2 - S * .78, width: S * 1.56, height: S * 1.56, borderRadius: S * .44, background: g.bg }); return u => row.forEach((e, i) => set(e, { x: (i % 2 ? -1 : 1) * 120 * U * u - W * (.25 + .11 * ((i * 7) % 4)) }));
    },
    map(b, g, q, S) {
      const line = (x1, y1, x2, y2, w, c = g.road) => svg('line', { x1: W * x1, y1: H * y1, x2: W * x2, y2: H * y2, stroke: c, 'stroke-width': w * U }), G = svg('g', {}, svg('path', { d: `M${-W * .1} ${H * .9}C${W * .25} ${H * .7} ${W * .3} ${H * 1.05} ${W * .62} ${H * .86}S${W * .9} ${H * .5} ${W * 1.1} ${H * .62}`, fill: 'none', stroke: g.two, 'stroke-width': 130 * U }), line(-.1, .3, 1.1, .16, 34), line(-.1, .66, 1.1, .47, 34), line(.16, -.1, .27, 1.1, 34), line(.5, -.1, .57, 1.1, 46), line(.82, -.1, .8, 1.1, 34), line(-.1, .48, 1.1, .32, 16), line(.34, -.1, .43, 1.1, 16), line(.68, -.1, .7, 1.1, 16), line(-.1, .06, 1.1, -.02, 16), line(-.1, .98, 1.1, .74, 16));
      const r = S * .88, Y = H / 2, X = W / 2, pin = svg('path', { d: `M${X - r} ${Y}A${r} ${r} 0 1 1 ${X + r} ${Y}C${X + r} ${Y + r * .95} ${X + r * .3} ${Y + r * 1.35} ${X} ${Y + r * 1.95}C${X - r * .3} ${Y + r * 1.35} ${X - r} ${Y + r * .95} ${X - r} ${Y}Z`, fill: g.lo }), sh = svg('ellipse', { cx: X, cy: Y + r * 2, rx: r * .5, ry: r * .14, fill: '#000', opacity: .22 });
      draw(b, G, sh, pin); return u => { G.setAttribute('transform', `translate(${f2(X)} ${f2(Y + r * 2)}) scale(${f2(1.22 - .1 * E.out(seg(u, 0, .6)) - .03 * u)}) translate(${-X} ${-(Y + r * 2)})`); };
    },
    page(b, g, q, S, A) {
      const f = A.shot, w = P ? W * 1.1 : W * .66, hh = w * .62, e = el(b, { left: W / 2 - w / 2, top: H / 2 - hh / 2, width: w, height: hh, borderRadius: 26 * U, overflow: 'hidden', background: '#fff', boxShadow: `0 ${30 * U}px ${90 * U}px rgba(0,0,0,.28)` }, h('img', { src: f.src, style: { position: 'absolute', left: 0, top: 52 * U, width: w } }), h('div', { style: { position: 'absolute', left: 0, top: 0, width: w, height: 52 * U, background: '#ececf0' } }, [0, 1, 2].map(i => h('div', { style: { position: 'absolute', left: (24 + i * 30) * U, top: 17 * U, width: 18 * U, height: 18 * U, borderRadius: '50%', background: ['#ff5f57', '#febc2e', '#28c840'][i] } }))));
      el(b, { left: W / 2 - S * .8, top: H / 2 - S * .8, width: S * 1.6, height: S * 1.6, borderRadius: S * .46, background: '#fff', boxShadow: `0 ${14 * U}px ${50 * U}px rgba(0,0,0,.3)` }); return u => set(e, { s: 1.06 - .06 * E.out5(seg(u, 0, .5)), y: 24 * U * (1 - E.out5(seg(u, 0, .5))) });
    },
    picture(b, g, q, S, A) { const m = A.photo, k = Math.max(W / m.width, H / m.height) * 1.04, e = el(b, { left: W / 2 - m.width * k / 2, top: H / 2 - m.height * k / 2 }, h('img', { src: m.src, style: { width: m.width * k, height: m.height * k, display: 'block' } })); return u => set(e, { s: 1.08 - .05 * u }); },
    line(b, g, q, S, A) { const t = A.say; b.append(t.el); return u => t.play(u + t.from); },
  };
  const SHAPE = ['rays', 'target', 'flower', 'record', 'sun', 'eye', 'badge', 'stamp', 'clock'], TOOL = ['dock', 'phone', 'list', 'keys', 'month', 'map', 'orbit'];

  K.pin = (s, c) => {
    const B = FILM.brief, S = 170 * U, items = s.pin.map(item), pics = items.filter(q => q.icon), words = items.map(q => q.title).filter(Boolean), L = TONES.light, src = B.logo && FILM.icons[B.logo], key = (...k) => rand(c.key, 'pin', ...k);
    const layer = h('div', { style: { position: 'absolute', left: 0, top: 0, width: W, height: H, overflow: 'hidden' } }); c.wrap.append(layer);
    const icons = [...new Set(pics.map(q => q.icon))]; for (const x of ['check', 'plus', 'arrow-right', 'lock', 'mic', 'paperclip']) if (icons.length < 6) icons.push(x);
    /* the palette: the brand colour first, then colours far from it on the wheel, all with the same brightness. A brand in black and white stays black and white */
    const grey = TONES.C < .04, far = (a, b) => Math.abs(((a - b) % 360 + 540) % 360 - 180), clear = x => far(x, 85) < 42 ? (far(x, 38) < far(x, 142) ? 34 : 145) : x, hue = [clear(TONES.H)], Y = .225, wheel = [265, 350, 145, 300, 28, 195, 325]; if (TONES.two) hue.push(clear(TONES.two[2])); while (hue.length < 5) { const last = hue[hue.length - 1]; hue.push(wheel.filter(x => hue.every(q => far(x, q) > 26)).reduce((a, x) => far(x, last) + 40 * key('hue', x) > far(a, last) + 40 * key('hue', a) ? x : a)); }
    const all = grey ? [.3, .4, .22, .36, .26].map(l => css([l, 0, 0])) : hue.map(x => css(even(x, far(x, 30) < 24 ? .185 : .23, Y)));
    const strong = i => { const x = hue[i % 5], o = hue[(i + 1 + Math.floor(key('two', i) * 3)) % 5]; return grey ? { bg: all[i % 5], ink: '#fff', hi: css([.93, 0, 0]), mid: css([.62, 0, 0]), lo: css([.16, 0, 0]), two: css([.5, 0, 0]), key: css([.93, 0, 0]), road: css([.5, 0, 0]), all: all.filter((_, k) => k !== i % 5) } : { bg: all[i % 5], ink: '#fff', hi: css(fitC([.9, .1, x + (key('hi', i) < .5 ? 0 : 60)])), mid: css(even(x, .16, .36)), lo: css(fitC([.27, .09, x])), two: css(even(o, .23, .29)), key: css(fitC([.93, .05, x])), road: css(even(x, .16, .36)), all: all.filter((_, k) => k !== i % 5) }; };
    const soft = (dark, i) => ({ ...strong(i), all, bg: dark ? css([.16, Math.min(TONES.C, .025), TONES.H]) : css([.965, Math.min(TONES.C, .012), TONES.H]), ink: dark ? '#fff' : '#17171b', hi: dark ? all[i % 5] : all[(i + 1) % 5], mid: css(grey ? [dark ? .4 : .75, 0, 0] : even(hue[i % 5], .15, dark ? .12 : .55)), lo: dark ? css([.93, grey ? 0 : .05, hue[i % 5]]) : css(fitC([.25, grey ? 0 : .08, hue[i % 5]])), key: dark ? css([.3, .02, TONES.H]) : '#fff', road: dark ? css([.3, .02, TONES.H]) : css([.88, .01, TONES.H]) });
    /* what the scenes share: the words, and a line that stands beside the logo, or below it in a tall film */
    const fitLine = (e, room) => { const w = e.getBoundingClientRect().width; if (w > room) e.style.fontSize = parseFloat(e.style.fontSize) * room / w + 'px'; return e; };
    const beside = (b, str, size, color, right = W * .96, always) => { const e = el(b, { left: 0, top: 0, fontSize: size, fontWeight: 640, letterSpacing: '-.035em', lineHeight: 1, color, whiteSpace: 'nowrap' }, str); if (P && !always) { fitLine(e, W * .86); const r = e.getBoundingClientRect(); e.style.left = W / 2 - r.width / 2 + 'px'; e.style.top = H / 2 + S * .85 + 'px'; } else { const x = W / 2 + S * .68; fitLine(e, right - x); e.style.left = x + 'px'; e.style.top = H / 2 - e.getBoundingClientRect().height / 2 + 'px'; } return e; };
    const wide = (str, size, wt) => { const e = el(layer, { fontSize: size, fontWeight: wt, whiteSpace: 'pre' }, str), w = e.getBoundingClientRect().width; e.remove(); return w; };
    const shot = FILM.shots.home, photo = [...new Set(Object.values(FILM.pictures || {}).flat().filter(q => q.src && !q.frames).map(q => q.src))].map(x => IMG[x]).find(m => m && m.width);
    const A = { name: B.name, words: words.length ? words : [B.name], icons, list: items, asks: [...[s.say, ...B.scenes.map(q => q.logo)].filter(x => typeof x === 'string').map(plain), ...items.map(q => q.title).filter(x => /\s/.test(x)), B.name], fitLine, beside, wide, shot, photo };

    /* the deal: shapes and things first, tools when there is time to see them */
    const mix = (list, k) => list.map((x, i) => [key(k, x, i), x]).sort((a, b) => a[0] - b[0]).map(q => q[1]), shape = mix(SHAPE, 'shape'), tool = mix(TOOL, 'tool'), thing = pics.map(q => ['thing', q]), own = [shot && ['page'], photo && ['picture']].filter(Boolean), last = ['wall', 'chips'].sort(() => key('last') - .5);
    const some = () => [shape.shift() || tool.shift() || 'plain'], big = () => own.shift() || [tool.shift() || shape.shift() || 'plain'];
    const quick = [some(), some(), ['name'], some(), some(), some()], mid = [], slow = [big(), ['note', items[0]], [last[0]], big(), [last[1]]]; let k = 0;
    while (thing.length) { mid.push(thing.shift()); if (k++ % 2 && (shape.length || tool.length)) mid.push(k % 4 ? big() : some()); } mid.splice(3, 0, ['bar']); if (key('toggle') < .5) mid.push(['toggle']);
    const b = c.beat, unit = Math.max(.11, b / 4), plan = [...quick.map(q => [q, unit, 0]), ...mid.map(q => [q, unit * 2, 1]), ...slow.map(q => [q, Math.max(.42, b), 2])];
    if (s.say) { const t = caption(s.say, c); t.el.style.position = 'absolute'; A.say = t; plan.push([['line'], 0, 2]); }
    const mark = h('div.sq', { style: { position: 'absolute', left: W / 2 - S / 2, top: H / 2 - S / 2, width: S, height: S, borderRadius: S * .27 * Math.max(.5, film.look.rd) + 'px', background: src ? '#fff' : L.a, color: L.onA, zIndex: 50 } }, src ? h('img', { src, style: { width: S * .72, height: S * .72, objectFit: 'contain' } }) : B.icon ? icon(B.icon, S * .54, 2.1) : h('span', { text: B.name[0], style: { fontSize: S * .56, fontWeight: 700, letterSpacing: '-.04em' } }));
    let at = -1, sum = c.lead; const sets = plan.map(([[name, q], d, part], i) => {
      const g = part === 0 ? strong(i) : name === 'picture' || part === 1 && i % 4 !== 2 || part === 2 && i % 2 ? strong(i) : soft(part === 2 ? i % 4 < 2 : i % 8 < 4, i), box = h('div', { style: { position: 'absolute', left: 0, top: 0, width: W, height: H, overflow: 'hidden', background: g.bg, color: g.ink }, 'data-k': i }); layer.append(box);
      if (name === 'line') { const t = A.say; box.append(t.el); t.el.style.color = g.ink; t.el.style.setProperty('--a', g.ink === '#fff' ? css(fitC([.86, .14, TONES.H])) : L.a); t.place(base() * .075, W * (P ? .84 : .7), H * .26); place(t, W / 2, H / 2 + S * .82, .5, 0); t.time(.12); t.from = 0; d = Math.max(b * 3, readTime(t.n) + .5, t.done + .6); }
      const from = at; at = sum + d; sum += d; return { name, box, g, from: i ? from : -1, d, draw: SCENE[name](box, g, q || items[i % items.length], S, A) };
    });
    const voice = c.vo ? c.v0 + c.vo.dur : 0, end = Math.max(sum, voice); layer.append(mark);
    return {
      need: end, words: s.say ? A.say.n : 0, energy: 2.2, subs: !!c.vo, settle: () => end - .1, moments: () => sets.map((q, i) => (i ? q.from : c.lead) + Math.min(q.d * .8, 1.6)),
      cues: sets.slice(1).map((q, i) => [q.from, i < sets.length - 2 ? 'tick' : 'thud', i < 5 ? -20 : -17, { rate: .92 + .16 * key('r', i) }]),
      under: t => { const { g } = sets.findLast(q => q.from <= t) || sets[0]; return { ...g, a: g.hi, dark: g.ink === '#fff' }; },
      draw(t) { const u = t + STILL + 1e-4; let k = sets.length - 1; while (k && sets[k].from > u) k--; sets.forEach((q, i) => { q.box.style.display = i === k ? '' : 'none'; }); sets[k].draw(u - Math.max(0, sets[k].from), sets[k].d); },
    };
  };
}
