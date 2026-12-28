'use strict';
/* Compiles the brief into a timeline and draws any moment of it. launch.py injects window.FILM before this runs. */
let TONES, film;
/* tones: usual ground, second ground, rare ground. acts: the backgrounds of each chapter in turn. hue: how far a chapter moves the accent, in degrees */
const LOOKS = {
  studio: { tones: ['light', 'dark', 'accent'], hue: [0, 32, -34, 64], acts: [{ light: 'plain', dark: 'horizon', accent: 'aurora' }, { light: 'glow', dark: 'plain', accent: 'plain' }, { light: 'plain', dark: 'glow', accent: 'silk' }, { light: 'glow', dark: 'silk', accent: 'aurora' }],
    font: 'Geist', wt: 600, wt2: 560, ls: '-.052em', rd: 1, rb: 1, fx: ['blur', 'zoom'], via: ['zoom', 'push', 'blur', 'stairs', 'stack', 'slit', 'mosaic'] },
  paper: { warm: 1, tones: ['tint', 'accent', 'dark'], hue: [0, 40, -28, 90], acts: [{ tint: 'plain', dark: 'glow', accent: 'plain' }, { tint: 'glow', dark: 'plain', accent: 'silk' }],
    font: 'Instrument', wt: 600, wt2: 550, ls: '-.045em', rd: .7, rb: .55, fx: ['rise', 'block'], via: ['stairs', 'push', 'blur', 'slit', 'stack', 'whip'] },
  night: { tones: ['dark', 'light', 'accent'], hue: [0, 38, -42, 72], acts: [{ dark: 'glow', light: 'plain', accent: 'aurora' }, { dark: 'plain', light: 'glow', accent: 'plain' }, { dark: 'horizon', light: 'plain', accent: 'silk' }, { dark: 'silk', light: 'glow', accent: 'aurora' }],
    font: 'Geist', wt: 560, wt2: 520, ls: '-.05em', rd: 1.1, rb: 1.6, fx: ['glow', 'blur'], via: ['blur', 'zoom', 'push', 'slit', 'mosaic', 'stack'] },
  vivid: { tones: ['accent', 'light', 'dark'], hue: [0, 80, -62, 150], acts: [{ accent: 'aurora', light: 'glow', dark: 'glow' }, { accent: 'plain', light: 'plain', dark: 'aurora' }, { accent: 'silk', light: 'glow', dark: 'plain' }],
    font: 'Bricolage', wt: 700, wt2: 600, ls: '-.045em', rd: 1.5, rb: 3, fx: ['wave', 'rise'], via: ['stairs', 'push', 'zoom', 'stack', 'mosaic', 'whip'] },
  /* for told stories: a serif face, dark rooms and paper, slow soft changes */
  story: { warm: 1, tones: ['dark', 'tint', 'accent'], hue: [0], acts: [{ dark: 'glow' }, { dark: 'aurora' }, { dark: 'silk' }],
    font: 'Iserif', small: 'Instrument', big: 1.2, rest: .5, wt: 400, wt2: 400, ls: '-.022em', rd: .6, rb: .8, fx: ['blur'], soft: 'fade', via: ['ink', 'tear', 'zoom', 'blur'] },
  mono: { tones: ['light', 'dark', 'accent'], hue: [0], acts: [{}], font: 'Hanken', wt: 700, wt2: 600, ls: '-.055em', rd: .5, rb: .4, fx: ['block', 'rise', 'decode'], via: ['push', 'stairs', 'slit', 'whip'] },
  /* white, and the colour of the brand that rises from below; a deep and a full version of the same colour; light letters that glow while they arrive; the marked word is heavy and runs into a brighter tone */
  bloom: { own: (H, C) => ({ calm: 1, light: { bg: [.994, 0, H], ink: [.19, .012, H] }, tint: { bg: [.975, Math.min(C, .012), H], ink: [.19, .012, H] }, dark: H > 15 && H < 125 ? { bg: [.2, Math.min(C * .22, .03), H], card: [.27, Math.min(C * .28, .04), H] } : { bg: [.335, Math.min(C * .52, .085), H], card: [.4, Math.min(C * .55, .09), H] } }), two: ([L, C, H]) => [clamp(L + .1, .7, .86), C, H - 4], tones: ['light', 'dark', 'accent'], hue: [0, 0, 28, -30], acts: [{ light: 'bloom', tint: 'bloom', dark: 'bloom', accent: 'bloom' }], end: 'rings',
    font: 'Geist', wt: 440, wt2: 440, heavy: 720, ls: '-.048em', rd: 1.05, rb: 1.4, fx: ['neon'], via: ['tide', 'zoom', 'blur', 'push', 'tide', 'slit'] },
  /* a landscape under a wide sky: sharp and woven of small cells where words stand alone, out of focus behind cards; letters are typed in the brand colour */
  field: { land: 1, own: (H, C) => ({ calm: 1, light: { bg: [.95, .012, 230], ink: [.24, Math.min(C * .3, .045), H], card: [1, 0, 0] }, tint: { bg: [.95, .012, 230], ink: [.24, Math.min(C * .3, .045), H] }, dark: { bg: [.36, .045, 245], ink: [1, 0, 0], card: [.27, .03, 245] } }), tones: ['light', 'dark', 'accent'], hue: [0], acts: [{ accent: 'plain' }], num: 1,
    font: 'Geist', wt: 620, wt2: 560, ls: '-.052em', rd: 1.1, rb: 1.6, fx: ['caret'], via: ['blur', 'zoom', 'push', 'blur', 'fade'] },
  /* flat themes: solid colours, no light and no soft shadows. own: their grounds, from the hue and the strength of the accent; sh: the edge of cards and buttons */
  flat: { own: (H, C) => ({ light: { bg: [.975, .012, H] }, tint: { bg: [.9, Math.min(C, .07), H] }, dark: { bg: [.235, Math.min(C, .075), H], card: [.31, Math.min(C, .09), H] } }), sh: 'none', tones: ['accent', 'light', 'dark'], hue: [0, 46, -50, 130], acts: [{}],
    font: 'Hanken', wt: 800, wt2: 660, ls: '-.055em', rd: 1, rb: 1.3, fx: ['rise', 'zoom', 'block'], via: ['push', 'stairs', 'mosaic', 'slit', 'whip', 'dots'] },
  swiss: { own: H => ({ light: { bg: [.935, 0, 0], ink: [.14, 0, 0] }, tint: { bg: [.985, 0, 0], ink: [.14, 0, 0] }, dark: { bg: [.17, 0, 0], ink: [.97, 0, 0], card: [.23, 0, 0] } }), sh: '0 0 0 .2rem var(--ink)', tones: ['light', 'accent', 'dark'], hue: [0], acts: [{}],
    font: 'Hanken', wt: 700, wt2: 560, ls: '-.05em', rd: 0, rb: 0, fx: ['rise', 'snap'], via: ['push', 'slit', 'whip', 'stairs'] },
  pastel: { own: (H, C) => ({ light: { bg: [.965, .022, H], ink: [.26, .06, H] }, tint: { bg: [.9, Math.min(C, .065), H], ink: [.27, .08, H] }, dark: { bg: [.31, Math.min(C, .09), H], card: [.38, Math.min(C, .1), H] }, accent: [.83, Math.min(C, .115), H] }), sh: 'none', tones: ['tint', 'accent', 'dark'], hue: [0, 75, -80, 160], acts: [{}],
    font: 'Bricolage', wt: 700, wt2: 600, ls: '-.045em', rd: 1.7, rb: 3, fx: ['wave', 'rise'], via: ['stairs', 'dots', 'push', 'mosaic', 'stack'] },
  terminal: { own: H => ({ light: { bg: [.2, .025, H], ink: [.95, .03, H], card: [.25, .03, H] }, tint: { bg: [.24, .03, H], ink: [.95, .03, H], card: [.29, .03, H] }, dark: { bg: [.14, .015, H], ink: [.95, .03, H], card: [.19, .02, H] } }), sh: '0 0 0 .18rem var(--a)', tones: ['dark', 'light', 'accent'], hue: [0], acts: [{}],
    font: 'Mono', wt: 600, wt2: 500, ls: '-.055em', big: .84, rd: .2, rb: .15, fx: ['decode', 'snap'], via: ['flash', 'slit', 'mosaic', 'whip'] },
  /* printed paper, shown at 12 pictures a second */
  zine: { step: 12, own: (H, C) => ({ light: { bg: [.935, .026, 88], ink: [.19, .02, 60], card: [.985, .012, 90] }, tint: { bg: [.86, .05, 82], ink: [.19, .02, 60], card: [.985, .012, 90] }, dark: { bg: [.21, .012, 60], ink: [.95, .025, 88], card: [.28, .014, 60] } }), sh: '.8rem 1rem 0 rgba(20,15,8,.32)', tones: ['light', 'accent', 'tint'], hue: [0, 60, -60], acts: [{}],
    font: 'Bricolage', wt: 800, wt2: 640, ls: '-.04em', rd: 0, rb: 0, fx: ['snap', 'block'], via: ['tear', 'whip', 'dots', 'push'] },
};
/* a chapter never moves the brand colour into mustard or olive: then it moves the other way */
const hueOf = (hue, d) => { const muddy = x => { x = (x + 360) % 360; return x > 62 && x < 128; }; return d && muddy(hue + d) && !muddy(hue) ? (muddy(hue - d) ? 0 : -d) : d; };
const LEAD = .12;                                                         // a scene's own clock starts this much before its cut
/* pre: seconds both scenes show before the cut; post: after it; tail: how long the arrival still moves */
const VIA = {
  cut: { pre: 0, post: 0, tail: .45, sound: [], draw(u, a, b) { set(b.wrap, { s: 1 + .055 * (1 - E.expo(seg(u, 0, .45))) }); } },
  flash: { pre: .04, post: 0, tail: .4, sound: [[0, 'thud', -12]], draw(u, a, b) { film.flash.style.visibility = u < .14 ? 'visible' : 'hidden'; film.flash.style.opacity = f2(u < 0 ? .7 : .85 * (1 - seg(u, 0, .14))); if (u >= 0) set(b.wrap, { s: 1 + .09 * (1 - E.expo(seg(u, 0, .4))) }); } },
  fade: { pre: .42, post: .42, sound: [], draw(u, a, b) { b.root.style.opacity = f2(E.io(seg(u, -.42, .42))); } },
  /* ink runs into the paper: the next scene shows where it is wet */
  ink: { pre: .5, post: .55, sound: [[-.4, 'whoosh_long', -27]], draw(u, a, b, v) {
    const p = seg(u, -.5, .55), R0 = Math.hypot(W, H), k = v.b.key; let d = ''; for (let j = 0; j < 6; j++) { const cx = j ? W * (.08 + .84 * rand(k, j, 'x')) : v.x, cy = j ? H * (.08 + .84 * rand(k, j, 'y')) : v.y, g = E.in(clamp((p - (j ? .05 + .07 * j : 0)) / .82)) ** .9, r = R0 * (j ? .5 : .95) * g; if (r < 2) continue; const n = 220, q = []; for (let i = 0; i < n; i++) { const a0 = i / n * TAU, w = 1 + .15 * Math.sin(a0 * 3 + j * 2 + p * 2) + .08 * Math.sin(a0 * 5 + j * 5 - p) + .045 * Math.sin(a0 * 11 + j) + .02 * Math.sin(a0 * 19 + j * 3); q.push(`${f2(cx + r * w * Math.cos(a0))} ${f2(cy + r * w * Math.sin(a0))}`); } d += 'M' + q.join('L') + 'Z'; }
    b.root.style.clipPath = p >= 1 ? '' : `path("${d || 'M0 0'}")`; } },
  /* the old scene is torn away like paper; its white edge shows */
  tear: { pre: .36, post: .5, sound: [[-.3, 'whoosh3', -17], [-.12, 'whoosh', -22]], draw(u, a, b, v) {
    const p = E.io(seg(u, -.36, .5)), n = 46, L = [], M = []; const at = lerp(-.12, 1.12, p) * W; for (let i = 0; i <= n; i++) { const y = i / n * H, w = (rand(v.b.key, i) - .5) * 26 * U + Math.sin(i * .55 + rand(v.b.key, 'w') * 9) * 26 * U + (y / H - .5) * -W * .1; L.push([at + w, y]); M.push([at + w + (15 + 17 * rand(v.b.key, i, 'm')) * U, y]); }
    const poly = q => `polygon(0 0,${q.map(([x, y]) => `${f2(x)}px ${f2(y)}px`).join(',')},0 100%)`; b.root.style.clipPath = poly(L); v.disc ||= a.root.appendChild(h('div', { style: { position: 'absolute', inset: 0, zIndex: 70, background: '#f6f1e6', filter: `drop-shadow(${8 * U}px 0 ${10 * U}px rgba(0,0,0,.4))` } })); v.disc.style.clipPath = 'none'; v.edge ||= v.disc.appendChild(h('div', { style: { position: 'absolute', inset: 0, background: '#fbf7ee' } })); v.disc.style.background = 'none'; v.edge.style.clipPath = poly(M); set(a.wrap, { x: 60 * U * p, r: .5 * p }); extraSpeed = Math.max(extraSpeed, 16 * U * Math.sin(Math.PI * p)); } },
  /* printed dots grow until they are the next scene */
  dots: { pre: .4, post: .4, sound: [[-.34, 'whoosh3', -20]], draw(u, a, b, v) {
    const g = 46 * U, p = seg(u, -.4, .4), n = Math.ceil(W / g) + 2, m = Math.ceil(H / g / .866) + 2, [dx, dy] = v.dir; let d = ''; for (let y = -1; y < m; y++) for (let x = -1; x < n; x++) { const cx = (x + (y & 1) / 2) * g, cy = y * g * .866, s = ((cx / W - .5) * -dx + (cy / H - .5) * -dy) + .5 + .12 * ((cy / H - .5) * Math.abs(dx) + (cx / W - .5) * Math.abs(dy)), r = .64 * g * E.io(clamp((p * 1.75 - s) / .7)); if (r > .4) d += `M${f2(cx - r)} ${f2(cy)}a${f2(r)} ${f2(r)} 0 1 0 ${f2(2 * r)} 0a${f2(r)} ${f2(r)} 0 1 0 ${f2(-2 * r)} 0`; }
    b.root.style.clipPath = p >= 1 ? '' : `path("${d || 'M0 0'}")`; } },
  blur: { pre: .2, post: .22, sound: [[-.12, 'whoosh3', -21]], draw(u, a, b) {
    const p = seg(u, -.2, .22); set(a.wrap, { b: 26 * U * E.in(seg(p, 0, .7)), s: 1 + .07 * E.in(p), o: 1 - seg(p, .38, .72) }); set(b.wrap, { b: 26 * U * (1 - E.out(seg(p, .3, 1))), s: .95 + .05 * E.out(p), o: seg(p, .3, .62) }); b.bg.style.opacity = f2(E.io(seg(p, .15, .8))); } },
  zoom: { pre: .28, post: .1, tail: .5, sound: [[-.16, 'whoosh2', -17]], draw(u, a, b, v) {
    const p = E.in(seg(u, -.28, .08)); a.wrap.style.transformOrigin = b.wrap.style.transformOrigin = `${f2(v.x)}px ${f2(v.y)}px`;
    set(a.wrap, { s: Math.exp(1.9 * p), o: 1 - seg(u, -.03, .07), b: 7 * U * seg(p, .4, 1) }); set(b.wrap, { s: .58 + .42 * E.expo(seg(u, -.09, .5)), o: seg(u, -.07, .05) }); b.bg.style.opacity = f2(seg(u, -.09, .05)); } },
  push: { pre: .24, post: .3, sound: [[-.1, 'whoosh', -18]], draw(u, a, b, v) { const p = E.io5(seg(u, -.24, .3)), [x, y] = v.dir; set(a.root, { x: -x * W * p, y: -y * H * p }); set(b.root, { x: x * W * (1 - p), y: y * H * (1 - p) }); } },
  flood: { pre: .2, post: .3, sound: [[-.18, 'whoosh', -19]], draw(u, a, b, v) {
    const R = Math.max(Math.hypot(v.x, v.y), Math.hypot(W - v.x, v.y), Math.hypot(v.x, H - v.y), Math.hypot(W - v.x, H - v.y)) * 1.03;
    const r1 = R * E.io(seg(u, -.2, .16)), r2 = R * E.io(seg(u, -.1, .3)); v.disc ||= a.root.appendChild(h('div', { style: { position: 'absolute', inset: 0, zIndex: 70, background: a.tn.name === 'accent' ? b.tn.bg : a.tn.a } }));
    v.disc.style.clipPath = `circle(${f2(r1)}px at ${f2(v.x)}px ${f2(v.y)}px)`; b.root.style.clipPath = `circle(${f2(r2)}px at ${f2(v.x)}px ${f2(v.y)}px)`; extraSpeed = Math.max(extraSpeed, u < .25 ? 22 * U : 0); } },
  stairs: { pre: .34, post: .24, sound: [[-.3, 'whoosh3', -19]], draw(u, a, b, v) {
    const n = 7, poly = d => { const pts = []; for (let i = 0; i < n; i++) { const k = v.dir[0] >= 0 ? i : n - 1 - i, p = E.io(seg(u, -.34 + d + k * .034, -.02 + d + k * .034)); P ? pts.push([p * 100, i / n * 100], [p * 100, (i + 1) / n * 100]) : pts.push([i / n * 100, 100 - p * 100], [(i + 1) / n * 100, 100 - p * 100]); } return 'polygon(' + (P ? '0 0,' : '0 100%,') + pts.map(q => `${f2(q[0])}% ${f2(q[1])}%`).join(',') + (P ? ',0 100%)' : ',100% 100%)'); };
    v.disc ||= a.root.appendChild(h('div', { style: { position: 'absolute', inset: 0, zIndex: 70, background: a.tn.name !== 'accent' ? a.tn.a : a.kind === 'picture' ? a.tn.bg : a.tn.ink } })); v.disc.style.clipPath = poly(0); b.root.style.clipPath = poly(.07); extraSpeed = Math.max(extraSpeed, 22 * U); } },
  dive: { pre: .6, post: .34, sound: [[-.5, 'whoosh_long', -17], [0, 'thud', -13]], draw(u, a, b, v) {
    const p = seg(u, -.6, 0); a.wrap.style.transformOrigin = `${f2(v.x)}px ${f2(v.y)}px`; set(a.wrap, { s: Math.exp(Math.log(v.zoom) * p ** 2.6), x: (W / 2 - v.x) * E.io(p), y: (H / 2 - v.y) * E.io(p) });
    b.root.style.clipPath = `circle(${f2(Math.hypot(W, H) * .52 * E.io(seg(u, -.02, .34)))}px at 50% 50%)`; if (u < .3) extraSpeed = Math.max(extraSpeed, 26 * U * p); } },
  iris: { pre: .5, post: .06, sound: [[-.36, 'whoosh', -17], [.05, 'impact', -14]], draw(u, a, b, v) {
    const p = E.io5(seg(u, -.5, .05)), r = v.rect; a.root.style.zIndex = 5; a.root.style.clipPath = `inset(${f2(lerp(0, r.y, p))}px ${f2(lerp(0, W - r.x - r.w, p))}px ${f2(lerp(0, H - r.y - r.h, p))}px ${f2(lerp(0, r.x, p))}px round ${f2(lerp(0, r.rad, seg(p, 0, .6)))}px)`;
    a.wrap.style.transformOrigin = `${f2(r.x + r.w / 2)}px ${f2(r.y + r.h / 2)}px`; set(a.wrap, { s: 1 - .72 * p, o: 1 - seg(p, .55, .95) }); v.disc ||= a.root.appendChild(h('div', { style: { position: 'absolute', inset: 0, zIndex: 80, background: r.fill } })); v.disc.style.opacity = f2(seg(p, .35, .97)); extraSpeed = Math.max(extraSpeed, 20 * U * Math.sin(Math.PI * p)); } },
  /* the old scene steps back like a card, the next one slides over it */
  stack: { pre: .3, post: .36, sound: [[-.14, 'whoosh3', -17]], draw(u, a, b) {
    const p = E.io5(seg(u, -.3, .36)); film.stage.style.background = a.tn.dark ? '#000' : a.tn.ink; set(a.root, { s: 1 - .13 * p, y: -H * .05 * p }); a.root.style.borderRadius = f2(56 * U * seg(p, 0, .3)) + 'px'; a.root.style.filter = `brightness(${f2(1 - .45 * p)})`;
    set(b.root, { y: H * (1 - p) }); b.root.style.borderRadius = f2(56 * U * (1 - seg(p, .6, 1))) + 'px'; } },
  /* a slit opens from the middle */
  slit: { pre: .3, post: .3, tail: .5, sound: [[-.28, 'whoosh3', -18]], draw(u, a, b, v) {
    const p = E.io5(seg(u, -.3, .3)), q = f2(50 * (1 - p)), up = v.dir[1] || P; b.root.style.clipPath = up ? `inset(${q}% 0)` : `inset(0 ${q}%)`; set(b.wrap, { s: 1.14 - .14 * E.expo(seg(u, -.1, .5)) }); set(a.wrap, { s: 1 + .05 * p });
    v.disc ||= b.root.appendChild(h('div', { style: { position: 'absolute', inset: 0, zIndex: 70 } })); const w = 12 * U * (1 - p); v.disc.style.boxShadow = 'none'; v.disc.style.background = up ? `linear-gradient(${b.tn.a},${b.tn.a}) 0 ${q}%/100% ${f2(w)}px no-repeat` : 'none'; v.disc.style.inset = up ? `${q}% 0` : `0 ${q}%`; v.disc.style.background = 'none'; v.disc.style[up ? 'borderBlock' : 'borderInline'] = `${f2(w)}px solid ${b.tn.a}`; extraSpeed = Math.max(extraSpeed, 30 * U * Math.sin(Math.PI * p)); } },
  /* squares open in a wave */
  mosaic: { pre: .4, post: .32, sound: [[-.34, 'whoosh3', -18], [-.1, 'pop2', -24]], draw(u, a, b, v) {
    const n = P ? 5 : 9, g = W / n, m = Math.ceil(H / g), far = Math.hypot(W, H); let d = '';
    for (let y = 0; y < m; y++) for (let x = 0; x < n; x++) { const cx = (x + .5) * g, cy = (y + .5) * H / m, w = Math.hypot(cx - v.x, cy - v.y) / far * .42 + .08 * rand(v.b.key, x, y), r = (g / 2 + 1) * E.io(seg(u, -.4 + w, -.14 + w)); if (r > .3) d += `M${f2(cx - r)} ${f2(cy - r)}h${f2(2 * r)}v${f2(2 * r)}h${f2(-2 * r)}z`; }
    b.root.style.clipPath = `path("${d || 'M0 0'}")`; extraSpeed = Math.max(extraSpeed, 16 * U); } },
  /* the colour of the film rises like water until it fills the frame, and sinks again in the next scene */
  tide: { pre: .46, post: .62, sound: [[-.42, 'whoosh_long', -19]], draw(u, a, b, v) {
    const col = b.tn.set.accent.bg, y = u < 0 ? lerp(1, -.8, seg(u, -.46, 0) ** 1.7) : lerp(-.8, 1, 1 - (1 - seg(u, 0, .62)) ** 2.2); v.disc ||= b.root.appendChild(h('div', { style: { position: 'absolute', left: 0, top: 0, width: W, height: H * 1.8, zIndex: 70, background: `linear-gradient(transparent, ${col.replace('rgb(', 'rgba(').replace(')', ',.55)')} 22%, ${col} 44%)` } }));
    v.disc.style.transform = `translateY(${f2(H * y)}px)`; b.bg.style.opacity = u < 0 ? 0 : 1; set(a.wrap, { y: -H * .06 * E.in(seg(u, -.46, 0)) }); set(b.wrap, { y: H * .05 * (1 - E.out5(seg(u, .05, .62))), o: u < 0 ? 0 : 1 }); } },
  /* a fast pan that is cut in the middle */
  whip: { pre: .18, post: 0, tail: .5, sound: [[-.14, 'whoosh2', -15]], draw(u, a, b, v) {
    const [x, y] = v.dir, p = E.in(seg(u, -.18, 0)), q = 1 - E.expo(seg(u, 0, .5)); if (u < 0) { b.root.style.visibility = 'hidden'; set(a.wrap, { x: -x * W * .5 * p, y: -y * H * .5 * p }); } else set(b.wrap, { x: x * W * .42 * q, y: y * H * .42 * q }); } },
  /* the box of one scene becomes the box of the next */
  carry: { pre: .1, post: .5, sound: [[-.04, 'whoosh3', -18]], draw(u, a, b, v) {
    const p = spring(u + .1, 1.75, .92), R = k => lerp(v.ra[k], v.rb[k], p), box = { cx: R('cx'), cy: R('cy'), w: R('w'), h: R('h') };
    const fitTo = (sc, el, r0) => { const z = sc.z || 1, r = rectIn(el, sc.root); el.style.transform = `translate(${f2((box.cx - r.cx) / z)}px,${f2((box.cy - r.cy) / z)}px) ${el.style.transform} scale(${f2(box.w / Math.max(1, r.w))},${f2(box.h / Math.max(1, r.h))})`; put.push(el); };
    fitTo(a, a.out, v.ra); fitTo(b, b.in, v.rb); const q = seg(u, -.1, .12); b.bg.style.opacity = f2(E.io(seg(u, -.08, .2)));
    for (const e of a.cam.children) if (e !== a.out) e.style.opacity = f2(+e.style.opacity * (1 - q)); for (const e of a.out.children) e.style.opacity = f2(1 - q);
    b.in.style.opacity = f2(seg(u, -.06, .1)); for (const e of b.in.children) e.style.opacity = f2(seg(u, .1, .32)); a.out.style.opacity = f2(1 - seg(u, .06, .16)); } },
};
const lastOf = (a, n) => n > 0 ? a.slice(-n) : [];                          // slice(-0) would be everything
const snapUp = (t, beat, g = beat) => Math.ceil((t - .12 * beat) / g) * g;

const toneVars = T => ({ '--bg': T.bg, '--ink': T.ink, '--dim': T.dim, '--faint': T.faint, '--line': T.line, '--card': T.card, '--sunk': T.sunk, '--a': T.a, '--a2': T.a2, '--onA': T.onA, '--soft': T.soft, '--deepA': T.deepA, '--hot': T.hot, ...Object.fromEntries(['ink', 'dim', 'faint', 'line', 'sunk', 'a', 'onA'].map(k => ['--f-' + k, T.face[k]])) });
const kindOf = s => Object.keys(K).find(k => k !== 'say' && k in s) || ('say' in s ? 'say' : null);
/* the spoken words stand at the bottom: in a tall film, or with "captions": true, but not where the scene itself shows them */
const written = (s, vo) => { const mode = film.brief.captions; if (!vo || mode === false || !(mode === true || P)) return false; if (mode === true) return true; const seen = new Set([s.say, s.beat, s.chapter, s.quote, ...('logo' in s ? [s.logo, film.brief.name] : [])].flat().filter(x => typeof x === 'string').flatMap(x => plain(x).split(/\s+/).map(bare))), V = vo.words.map(w => bare(w[2])); return V.filter(w => seen.has(w)).length <= .6 * V.length; };
const HIDES = /^(picture|clip|talk|wall|pin|split|mask|beat|switch|recap|versus|compare|collage|desk|stick)$/;      // these bring their own ground: a place of Blender is not shown behind them
const FULL = /^(picture|clip|talk|model|pin|split|wall|collage|versus|compare|desk|screen|mask|recap|beat|switch)$/, MIDDLE = /^(say|count|roll|chapter|quote|stick)$/;      // FULL: covers the ground or changes it; MIDDLE: small, never low enough to touch the spoken words
/* a scene that is laid out as if a part of the frame were the whole frame */
function beside(make, s, c, [w, hh]) {
  const e = h('div', { style: { position: 'absolute', left: s.side === 'left' ? W - w : 0, top: 0, width: w, height: hh } }), cam = h('div.cam', { style: { width: w, height: hh } }); e.append(cam); c.wrap.append(e); const go = fn => inFrame(w, hh, fn), sc = go(() => make(s, { ...c, wrap: e, cam })), out = { ...sc, box: cam, draw: (t, T) => go(() => sc.draw(t, T)) };
  for (const k of ['settle', 'arrange', 'solid', 'cues']) if (typeof sc[k] === 'function') out[k] = (...a) => go(() => sc[k](...a)); return out;
}
function compile() {
  const B = FILM.brief, [w, hh] = FILM.size; W = w; H = hh; U = Math.min(W, H) / 1080; P = H > W * 1.05;
  document.documentElement.style.fontSize = 10 * U + 'px';
  const stage = document.getElementById('film'), look = { ...LOOKS[FILM.look], ...(B.type === 'Serif' ? { font: 'Iserif', small: 'Instrument', big: 1.2, wt: 400, wt2: 400, ls: '-.022em' } : B.type ? { font: B.type, small: 0, big: 1 } : {}) }, seed = FILM.seed, warm = look.warm || B.warm, home = rgb2lch(hex2rgb(B.accent));
  const ton = (a, two) => tones(a, warm, two, look.own); const two = B.accent2 || look.two?.(home); TONES = ton(B.accent, two); stage.classList.toggle('duo', !!two); stage.classList.toggle('heavy', !!look.heavy); stage.classList.toggle('numserif', !!look.num); stage.classList.toggle('flat', !!look.sh);
  film = { look, seed, beat: FILM.beat, fps: FILM.fps, scenes: [], vias: [], brief: B, mem: {}, stage };
  film.fx = B.fx || look.fx[Math.floor(rand(seed, 'fx') * look.fx.length)]; film.fx2 = film.fx === 'rise' ? 'rise' : 'blur';
  for (const [k, v] of Object.entries({ '--font': FILM.font || look.font, '--small': FILM.font || look.small || look.font, '--wt': look.wt, '--wt2': look.wt2, '--heavy': look.heavy || look.wt, '--ls': look.ls, '--rd': look.rd, '--rb': look.rb, '--sh': look.sh || 'none' })) stage.style.setProperty(k, v);
  const specs = B.scenes, n = specs.length, seen = {}; const many = specs.filter(s => 'chapter' in s).length > 1; let run = 0, prev = null, act = 0, set_ = TONES, chapters = 0;
  specs.forEach((s, i) => {
    const kind = kindOf(s);
    if (!kind) throw Error(`scene ${i + 1}: no known kind in {${Object.keys(s)}}. Known: ${Object.keys(K).join(', ')}`);
    if (kind === 'chapter') { act = ++chapters; const dH = hueOf(home[2], many ? look.hue[act % look.hue.length] : 0); set_ = s.accent ? ton(s.accent) : dH ? ton([home[0], home[1], home[2] + dH], TONES.two && [TONES.two[0], TONES.two[1], TONES.two[2] + dH]) : TONES; }
    else if (kind === 'logo' || kind === 'recap') { act = 0; set_ = TONES; }                    // the end belongs to the brand
    const id = hash(JSON.stringify(s)), key = `${seed}-${id}${seen[id] = (seen[id] || 0) + 1}`, [base, alt, third] = look.tones; let tone = s.tone;   // the key comes from the scene itself: other scenes can come and go
    const want = s.world || tone !== 'accent' && B.world, here = kind === 'model' ? (/^(city|desk|gallery|stage)$/.test(want) ? want : 'gallery') : FILM.sets[want] && !HIDES.test(kind) ? want : ''; if (here) tone ||= FILM.sets[here][0];
    const last = kind === 'logo' && !s.world && !B.world && 'picture' in (specs[i - 1] || {}) && specs.filter(q => 'picture' in q).length > n / 2 ? soften(FILM.pictures[i - 1].at(-1).src) : null; if (last && !tone) tone = last.L > .3 ? 'light' : 'dark';
    if (!tone) { tone = i === 0 ? base : kind === 'chapter' ? (chapters % 2 && prev !== 'accent' ? 'accent' : prev === alt ? base : alt) : kind === 'logo' ? (prev === alt ? base : alt) : kind === 'mask' ? 'dark' : /^(versus|switch)$/.test(kind) ? base : run >= 2 ? (prev === alt ? base : rand(key, 'tone') < .35 && kind === 'say' ? third : alt) : prev === base ? base : prev === alt && run < 2 && rand(key, 'stay') < .3 ? alt : base; }
    const low = kind !== 'say' && !(kind === 'chapter' && !s.sub) && !(kind === 'count' && !/%/.test(s.count)); if (look.land && !s.tone && tone === alt && low) tone = base;      // on a landscape: windows are white, only words are white on a dark sky
    run = tone === prev ? run + 1 : 1; prev = tone;
    const T = here ? onPlace(set_[tone], set_.light) : set_[tone], root = h('section.scene', { style: toneVars(T) });
    const bg = h('div.bg'), wrap = h('div.wrap'), cam = h('div.cam', { style: { width: W, height: H } }), picks = {}; wrap.append(cam); root.append(bg, wrap); stage.append(root);
    const c = { i, n, key, root, bg, wrap, cam, T, tone, act, beat: film.beat, film, lead: i ? LEAD : .34, first: i === 0, next: specs[i + 1], long: n > 14,
      /* the variant that was used longest ago; "want" is the brief's own choice */
      fresh(name, list, want) { const m = film.mem[name] ||= [], back = lastOf(m, Math.min(list.length - 1, 3)), ok = list.filter(x => !back.includes(x)), v = want || ok[Math.floor(rand(key, name) * ok.length)]; m.push(v); return picks[name] = v; },
      vo: FILM.voice?.[i], v0: (i ? LEAD : .34) + .08, place: here, floor: written(s, FILM.voice?.[i]) ? H * (P ? .755 : .88) : H,      // floor: how low the content may stand
      /* when item i of a list appears: at its ^ mark, when the voice says one of its words, else spread over the speech; without a voice as the scene likes */
      cue(labels, def) {
        if (!c.vo) return def; const { words: V, marks = [], dur } = c.vo, n = labels.length, k0 = HEAR.k; if (marks.length >= n) return j => c.v0 + marks[j] - .1;
        const at = labels.map(l => { const ws = plain(String(l)).split(/\s+/).map(bare).filter(w => w.length > 2 && !SMALL.has(w) || numOf(w) != null); for (let q = HEAR.k; q < V.length; q++) if (ws.some(w => alike(w, bare(V[q][2])))) { HEAR.k = q + 1; return V[q][0]; } return null; });
        if (at.filter(t => t != null).length < Math.max(1, n * .5)) { HEAR.k = k0; return Object.assign(j => c.v0 + dur * (j + .25) / (n + .25), { guess: 1 }); }
        const t = fillIn(at); return j => c.v0 + t[j] - .1;
      } };
    if (low) bg.dataset.low = 1;
    const flat = x => FILM.sets[x] ? '' : x, shot = kind === 'model' ? [here, s.model, s.play].join('|') : here, wn = here || (look.land && kind === 'mask' || kind === 'stick' && !s.world || kind === 'picture' && (FILM.pictures[i] || []).length < 2 ? 'plain' : flat(s.world) || flat(B.world) && (tone === base || look.land && tone !== 'accent') && B.world || kind === 'logo' && look.end || look.acts[act % look.acts.length][tone] || 'plain'), paint = last ? after(bg, T, last) : here ? place3(bg, T, i, shot, FILM.sets[here][1], kind) : FILM.lands[wn] ? land(bg, T, key, wn, kind) : (WORLD[wn] || WORLD.plain)(bg, T, key);
    let sc; HEAR = c.vo ? { v: c.vo, t0: c.v0, k: 0, alone: ['say', 'chapter', 'versus', 'quote', 'chart'].includes(kind) ? 1 : ['list', 'cards', 'flow', 'layers', 'timeline', 'race', 'form', 'table', 'bill', 'posts', 'keys'].includes(kind) ? 2 : 0 } : null; const aside = s.friend && !['picture', 'clip', 'talk', 'split'].includes(kind) ? (P ? [W, H * .74] : [W * .8, H]) : c.floor < H && !FULL.test(kind) && !MIDDLE.test(kind) ? [W, c.floor] : null;      // the scene makes room for the figure beside it, or for the spoken words under it
    try { sc = aside ? beside(K[kind], s, c, aside) : K[kind](s, c); } catch (e) { throw Error(`scene ${i + 1} (${kind}): ${e.message}`); }
    film.scenes.push(Object.assign(sc, { i, kind, spec: s, root, bg, wrap, cam: sc.box || cam, tn: T, tone, act, paint, key, picks, wn, shot, soft: !!here && soft3(bg, kind), vo: c.vo, v0: c.v0 })); HEAR = null;
  });
  choose(look); timeline(); shoots(); link(); subtitles(); corners(); friends();
  for (const s of film.scenes) s.own = hash(JSON.stringify([s.kind, s.spec, s.tone, s.tn.a, s.tn.bg, s.picks, s.via, s.wn, s.i === 0, f2(s.T), s.key, ...(s.shot ? [s.shot, f2(s.t0 - s.roll)] : [])]));   // changes when this scene's own pixels change
  film.flash = h('div', { id: 'flash' }); film.grain = grain(); stage.append(film.flash, film.grain);
  return seek(0);
}

/* pick a transition for every cut: forced by the brief, then by what the scenes offer, then by the look; the longest unused first */
function choose(look) {
  const S = film.scenes, used = [], photo = s => ['picture', 'clip', 'talk'].includes(s.kind);
  const old = (key, list) => { const back = lastOf(used, Math.min(new Set(list).size - 1, 4)), ok = list.filter(x => !back.includes(x)); return ok[Math.floor(rand(key) * ok.length)]; };
  for (let i = 1; i < S.length; i++) {
    const a = S[i - 1], b = S[i], last = used[used.length - 1]; let v = b.spec.via;
    if (!v) {
      const can = a.kind === 'pin' ? [] : b.kind === 'logo' && b.mark ? ['iris'] : [...(a.hit ? ['flood', 'zoom'] : []), ...(a.out && b.in ? ['carry'] : []), ...(a.solid ? ['dive'] : [])], ok = can.filter(x => x !== last);
      if (ok.length && (a.hit || b.kind === 'logo' || rand(b.key, 'smart') < .8)) v = old(b.key + 'which', ok);
      else if (b.kind === 'chapter') v = old(b.key + 'via', ['flood', 'mosaic', 'slit', 'stack', 'stairs']);
      else if (a.kind === 'pin' || a.kind === 'beat' || b.kind === 'beat' || a.tn.bg !== b.tn.bg && rand(b.key, 'cut') < .32) v = 'cut';
      else v = look.soft && (photo(a) || photo(b)) && rand(b.key, 'soft') < .66 ? look.soft : old(b.key + 'via', look.via);
    }
    if (!VIA[v]) throw Error(`scene ${i + 1}: unknown transition "${v}". Known: ${Object.keys(VIA).join(', ')}`);
    if (v === 'carry' && !(a.out && b.in) || v === 'dive' && !a.solid || v === 'iris' && !b.mark) v = 'blur';
    b.via = v; if (v !== 'cut') used.push(v);
  }
}
/* cuts fall on beats, scene lengths come from what has to be read */
function timeline() {
  const S = film.scenes, beat = film.beat, fr = t => Math.round(t * film.fps) / film.fps; let cut = 0, nb = 0;
  S.forEach((s, i) => {
    const V = i ? VIA[s.via] : null, nv = S[i + 1] ? VIA[S[i + 1].via] : null; s.cut = cut; s.t0 = cut - (i ? LEAD : .34);
    const said = s.vo ? s.v0 + s.vo.dur + (s.vo.rec ? .1 : .24 + (film.look.rest || 0)) : 0, want = s.t0 + Math.max(s.need, .5 + .2 * (s.words || 0), said) + (s.spec.hold || 0), g = s.vo ? beat / (s.vo.rec ? 4 : 2) : S[i + 1]?.kind === 'chapter' ? 2 * beat : beat; let to = snapUp(want, beat, g); if (i === S.length - 1) to = want;      // speech sets the length, the beat only rounds it
    s.next = fr(to); s.T = s.next - s.t0; s.from = i ? cut - V.pre : 0; s.to = nv ? s.next + nv.post : s.next + 1; cut = s.next; s.arrange?.(s.T);
  });
  film.duration = Math.ceil(cut * film.fps - 1e-6) / film.fps;
}
/* colours on a place: cards are white, as on a landscape; lines, quiet bars and small words are a part of black or white, which fits every photo */
const onPlace = (T, light) => { const c = q => `rgba(${T.dark ? '255, 255, 255' : '16, 20, 28'}, ${q})`; return { ...T, dim: c(.8), faint: c(.5), line: c(.24), soft: c(.2), card: 'rgb(255, 255, 255)', face: light }; };

/* the shots of the places. Scenes that follow each other in one place go on in the same shot, so its camera does not jump; a shot that would become longer than 12 seconds begins again, at a cut */
function shoots() {
  const R = {}; film.scenes.forEach((s, i) => { if (!s.shot) return; const a = film.scenes[i - 1], q = R[s.shot] ||= { set: s.wn, secs: 0, file: s.spec.model, play: s.spec.play, soft: true }; q.soft &&= !!s.soft; s.roll = a?.shot === s.shot && s.to - a.roll <= 12 ? a.roll : s.from; q.secs = Math.max(q.secs, s.to - s.roll); }); film.shoots = Object.entries(R);
}
/* points and boxes the transitions need, measured in the pose the scenes have at the cut */
function link() {
  const S = film.scenes;
  for (let i = 1; i < S.length; i++) {
    const a = S[i - 1], b = S[i], v = { kind: b.via, a, b, cut: b.cut, from: b.cut - VIA[b.via].pre, to: b.cut + (VIA[b.via].tail || VIA[b.via].post), x: W / 2, y: H / 2, dir: P ? [0, 1] : [[1, 0], [0, 1], [1, 0], [-1, 0]][Math.floor(rand(b.key, 'dir') * 4)] };
    const pose = (s, t) => { s.root.style.display = ''; reset(s); s.draw(t, s.T); };
    if (a.hit && /flood|zoom/.test(v.kind)) { pose(a, a.T - .12); const r = rectIn(a.hit, a.root); v.x = clamp(r.cx, 0, W); v.y = clamp(r.cy, 0, H); }
    if (v.kind === 'dive') { a.freeze = a.T - .6; pose(a, a.freeze); const q = a.solid(); v.x = q.x; v.y = q.y; v.zoom = clamp(Math.hypot(W, H) / 1.7 / Math.max(q.r, .5), 20, 420); }
    if (v.kind === 'iris') { pose(b, .02); const r = rectIn(b.mark, b.root); v.rect = { ...r, rad: b.markRadius, fill: b.markFill }; }
    if (v.kind === 'carry') { pose(a, a.T); v.ra = rectIn(a.out, a.root); pose(b, LEAD + .5); v.rb = rectIn(b.in, b.root); }
    film.vias.push(v);
  }
}
const reset = s => { for (const e of [s.root, s.wrap]) { e.style.transform = e.style.opacity = e.style.filter = e.style.clipPath = e.style.visibility = e.style.transformOrigin = e.style.borderRadius = ''; } s.root.style.zIndex = ''; s.bg.style.opacity = ''; if (s.in) for (const e of s.in.children) e.style.opacity = ''; if (s.out) for (const e of s.out.children) e.style.opacity = ''; };

function seek(t, still = t) {
  STILL = still - t; put.length = 0; extraSpeed = 0; film.flash.style.visibility = 'hidden';
  t = clamp(t, 0, film.duration - 1e-4); film.now = t;
  const pulse = Math.exp(-5 * (t / film.beat % 1)), jobs = [];
  for (const s of film.scenes) {
    const on = t >= s.from && t < s.to; s.root.style.display = on ? '' : 'none'; if (!on) continue;
    const n = film.look.step, u = n ? picNo(t - s.t0, n) / n - STILL : t - s.t0; reset(s); const w = s.paint(u, pulse); if (w?.then) jobs.push(w); const j = s.draw(Math.min(u, s.freeze ?? 1e9), s.T); if (j?.then) jobs.push(j);
  }
  film.subs?.(t); film.friend?.(t); const cj = film.corner?.(t); if (cj?.then) jobs.push(cj);
  for (const v of film.vias) { const on = t >= v.from && t < v.to; if (v.disc) v.disc.style.visibility = on ? '' : 'hidden'; if (on) VIA[v.kind].draw(t - v.cut, v.a, v.b, v); }
  return jobs.length ? Promise.all(jobs) : 0;
}
/* the spoken words at the bottom, a few at a time, the one being said in colour. On a quiet light ground they are dark, like all other words there; everywhere else white with a shadow */
function subtitles() {
  if (film.brief.captions === false || !FILM.voice) return; const G = [], most = P ? 3 : 7;
  for (const s of film.scenes) {
    if (!s.vo || !(written(s.spec, s.vo) || s.subs)) continue; s.spoken = 1; let g = null; const T0 = s.t0 + s.v0, pose = P && FILM.poses?.[String(s.spec.friend)], free = pose && W * .9 - H * .26 * pose.w / pose.h, wide = free ? 14 : P ? 20 : 40;
    const area = free ? [s.spec.side === 'left' ? W * .95 - free / 2 : W * .05 + free / 2, free] : Array.isArray(s.subs) ? s.subs : null, calm = /^(plain|bloom|glow|silk|aurora|horizon)$/.test(s.wn) && !FULL.test(s.kind) && s.tn;      // free: beside the figure that stands in the scene
    s.vo.words.forEach(([a, b, w], i, all) => { if (!g || g.w.length >= most || g.n + w.length > wide || /[.?!:;]$/.test(g.w.at(-1).s) || g.w.length > 3 && /,$/.test(g.w.at(-1).s) || a - all[i - 1][1] > .5) G.push(g = { a: T0 + a - .08, w: [], n: 0, area, under: s.under ? t => s.under(t - s.t0) : () => calm }); g.w.push({ s: w, at: T0 + a - .04 }); g.n += w.length + 1; g.b = T0 + b + .3; });
  }
  if (!G.length) return; const fs = (P ? 78 : 46) * U, box = h('div', { id: 'subs', style: { position: 'absolute', left: 0, right: 0, bottom: H * (P ? .2 : .06), textAlign: 'center', fontSize: fs, fontWeight: 680, letterSpacing: '-.02em', lineHeight: 1.16, color: '#fff', zIndex: 90, textShadow: `0 0 ${.09 * fs}px rgba(0,0,0,.55), 0 ${.05 * fs}px ${.32 * fs}px rgba(0,0,0,.75)` } }); film.stage.append(box);
  G.forEach((g, i) => { g.b = Math.min(g.b, G[i + 1]?.a ?? 1e9); g.e = h('div', { style: { display: 'none', maxWidth: g.area ? g.area[1] : W * .86, margin: g.area ? `0 0 0 ${g.area[0] - g.area[1] / 2}px` : '0 auto' } }, g.w.map((q, k) => q.e = h('span', { text: (k ? ' ' : '') + q.s }))); box.append(g.e); }); const hot = css([.88, Math.max(.12, Math.min(.19, TONES.C)), TONES.H]);
  film.subs = t => G.forEach(g => {
    const on = t >= g.a && t < g.b; g.e.style.display = on ? '' : 'none'; if (!on) return; const p = spring(t - g.a, 3, .8), T = g.under(t), dark = T && !T.dark, full = dark && T.name === 'accent';
    g.e.style.transform = `scale(${f2(.9 + .1 * p)})`; g.e.style.color = dark ? full ? T.dim : T.ink : ''; g.e.style.textShadow = dark ? `0 0 ${.12 * fs}px ${T.bg}, 0 0 ${.4 * fs}px ${T.bg}` : ''; g.w.forEach((q, k) => { q.e.style.color = t >= q.at && t < (g.w[k + 1]?.at ?? 1e9) ? dark ? full ? T.ink : T.a : hot : ''; });
  });
}
/* a fixed, very faint noise tile: hides banding in gradients and costs the encoder almost nothing */
function grain() {
  const n = 256, cv = h('canvas', { width: n, height: n }), g = cv.getContext('2d'), d = g.createImageData(n, n), r = rng(7);
  for (let i = 0; i < d.data.length; i += 4) { const v = r() < .5 ? 0 : 255; d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 255 * r(); }
  g.putImageData(d, 0, 0); return h('div', { id: 'grain', style: { backgroundImage: `url(${cv.toDataURL()})` } });
}

/* how many shutter samples each frame needs: from the real travel of every visible thing between two frames */
async function plan(lo, hi) {
  if (film.look.step) return Array(hi - lo + 1).fill(1);                    // a film in steps has no motion blur
  const out = [], fps = film.fps; let prev = null, ex = 0;
  for (let f = lo; f <= hi; f++) {
    await seek(f / fps); const now = new Map();
    for (const el of put) { const r = el.getBoundingClientRect(); if (r.width > .5 && r.right > 0 && r.left < W && r.bottom > 0 && r.top < H) now.set(el, [r.left, r.top, r.right, r.bottom]); }
    if (prev) {
      let d = Math.max(ex, 0);
      for (const [el, q] of now) { const p = prev.get(el); if (!p) continue; const m = (a, b, c, e, lim) => { const k = (e - c) / Math.max(1, b - a), at = x => Math.abs(c + (x - a) * k - x); return Math.max(at(Math.max(a, 0)), at(Math.min(b, lim))); }; d = Math.max(d, m(p[0], p[2], q[0], q[2], W), m(p[1], p[3], q[1], q[3], H)); }
      d /= U; out.push(d < 4 ? 1 : Math.min(9, Math.max(3, Math.ceil(d / 6))));
    }
    prev = now; ex = extraSpeed;
  }
  return out;
}

/* a colour of the page -> [r, g, b, a] */
const rgb = s => { const n = q => (q.match(/-?[\d.]+(e-?\d+)?|none/g) || []).map(x => x === 'none' ? 0 : +x); return s.startsWith('oklch') ? n(css(n(s).slice(0, 3))) : s.startsWith('color(srgb') ? n(s.slice(10)).map((v, i) => i < 3 ? v * 255 : v) : n(s); };

/* things a machine can see are wrong: text cut off, too small, on top of other text, too fast to read, missing pictures */
async function audit() {
  film.dry = []; film.words = []; const bad = [], say = (s, m) => bad.push(`scene ${s.i + 1} (${s.kind}): ${m}`);
  for (const s of film.scenes) {
    const at = s.settle ? s.settle(s.T) : s.T - .5; const from = performance.now(), leaves = film.vias.find(v => Math.abs(v.cut - s.next) < .01), when = clamp(s.t0 + at, s.cut, s.next - .02 - (leaves ? VIA[leaves.kind].pre : 0));      /* before the next cut begins to move this scene */ await seek(when); await seek(when - .01); s.cost = (performance.now() - from) / 2 + (s.heavy ? 120 : 12); s.root.style.display = '';
    const seen = []; for (const e of s.root.querySelectorAll('.t,[data-t]')) { if (!e.getClientRects().length) continue;
      let o = 1; for (let q = e; q && q !== s.root; q = q.parentElement) { const st = getComputedStyle(q); o *= +st.opacity; if (st.visibility === 'hidden' && q !== e) o = 0; } if (o < .3) continue;
      const parts = [...e.querySelectorAll('.i')].filter(i => getComputedStyle(i).visibility !== 'hidden' && +getComputedStyle(i).opacity > .3), rs = (parts.length ? parts : [e]).map(i => i.getBoundingClientRect()); if (!parts.length && e.querySelector('.i')) continue;
      const r = { l: Math.min(...rs.map(q => q.left)), t: Math.min(...rs.map(q => q.top)), r: Math.max(...rs.map(q => q.right)), b: Math.max(...rs.map(q => q.bottom)) }, label = `"${e.textContent.replace(/\s+/g, ' ').trim().slice(0, 32)}"`;
      const px = parseFloat(getComputedStyle(e).fontSize) * (e.getBoundingClientRect().width / Math.max(1, e.offsetWidth));
      if (e.dataset.bleed == null && (r.l < -4 || r.t < -4 || r.r > W + 4 || r.b > H + 4)) say(s, `${label} runs out of the frame`);
      if (px && px < 19 * U && e.dataset.small == null && e.textContent.trim()) say(s, `${label} is too small to read (${Math.round(px / U)} px at 1080)`);
      for (const q of [e, ...e.querySelectorAll('*')]) { const st = getComputedStyle(q), C = rgb(st.webkitTextFillColor), b = q.getBoundingClientRect(); if ([...q.childNodes].some(n => n.nodeType === 3 && n.data.trim()) && st.visibility !== 'hidden' && (C[3] ?? 1) > .5) film.words.push({ of: `scene ${s.i + 1} (${s.kind}): ${label}`, t: when, rgb: C.slice(0, 3).map(Math.round), box: [b.left, b.top, b.right, b.bottom].map(v => v / W) }); }      /* launch.py looks what is really behind them */
      seen.push({ r, label, e });
    }
    for (let i = 0; i < seen.length; i++) for (let j = i + 1; j < seen.length; j++) { const a = seen[i], b = seen[j]; if (a.e.contains(b.e) || b.e.contains(a.e) || a.e.dataset.bleed != null || b.e.dataset.bleed != null) continue; const w = Math.min(a.r.r, b.r.r) - Math.max(a.r.l, b.r.l), q = Math.min(a.r.b, b.r.b) - Math.max(a.r.t, b.r.t); if (w > 6 && q > 6 && w * q > .1 * Math.min((a.r.r - a.r.l) * (a.r.b - a.r.t), (b.r.r - b.r.l) * (b.r.b - b.r.t))) say(s, `${a.label} and ${b.label} overlap`); }
    if (s.spoken && (!FULL.test(s.kind) || /^(versus|split)$/.test(s.kind))) { const to = H * (P ? .8 : .94), up = to - 1.16 * (P ? 78 : 46) * U; for (const { r, label } of seen) if (Math.min(r.b, to) - Math.max(r.t, up) > 6 && r.r > W * .1 && r.l < W * .9) say(s, `${label} stands where the spoken words are written`); }
    const need = s.words ? .3 + .2 * s.words : 0; if (s.next - s.cut < need) say(s, `${s.words} words in ${(s.next - s.cut).toFixed(1)} s: cut words or add "hold"`);
    for (const im of s.root.querySelectorAll('img')) if (!im.naturalWidth) say(s, `picture did not load: ${im.getAttribute('src')}`);
    (s.notes || []).forEach(m => say(s, m));
  }
  film.dry = null; return bad;
}
const cues = () => {
  const out = [];
  for (const s of film.scenes) for (const [t, name, db, o] of (typeof s.cues === 'function' ? s.cues(s.T) : s.cues || [])) out.push({ t: s.t0 + t, name, db, ...o });
  for (const v of film.vias) for (const [t, name, db] of VIA[v.kind].sound) out.push({ t: v.cut + t, name, db });
  return out.filter(q => q.t >= 0 && q.t < film.duration).sort((a, b) => a.t - b.t);
};
const info = () => ({ duration: film.duration, fps: film.fps, beat: film.beat, look: FILM.look, fx: film.fx, scenes: film.scenes.map(s => ({ kind: s.kind, act: s.act, own: s.own, heavy: !!s.heavy, shows: s.shows?.() || [], picks: Object.values(s.picks).join(' '), world: s.wn, shot: s.shot, via: s.via || '', tone: s.tone, from: s.t0, start: s.cut, end: s.next, settle: s.t0 + (s.settle ? s.settle(s.T) : s.T - .5), look: s.look ? s.t0 + s.look() : null, moments: s.moments?.().map(t => s.t0 + t), energy: s.energy ?? 1, voice: s.vo ? { t: s.t0 + s.v0, dur: s.vo.dur, file: s.vo.file } : null })), cues: cues() });

window.ready = (async () => {
  const fam = [FILM.font, 'Geist', 'Hanken', 'Instrument', 'Bricolage', 'Mono'].filter(Boolean);
  await Promise.all([...fam.flatMap(f => [500, 600, 700].map(w => document.fonts.load(`${w} 40px ${f}`))), document.fonts.load('400 40px Iserif'), document.fonts.load('600 40px Hand'), document.fonts.load('italic 400 40px Iserif')]);
  await Promise.all(FILM.images.map(src => { const im = IMG[src] = new Image(); im.src = src; return im.decode().catch(() => 0); }));
  await compile(); await Promise.all([...document.images].map(i => i.decode().catch(() => 0)));
  return info();
})();
