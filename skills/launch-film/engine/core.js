'use strict';
/* Core of the film page: maths, colours, DOM helpers, text, icons, camera.
   Everything on screen is a pure function of time. No timers, no Math.random, no CSS animation. */

// ---------- maths ----------
const TAU = Math.PI * 2;
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const lerp = (a, b, p) => a + (b - a) * p;
const seg = (t, a, b) => clamp((t - a) / (b - a));                       // 0..1 progress of t between a and b
const E = {
  lin: p => p, in: p => p * p * p, out: p => 1 - (1 - p) ** 3, out5: p => 1 - (1 - p) ** 5,
  expo: p => p >= 1 ? 1 : 1 - 2 ** (-10 * p), inExpo: p => p <= 0 ? 0 : 2 ** (10 * p - 10),
  io: p => p < .5 ? 4 * p ** 3 : 1 - (-2 * p + 2) ** 3 / 2, io5: p => p < .5 ? 16 * p ** 5 : 1 - (-2 * p + 2) ** 5 / 2,
};
/* Unit step answer of a damped spring. f: speed (turns per second), z: damping (1 = no overshoot). */
function spring(t, f = 2, z = .85) {
  if (t <= 0) return 0;
  const w = TAU * f;
  if (z >= 1) return 1 - Math.exp(-w * t) * (1 + w * t);
  const d = w * Math.sqrt(1 - z * z);
  return 1 - Math.exp(-z * w * t) * (Math.cos(d * t) + z * w / d * Math.sin(d * t));
}
/* keys [[t, v], ...]: every new target adds one spring step, so moves overlap and never stop dead. */
function follow(t, keys, f = 1.2, z = 1) {
  let v = keys[0][1];
  for (let i = 1; i < keys.length; i++) v += (keys[i][1] - keys[i - 1][1]) * spring(t - keys[i][0], keys[i][2] || f, z);
  return v;
}
function rng(seed) {
  let a = seed >>> 0;
  return () => { a = a + 0x6D2B79F5 | 0; let x = Math.imul(a ^ a >>> 15, 1 | a); x = x + Math.imul(x ^ x >>> 7, 61 | x) ^ x; return ((x ^ x >>> 14) >>> 0) / 4294967296; };
}
const hash = s => { let x = 2166136261; for (const c of String(s)) x = Math.imul(x ^ c.codePointAt(0), 16777619); return x >>> 0; };
const rand = (...k) => rng(hash(k.join('|')))();                          // one stable number for a key
const wobble = (t, k, f = .17) => Math.sin(TAU * (f * t + rand(k, 1))) * .6 + Math.sin(TAU * (f * 1.7 * t + rand(k, 2))) * .4;

// ---------- colour (OKLCH) ----------
const lin = v => v <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4, gam = v => v <= .0031308 ? v * 12.92 : 1.055 * v ** (1 / 2.4) - .055;
const hex2rgb = s => { s = s.replace('#', ''); if (s.length === 3) s = [...s].map(c => c + c).join(''); return [0, 2, 4].map(i => parseInt(s.slice(i, i + 2), 16) / 255); };
function rgb2lch([r, g, b]) {
  [r, g, b] = [r, g, b].map(lin);
  const l = Math.cbrt(.4122214708 * r + .5363325363 * g + .0514459929 * b), m = Math.cbrt(.2119034982 * r + .6806995451 * g + .1073969566 * b), s = Math.cbrt(.0883024619 * r + .2817188376 * g + .6299787005 * b);
  const L = .2104542553 * l + .793617785 * m - .0040720468 * s, A = 1.9779984951 * l - 2.428592205 * m + .4505937099 * s, B = .0259040371 * l + .7827717662 * m - .808675766 * s;
  return [L, Math.hypot(A, B), (Math.atan2(B, A) * 180 / Math.PI + 360) % 360];
}
function lch2rgb([L, C, H]) {
  const a = C * Math.cos(H * Math.PI / 180), b = C * Math.sin(H * Math.PI / 180);
  const l = (L + .3963377774 * a + .2158037573 * b) ** 3, m = (L - .1055613458 * a - .0638541728 * b) ** 3, s = (L - .0894841775 * a - 1.291485548 * b) ** 3;
  return [4.0767416621 * l - 3.3077115913 * m + .2309699292 * s, -1.2684380046 * l + 2.6097574011 * m - .3413193965 * s, -.0041960863 * l - .7034186147 * m + 1.707614701 * s];
}
const inGamut = c => lch2rgb(c).every(v => v > -.002 && v < 1.002);
const fitC = ([L, C, H]) => { while (C > 0 && !inGamut([L, C, H])) C -= .005; return [L, Math.max(0, C), H]; };
const css = (c, a = 1) => { const v = lch2rgb(fitC(c)).map(x => Math.round(255 * gam(clamp(x)))); return a >= 1 ? `rgb(${v})` : `rgba(${v},${a})`; };
const lumOf = c => { const [r, g, b] = lch2rgb(fitC(c)).map(x => clamp(x)); return .2126 * r + .7152 * g + .0722 * b; };
const ratio = (a, b) => { const x = lumOf(a), y = lumOf(b); return (Math.max(x, y) + .05) / (Math.min(x, y) + .05); };
/* move lightness until the colour reads on that ground; a darker yellow turns to amber and a darker lime to green, never to olive */
const sunny = H => H > 70 && H < 132;
function readable(c, ground, min) { let [L, C, H] = c; const up = lumOf(ground) < .2, turn = up || C < .08 || !sunny(H) ? 0 : H < 104 ? -1 : 1.15; for (let i = 0; i < 60 && ratio(fitC([L, C, H]), ground) < min; i++) { L += up ? .012 : -.012; H += turn; } return fitC([clamp(L), C, H]); }

/* what stands out on a strong ground of this hue: yellow on blue, green and red, a deep tone on orange and yellow */
const pop = H => H > 48 && H < 125 ? [.3, .11, H - 30] : H < 48 || H > 335 ? [.92, .12, 92] : [.91, .17, 108];
/* Four grounds from one accent. own(H, C): a flat theme brings its own grounds: {light, tint, dark: {bg, ink, card}, accent: bg} */
function tones(accent, warm, two, own) {                                 // accent, two: hex, or [L, C, H]; two: where the colour of marked words ends
  const lch = c => Array.isArray(c) ? c : rgb2lch(hex2rgb(c)), [L, C, H] = lch(accent), h2 = warm ? 80 : H, k = Math.min(C, .2);
  const make = (bg, ink, card, a, o = {}) => {
    const onA = ratio(a, [.99, 0, 0]) >= 2.6 ? [.995, 0, H] : [.17, Math.min(k, .04), H];
    return { bg: css(bg), ink: css(ink), dim: css([lerp(bg[0], ink[0], .62), ink[1], H]), faint: css([lerp(bg[0], ink[0], .3), Math.min(.075, Math.max(ink[1], C * .4)), H]), line: css([lerp(bg[0], ink[0], .13), ink[1] * .6, h2]), card: css(card), sunk: css([lerp(bg[0], ink[0], .05), ink[1] * .5, h2]),
      a: css(a), onA: css(onA), soft: css([lerp(bg[0], a[0], .16), C * (lumOf(bg) < .2 ? .35 : .22), H]), deepA: css(fitC([clamp(a[0] - .14), C, a[2]])), hot: css(fitC([clamp(a[0] + .1), C, (a[2] + 18) % 360])), raw: a, dark: lumOf(bg) < .2, ...o };
  };
  const white = warm ? [.972, .012, 85] : [.985, Math.min(.004, C), H], black = [.155, Math.min(k * .18, .024), H], bright = [...Array(19)].map((_, i) => fitC([.74 + i * .01, C, H])).filter(q => q[0] <= Math.max(.74, L)).reduce((a, q) => q[1] > a[1] + .002 ? q : a), big = own?.(H, C).accent || (sunny(H) && C > .08 ? bright : fitC([clamp(L, .5, .74), C, H]));
  const G = { light: { bg: white, ink: [.2, .02, H], card: [1, 0, 0] }, tint: { bg: [.945, Math.min(k * .22, .038), h2], ink: [.2, .03, H], card: [.995, 0, 0] }, dark: { bg: black, ink: [.97, .008, H], card: [.225, Math.min(k * .22, .03), H] } }, O = own?.(H, C) || {}, T = {};
  for (const n in G) { const g = { ...G[n], ...O[n] }, deep = lumOf(g.bg) < .2; T[n] = make(g.bg, g.ink, g.card, readable([deep ? Math.max(L, .66) : L, C, H], g.bg, deep ? 5 : 3.1)); T[n].gr = g.bg; }
  const inkA = ratio(big, [.99, 0, 0]) >= 2.9 ? [.995, 0, H] : [.15, .03, H], lightInk = inkA[0] > .5;
  T.accent = make(big, inkA, lightInk ? [1, 0, 0] : [.995, 0, 0], inkA, {});
  T.accent.onA = css(big); T.accent.soft = css([clamp(big[0] + (lightInk ? .07 : -.07)), C * .9, H]); T.accent.dark = lightInk; if (!lightInk) T.accent.raw = [.985, .035, H];        // light on a bright ground is always light, never the colour of dark ink
  T.accent.dim = css([lerp(big[0], inkA[0], .75), C * .35, H]); T.accent.line = css([lerp(big[0], inkA[0], .28), C * .8, H]); T.accent.faint = css([lerp(big[0], inkA[0], .42), C * .7, H]); T.accent.sunk = css([lerp(big[0], inkA[0], .1), C * .95, H]);
  if (own && !O.calm) { const q = two ? lch(two) : pop(H); if (ratio(fitC(q), big) > 2) Object.assign(T.accent, { a: css(q), raw: q, onA: css(ratio(q, [.17, .03, H]) > 4 ? [.17, .03, H] : [.99, 0, 0]) }); }      // a flat theme has two colours on its strong ground
  for (const k in T) { T[k].name = k; T[k].set = T; T[k].face = T[k]; T[k].lit = T[k].a; T[k].onLit = T[k].onA; }
  T.accent.face = T.light; T.accent.lit = T.light.ink; T.accent.onLit = 'rgb(255,255,255)';        // face: the colours on a card, which is white on an accent ground; lit: something switched on, which must differ from both
  for (const k of ['light', 'tint', 'dark']) T[k].a2 = two ? css(readable(lch(two), T[k].gr, lumOf(T[k].gr) < .2 ? 5 : 2.4)) : T[k].a; T.accent.a2 = T.accent.a; T.two = two && lch(two);
  T.H = H; T.C = C; T.L = L; return T;
}

// ---------- DOM ----------
let W, H, U, P;                                                          // width, height, unit (1 at 1080), portrait
const put = [];                                                           // elements moved in this frame (for motion blur)
let extraSpeed = 0, STILL = 0;                                            // STILL: frame time without the shutter offset
const picNo = (t, fps) => Math.floor((t + STILL) * fps + .001);                 // the picture of a film that is due; a time just on a picture must not give the one before
function h(spec, props, ...kids) {
  const [tag, ...cls] = spec.split('.'), el = document.createElement(tag || 'div');
  if (cls.length) el.className = cls.join(' ');
  for (const k in props || {}) {
    const v = props[k];
    if (v == null) continue;
    if (k === 'style') for (const s in v) s.startsWith('--') ? el.style.setProperty(s, v[s]) : el.style[s] = typeof v[s] === 'number' && !/opacity|zIndex|flex|weight|lineHeight/i.test(s) ? v[s] + 'px' : v[s];
    else if (k === 'text') el.textContent = v; else if (k === 'html') el.innerHTML = v; else el.setAttribute(k, v);
  }
  for (const c of kids.flat(3)) if (c != null && c !== false) el.append(c);
  return el;
}
const f2 = v => Math.abs(v) < 1e-4 ? 0 : +v.toFixed(4);
/* the only way anything moves */
function set(el, m) {
  const { x = 0, y = 0, z = 0, s = 1, sx = 1, sy = 1, r = 0, rx = 0, ry = 0, o = 1, b = 0, p = 0 } = m, st = el.style;
  st.transform = (p ? `perspective(${p}px) ` : '') + `translate3d(${f2(x)}px,${f2(y)}px,${f2(z)}px)` + (rx ? ` rotateX(${f2(rx)}deg)` : '') + (ry ? ` rotateY(${f2(ry)}deg)` : '') + (r ? ` rotate(${f2(r)}deg)` : '') + (s * sx !== 1 || s * sy !== 1 ? ` scale(${f2(Math.max(1e-4, s * sx))},${f2(Math.max(1e-4, s * sy))})` : '');
  st.opacity = f2(clamp(o));
  st.filter = b > .15 ? `blur(${f2(b)}px)` : '';
  st.visibility = o <= .004 ? 'hidden' : '';
  if (o > .06) put.push(el);
}
const rectIn = (el, root) => { const a = el.getBoundingClientRect(), b = root.getBoundingClientRect(); return { x: a.left - b.left, y: a.top - b.top, w: a.width, h: a.height, cx: a.left - b.left + a.width / 2, cy: a.top - b.top + a.height / 2 }; };

// ---------- icons ----------
const NS = 'http://www.w3.org/2000/svg';
const svg = (tag, attrs, ...kids) => { const e = document.createElementNS(NS, tag); for (const k in attrs || {}) e.setAttribute(k, attrs[k]); e.append(...kids.flat()); return e; };
/* name: Lucide name, "brand:slug" (simple-icons path) or an image file. launch.py puts the needed data in FILM.icons */
function icon(name, size, weight = 2) {
  const d = FILM.icons[name], st = size ? `width:${size}px;height:${size}px` : '';
  if (typeof d === 'string') return d.startsWith('M') || d.startsWith('m') ? svg('svg', { viewBox: '0 0 24 24', class: 'ic', style: st, fill: 'currentColor' }, svg('path', { d })) : h('img.ic', { src: d, style: size ? { width: size, height: size } : null });
  return svg('svg', { viewBox: '0 0 24 24', class: 'ic', style: st, fill: 'none', stroke: 'currentColor', 'stroke-width': weight, 'stroke-linecap': 'round', 'stroke-linejoin': 'round' },
    (d || [['circle', { cx: 12, cy: 12, r: 3 }]]).map(([t, a]) => svg(t, { ...a, pathLength: 1 })));
}
const drawIcon = (el, p) => { for (const c of el.children) { c.style.strokeDasharray = p >= 1 ? '' : '1 1'; c.style.strokeDashoffset = p >= 1 ? '' : 1 - p; c.style.opacity = p <= 0 ? 0 : 1; } };

// ---------- text ----------
/* *accent*  _serif italic_  ==marked==  ~struck~  [Label] [icon:Label] [icon:]  {one|two|three}  \n */
const EAST = '\u3000-\u30ff\u3400-\u9fff\uac00-\ud7af\uff00-\uffef', RTL = /[\u0590-\u08ff\ufb1d-\ufdff\ufe70-\ufefc]/, LETTERS = new Intl.Segmenter(undefined, { granularity: 'grapheme' });
/* the letters that can move alone: a Hindi letter keeps its signs, and an Arabic word stays whole, because its letters are joined */
const glyphs = s => RTL.test(s) ? [s] : [...LETTERS.segment(s)].map(q => q.segment);
function parse(str) {
  const out = [], s = String(str).replace(RegExp(`([${EAST}])(?=(\\*|_|~|==)\\S)`, 'g'), '$1\u200b'); let i = 0, glue = true;      // Chinese and Japanese have no space before a marked word
  const add = (o, g) => { out.push({ ...o, glue: g }); };
  while (i < s.length) {
    if (s[i] === '\n') { out.push({ k: 'br' }); i++; glue = true; continue; }
    if (/\s/.test(s[i])) { i++; glue = false; continue; }
    if (s[i] === '\u200b') { i++; continue; }
    let m;
    const rest = s.slice(i), open = i === 0 || /[\s\u200b("'“‘\-–—\/]/.test(s[i - 1]);
    if (m = /^\{([^{}]+)\}/.exec(rest)) { add({ k: 'slot', opts: m[1].replace(/\*/g, '').split('|') }, glue); i += m[0].length; glue = true; continue; }
    if (m = /^\(\(([^()]+)\)\)/.exec(rest)) { add({ k: 'w', s: m[1].replace(/\s+/g, '\u00a0'), ring: 1 }, glue); i += m[0].length; glue = true; continue; }      // circled by pen
    if (m = /^\[\[([^\[\]]+)\]\]/.exec(rest)) { add({ k: 'w', s: m[1].replace(/\s+/g, '\u00a0'), sel: 1 }, glue); i += m[0].length; glue = true; continue; }      // a cursor draws a selection box around it
    if (m = /^\[([^\[\]]+)\]/.exec(rest)) { const q = /^([a-z0-9:.\/_-]+):(.*)$/i.exec(m[1]), who = FILM.poses?.[m[1]]; add(who ? { k: 'pose', s: '', pose: who } : { k: 'pill', icon: q ? q[1] : null, s: q ? q[2] : m[1] }, glue); i += m[0].length; glue = true; continue; }
    if (open && (m = /^(==|\*|_|~)(\S(?:.*?\S)??)\1(?![A-Za-z0-9])/.exec(rest))) {
      const mk = { '==': 'mark', '*': 'acc', _: 'ital', '~': 'cut' }[m[1]];
      m[2].replace(/\u200b/g, '').split(/\s+/).forEach((w, j, all) => add({ k: 'w', s: w, [mk]: 1, first: j === 0, last: j === all.length - 1 }, j ? false : glue));
      i += m[0].length; glue = true; continue;
    }
    m = /^[^\s\u200b{\[\n]+/.exec(rest) || [rest[0]];
    add({ k: 'w', s: m[0] }, glue); i += m[0].length; glue = true;
  }
  return out;
}
const plain = str => parse(str).map(t => t.k === 'br' ? ' ' : (t.glue ? '' : ' ') + (t.k === 'slot' ? t.opts[0] : t.s)).join('').trim();
const countWords = str => plain(str).split(/\s+/).filter(Boolean).length;

/* Build one text block. words[]: {el, i (inner, moves), n (letters), tok, letters?} in reading order. */
function text(str, o = {}) {
  const el = h('div.t' + (o.cls ? '.' + o.cls : '')), words = []; if (RTL.test(str)) el.dir = 'rtl';
  let group = null;
  for (const tok of parse(str)) {
    if (tok.k === 'br') { el.append(h('br')); group = null; continue; }
    const inner = h('span.i'), w = h('span.w', null, inner), rec = { el: w, i: inner, tok, n: (tok.s || tok.opts?.[0] || '').length };
    if (tok.k === 'w') {
      w.classList.toggle('acc', !!tok.acc); w.classList.toggle('ital', !!tok.ital); w.classList.toggle('mark', !!tok.mark); w.classList.toggle('cut', !!tok.cut);
      if (tok.mark) { rec.bar = h('span.bar'); w.prepend(rec.bar); }
      if (o.letters) rec.letters = glyphs(tok.s).map((c, i, all) => { const l = h('span.l', { text: c, style: tok.acc ? { '--p': 100 * i / all.length + '%', '--q': 100 * (i + 1) / all.length + '%' } : null }); inner.append(l); return l; });
      else inner.append(tok.s);
      if (tok.ring) { rec.pen = svg('path', { pathLength: 1 }); w.append(svg('svg', { class: 'pen' }, rec.pen)); }
      if (tok.sel) { rec.sel = h('span.sel', null, h('i'), h('i'), h('i'), h('i'), svg('svg', { viewBox: '0 0 32 32' }, svg('path', { d: 'M6 3.2 25.4 16.1c1 .7.6 2.2-.6 2.3l-8.3.9-4.4 7.5c-.6 1.1-2.2.8-2.4-.4L5 4.4C4.8 3.300 5.300 2.700 6 3.200Z', fill: '#0b0b0c', stroke: '#fff', 'stroke-width': 2, 'stroke-linejoin': 'round' }))); w.append(rec.sel); }
      if (tok.ring || tok.sel) w.style.margin = '0 .15em';                // room for the line around it
      if (tok.cut) { rec.strike = h('span.strike'); inner.append(rec.strike); }
    } else if (tok.k === 'pose') {                                        // a figure that stands in the line
      w.classList.add('posew'); inner.append(h('img', { src: tok.pose.src, style: { height: '1.75em', width: f2(1.75 * tok.pose.w / tok.pose.h) + 'em', display: 'block' } })); rec.n = 3;
    } else if (tok.k === 'pill') {
      w.classList.add('pillw'); inner.classList.add('pill'); if (tok.icon) inner.append(icon(tok.icon)); if (tok.s) inner.append(h('span', { text: tok.s })); else inner.classList.add('only');
    } else {
      w.classList.add('slot', 'acc'); rec.col = h('span.col', null, tok.opts.map(x => h('span', { text: x }))); inner.append(rec.col); rec.n = Math.max(...tok.opts.map(x => x.length));
    }
    if (tok.glue && group) group.append(w);
    else { if (el.childNodes.length && el.lastChild.nodeName !== 'BR') el.append(' '); group = h('span.g', null, w); el.append(group); }
    words.push(rec);
  }
  return { el, words, n: words.length };
}
/* largest size <= size that fits the box */
function fit(el, size, maxW, maxH) {
  el.style.maxWidth = maxW + 'px';
  let s = size * (el.classList.contains('t') && !el.classList.contains('sub') && film.look?.big || 1);
  for (let k = 0; k < 24; k++) {
    el.style.fontSize = s + 'px';
    const over = Math.max(el.scrollWidth / maxW, el.getBoundingClientRect().height / maxH, ...[...el.querySelectorAll('.g')].map(g => g.getBoundingClientRect().width / maxW));
    if (over <= 1.002) break;
    s *= Math.max(.8, Math.min(.97, 1 / over ** .6));
  }
  return s;
}
/* ---- a film that follows a voice ----
   While a scene is built, HEAR holds what is said in it: {v: {dur, words: [[from, to, word]], marks: [seconds]}, t0: when the voice starts on the scene's clock, k: words already matched}.
   Words on the screen that the voice also says appear when they are said. */
let HEAR = null;
const NUMS = { zero: 0, one: 1, two: 2, three: 3, four: 4, five: 5, six: 6, seven: 7, eight: 8, nine: 9, ten: 10, eleven: 11, twelve: 12, fifteen: 15, twenty: 20, thirty: 30, forty: 40, fifty: 50, sixty: 60, seventy: 70, eighty: 80, ninety: 90, hundred: 100, thousand: 1000 };
const bare = s => String(s ?? '').toLowerCase().normalize('NFKD').replace(/[^\p{L}\p{N}]+/gu, ''), numOf = s => NUMS[s] ?? (/^\d/.test(s) ? parseFloat(s) : null);
const SMALL = new Set('the and for you your with that this are its our from into has have can not but'.split(' '));      // they are said everywhere: an item on the screen is not found by them
/* the same word with another ending: film and films, run and running; but not film and five, or live and line */
const cutEnd = w => w.replace(/(?<=...)(?:ing|iest|ies|ied|ier|est|ed|es|er|(?<!s)s|e|y)$/, ''), stem = w => cutEnd(cutEnd(w)).replace(/(.)\1$/, '$1');
const alike = (a, b) => { const n = Math.min(a.length, b.length), p = Math.max(5, n - 1); return a === b || n > 4 && a.slice(0, p) === b.slice(0, p) || n > 2 && stem(a) === stem(b) || numOf(a) != null && numOf(a) === numOf(b); };
/* the times that are not known lie between their neighbours */
const fillIn = at => { const known = at.map((t, i) => [i, t]).filter(q => q[1] != null); return at.map((t, i) => { if (t != null) return t; const a = known.filter(q => q[0] < i).pop(), z = known.find(q => q[0] > i); return a && z ? lerp(a[1], z[1], (i - a[0]) / (z[0] - a[0])) : a ? a[1] + .22 * (i - a[0]) : Math.max(0, z[1] - .22 * (z[0] - i)); }); };
/* when each of these words is said, or null if the voice says something else */
function heard(ws, share = .6) {
  const V = HEAR.v.words, B = V.map(w => bare(w[2])), need = ws.filter(w => bare(w)).length; let best = { hit: 0 };
  for (const from of new Set([HEAR.k, 0])) {
    let j = from, hit = 0; const at = ws.map(w => { const q = bare(w); if (!q) return null; for (let n = j; n < Math.min(V.length, hit ? j + 7 : V.length); n++) if (alike(q, B[n])) { j = n + 1; hit++; return V[n][0]; } return null; });
    if (hit > best.hit) best = { hit, at, j };
  }
  if (!need || best.hit < Math.max(1, need * share)) return null;
  HEAR.k = best.j; return fillIn(best.at).map(t => HEAR.t0 + t - .06);
}
/* word starts on the sixteenth grid: short words quick, long words slower; or with the voice. A scene does not stay empty until its words are said (HEAR.alone: 1 = it has only words, 2 = the title of things that come later) */
function wordTimes(words, beat, start = 0, dense = words.length > 9 ? .5 : 1, lead = 0) {
  const said = HEAR && heard(words.map(w => w.tok.s || w.tok.opts?.[0]));
  const empty = said && HEAR.alone && !start && said[0] > lead + .9 && (HEAR.alone < 2 || !(HEAR.t0 + HEAR.v.marks?.[0] < said[0]));
  if (said && !empty) return words.map((w, k) => { w.at = said[k]; w.next = said[k + 1] ?? said[k] + .4; return w.at; });
  let t = start + lead;                                                    // the first word is early, the others sit on the grid
  return words.map((w, k) => { const at = k ? t : start, n = w.tok.k === 'slot' ? 8 : w.n; t += beat / 4 * (n <= 3 ? 1 : n <= 8 ? 2 : 3) * dense * (/[,.:;!?—]$/.test(w.tok.s || '') ? 1.5 : 1); w.at = at; w.next = t; return at; });
}
/* ways a word can arrive; t = seconds since its own start */
const IN = {
  blur(w, t, em) { const p = spring(t, 2.6, 1), q = E.out(seg(t, 0, .24)); set(w.i, { y: .34 * em * (1 - p), b: .16 * em * (1 - q), o: seg(t, 0, .17) }); },
  rise(w, t, em) { const p = E.expo(seg(t, 0, .62)); set(w.i, { y: 1.12 * em * (1 - p), r: 5 * (1 - p), o: t > 0 ? 1 : 0 }); },
  zoom(w, t, em) { const p = E.expo(seg(t, 0, .42)); set(w.i, { s: 1 + .55 * (1 - p), b: .12 * em * (1 - seg(t, 0, .2)), o: seg(t, 0, .1) }); },
  wave(w, t, em) { set(w.i, { o: t > 0 ? 1 : 0 }); w.letters?.forEach((l, i) => { const u = t - i * .022, p = spring(u, 2.4, .62); set(l, { y: .7 * em * (1 - p), r: 14 * (1 - p), o: seg(u, 0, .09) }); }); },
  glow(w, t, em) { set(w.i, { o: t > 0 ? 1 : 0 }); w.letters?.forEach((l, i) => { const u = t - i * .03, p = E.out(seg(u, 0, .3)); set(l, { y: .12 * em * (1 - p), o: p, b: .05 * em * (1 - p) }); l.style.textShadow = u > 0 && u < 1.1 ? `0 0 ${f2(.35 * em)}px color-mix(in srgb, var(--a) ${f2(90 * (1 - seg(u, .1, 1.1)))}%, transparent)` : ''; }); },
  /* letter after letter lights up and cools down to its own colour */
  neon(w, t, em) { set(w.i, { o: t > 0 ? 1 : 0 }); w.letters?.forEach((l, i) => { const u = t - i * .024, hot = E.out(seg(u, 0, .12)) * (1 - E.io(seg(u, .14, .8))), q = 1 - E.out5(seg(u, 0, .42)); set(l, { y: .2 * em * q, r: 5 * q, o: E.out(seg(u, 0, .2)) }); l.style.color = hot > .01 ? `color-mix(in oklch, var(--hot) ${f2(100 * hot)}%, currentcolor)` : ''; l.style.textShadow = hot > .01 ? `0 0 ${f2(.3 * em)}px color-mix(in srgb, var(--hot) ${f2(85 * hot)}%, transparent)` : ''; }); },
  /* typed in the accent colour, which then becomes its own; playText puts a block after the last letter */
  caret(w, t, em) { set(w.i, { o: t > -.15 ? 1 : 0 }); w.letters?.forEach((l, i) => { const u = t - i * TYPE, hot = 1 - E.io(seg(u, .2, .7)); l.style.opacity = u > 0 ? '' : f2(.2 * seg(u, -.15, 0)); l.style.color = hot > .01 ? `color-mix(in oklch, var(--a) ${f2(100 * hot)}%, currentcolor)` : ''; }); },
  block(w, t, em) { const p = E.expo(seg(t, 0, .2)); w.cover ||= w.el.appendChild(h('span.cover')); const q = E.io(seg(t, .2, .46)); set(w.i, { o: t > .14 ? 1 : 0 }); w.cover.style.clipPath = `inset(0 ${f2(100 * (1 - p))}% 0 ${f2(100 * q)}%)`; w.cover.style.visibility = t > 0 && q < 1 ? '' : 'hidden'; if (t > 0 && t < .5) extraSpeed = Math.max(extraSpeed, 14 * U); },
  /* a figure hops into the line, lands soft, and hops again now and then */
  poseIn(w, t, em, beat) { const p = spring(t, 1.7, .55), u = Math.max(0, t - 1.1), n = Math.floor(u / (beat * 4)), k = u - n * beat * 4, J = beat * 1.1, j = t > 1.1 && k < J ? Math.sin(Math.PI * k / J) : 0, land = t > 1.1 && k >= J ? Math.exp(-9 * (k - J)) * Math.sin(26 * (k - J)) : 0, sq = (t > 0 && t < 1.1 ? (1 - p) * .35 : 0) + .1 * land; set(w.i, { y: -.62 * em * j - 1.1 * em * Math.max(0, 1 - E.out(seg(t, 0, .26))), sx: 1 + sq - .05 * j, sy: 1 - sq + .07 * j + .012 * Math.sin(t * 5), o: seg(t, 0, .06) }); },
  /* wrong letters first, then the right ones from left to right; each letter keeps its own width, so the line stands still */
  decode(w, t, em) { set(w.i, { o: t > 0 ? 1 : 0 }); w.letters?.forEach((l, i) => { if (!l.c) { l.c = l.textContent; l.style.width = getComputedStyle(l).width; l.style.textAlign = 'center'; l.style.whiteSpace = 'nowrap'; } const u = t - i * .03, on = u > 0, right = u > .3; const G = /[a-zA-Z0-9]/.test(l.c) && !/[iljtfrI1]/.test(l.c) ? '0<>#&X7KA+=Z' : '/1|:!;'; l.textContent = right || !on ? l.c : G[Math.floor(rand(l.c, i, Math.floor(u * 20)) * G.length)]; l.style.opacity = on ? right ? 1 : .55 : 0; l.style.color = on && !right ? 'var(--a)' : ''; }); },
  snap(w, t) { set(w.i, { o: t >= 0 ? 1 : 0 }); },
};
const TYPE = .032, wantsLetters = fx => fx === 'caret' || fx === 'wave' || fx === 'glow' || fx === 'neon' || fx === 'decode';
/* one frame of a whole block; out: seconds since the block started to leave (<0: still here) */
function playText(b, t, fx, em, out = -1, beat = .5) {
  if (fx === 'caret') {
    const e = b.block ||= b.el.appendChild(h('span.block')), w = b.words.findLast(q => t >= q.at) || b.words[0], n = w.letters?.length || 1, l = w.letters?.[clamp(Math.floor((t - w.at) / TYPE), 0, n - 1)], end = b.words.at(-1), idle = t - end.at - (end.letters?.length || 1) * TYPE, at = l ? [l.offsetLeft + l.offsetWidth + w.i.offsetLeft, 0] : [w.el.offsetWidth, 0];
    e.style.left = f2(w.el.offsetLeft + at[0] + .07 * em) + 'px'; e.style.top = f2(w.el.offsetTop + w.el.offsetHeight / 2) + 'px'; e.style.visibility = out < 0 && t > -.1 && (idle < .1 || idle < 2.4 && idle % .56 < .3) ? 'visible' : 'hidden';
  }
  for (const w of b.words) {
    const u = t - w.at;
    (IN[w.tok.k === 'pose' ? 'poseIn' : w.tok.k === 'pill' ? 'pillIn' : fx] || IN.blur)(w, u, em, beat);
    if (w.bar) { const p = E.expo(seg(u, .06, .5)); w.bar.style.transform = `scaleX(${f2(p)})`; }
    if (w.pen) { if (!w.pen.hasAttribute('d')) { const bw = w.pen.parentNode.clientWidth / 100, bh = w.pen.parentNode.clientHeight / 40; let k = 0; w.pen.setAttribute('d', 'M24 7C54 -3 97 1 97 20 97 38 63 42 38 38 12 35 1 28 3 17 5 6 31 0 64 4'.replace(/-?\d+/g, v => f2(v * (k++ % 2 ? bh : bw)))); } const p = E.io(seg(u, .34, .92)); w.pen.style.strokeDasharray = '1 1'; w.pen.style.strokeDashoffset = f2(1 - p); w.pen.style.visibility = p > .004 && out < 0 ? 'visible' : 'hidden'; }
    if (w.sel) { const p = E.expo(seg(u, .32, .86)), q = E.io(seg(u, .95, 1.5)); w.sel.style.width = `calc(${f2(p)} * (100% + .36em))`; w.sel.style.height = `calc(${f2(p)} * (100% + .1em))`; w.sel.style.visibility = p > .004 && out < 0 ? 'visible' : 'hidden'; w.sel.lastChild.style.transform = `translate(${f2(.42 * q)}em,${f2(.2 * q)}em)`; if (p > 0 && p < 1) extraSpeed = Math.max(extraSpeed, 16 * U * (1 - p)); }
    if (w.strike) w.strike.style.transform = `scaleX(${f2(E.io(seg(u, .35, .7)))})`;
    if (w.col) slot(w, u, beat);
    if (out >= 0) { const p = E.in(seg(out, 0, .2)); w.i.style.transform += ` translateY(${f2(-.25 * em * p)}px)`; w.i.style.opacity = f2(+w.i.style.opacity * (1 - p)); w.i.style.filter = p > .02 ? `blur(${f2(.12 * em * p)}px)` : w.i.style.filter; }
  }
}
IN.pillIn = (w, t, em) => { const p = spring(t, 2.5, .6); set(w.i, { s: .4 + .6 * p, o: seg(t, 0, .1), r: -7 * (1 - p) }); };
const SLOT = 1.12;                                                        // line height of a roller, in em
function slot(w, u, beat) {
  const n = w.tok.opts.length, step = Math.max(beat * 2, .8); let pos = 0, wd = w.widths[0];
  for (let k = 1; k < n; k++) { const p = spring(u - .35 - k * step, 2.1, .78); pos += p; wd += (w.widths[k] - w.widths[k - 1]) * clamp(p); }
  w.col.style.transform = `translateY(${f2(-pos * SLOT)}em)`; w.i.style.width = f2(wd) + 'px'; put.push(w.col.firstChild);
  [...w.col.children].forEach((c, k) => { c.style.opacity = f2(clamp(1.35 - Math.abs(k - pos) * 1.5)); });
}
const slotTime = (b, beat) => Math.max(0, ...b.words.filter(w => w.col).map(w => w.at + .35 + (w.tok.opts.length - 1) * Math.max(beat * 2, .8) + .3));
/* a picker is as wide as the word it shows; the lines are broken for its widest word and stay so */
const measureSlots = b => {
  if (!b.words.some(w => w.col)) return; const rows = [...b.el.querySelectorAll(':scope>.g')].map(e => { const r = e.getBoundingClientRect(); return [e, r.top + r.height / 2]; }); rows.forEach(([e, y], i) => { if (i && y - rows[i - 1][1] > b.em * .6) e.before(h('br')); }); b.el.style.whiteSpace = 'nowrap';
  for (const w of b.words) if (w.col) { w.widths = [...w.col.children].map(c => c.getBoundingClientRect().width + 1); w.i.style.width = w.widths[0] + 'px'; }
};
/* a line of supporting text used by many scenes */
function caption(str, c, o = {}) {
  const fx = o.fx || c.film.fx2, b = text(str, { letters: wantsLetters(fx), cls: o.cls || 'cap' });
  b.fx = fx; b.play = (t, out = -1) => playText(b, t, fx, b.em, out, c.beat);
  b.place = (size, maxW, maxH) => { b.em = fit(b.el, size, maxW, maxH); measureSlots(b); return b; };
  b.time = (start = 0, dense) => { wordTimes(b.words, c.beat, start, dense, start ? 0 : c.lead); b.done = Math.max(b.words[b.words.length - 1].at + .35, slotTime(b, c.beat)); return b; };
  return b;
}
const readTime = n => .45 + .23 * n;                                      // seconds a line of n words needs on screen

// ---------- cursor ----------
function cursor(c, size = 58 * U) {
  const el = h('div.cursor', { style: { width: size, height: size } }, svg('svg', { viewBox: '0 0 32 32' }, svg('path', { d: 'M6 3.2 25.4 16.1c1 .7.6 2.2-.6 2.3l-8.3.9-4.4 7.5c-.6 1.1-2.2.8-2.4-.4L5 4.4C4.8 3.300 5.300 2.700 6 3.200Z', fill: '#0b0b0c', stroke: '#fff', 'stroke-width': 2, 'stroke-linejoin': 'round' })));
  const ring = h('div.ring'); c.cam.append(ring, el);
  /* path: [{t, x, y, click}] arrival times; it travels on an arc and slows down near the target */
  return (t, path, z = 1) => {
    let x = path[0].x, y = path[0].y, down = 0, rg = 0, last = path[0];
    for (let i = 1; i < path.length; i++) {
      const a = path[i - 1], b = path[i], d = Math.hypot(b.x - a.x, b.y - a.y), D = b.dur || clamp(.34 + d / (2600 * U), .4, .95), p = E.io(seg(t, b.t - D, b.t)) * .35 + E.out5(seg(t, b.t - D, b.t)) * .65;
      if (p <= 0) break;
      const bow = Math.sin(Math.PI * p) * d * .09 * (i % 2 ? 1 : -1), nx = -(b.y - a.y) / (d || 1), ny = (b.x - a.x) / (d || 1);
      x = lerp(a.x, b.x, p) + nx * bow; y = lerp(a.y, b.y, p) + ny * bow; last = b;
    }
    for (const q of path) if (q.click) { const u = t - q.t - .06; down = Math.max(down, u > -.09 && u < .3 ? (u < 0 ? E.out(1 + u / .09) : 1 - spring(u, 3, .7)) : 0); if (u > 0 && u < .55) rg = { q, p: u / .55 }; }
    set(el, { x: x - size * .17, y: y - size * .1, s: (1 - .2 * down) / z, o: seg(t, path[0].t, path[0].t + .15) });
    if (rg) set(ring, { x: rg.q.x, y: rg.q.y, s: (.2 + 1.5 * E.out5(rg.p)) / z, o: .55 * (1 - rg.p) }); else set(ring, { o: 0 });
  };
}

// ---------- camera ----------
/* keys: [[t, {x, y, z, rx, ry, r}, speed?]]: look at point x,y (scene pixels) with zoom z */
function camera(t, keys, T, o = {}) {
  const g = (k, d) => follow(t, keys.map(q => [q[0], q[1][k] ?? d, q[2]]), o.f || .75, 1);
  const lz = follow(t, keys.map(q => [q[0], Math.log(q[1].z ?? 1), q[2]]), o.f || .75, 1);
  const drift = o.drift ?? .045, z = Math.exp(lz + drift * (t / Math.max(T, 1)));
  return { x: g('x', W / 2) + wobble(t, 'cx') * 5 * U, y: g('y', H / 2) + wobble(t, 'cy') * 4 * U, z, rx: g('rx', 0), ry: g('ry', 0) + wobble(t, 'ry', .11) * (o.sway || 0), r: g('r', 0) };
}
function aim(el, c) {
  el.style.transform = `translate3d(${W / 2}px,${H / 2}px,0)` + (c.rx || c.ry ? ` perspective(${f2(1900 * U)}px)` : '') + (c.rx ? ` rotateX(${f2(c.rx)}deg)` : '') + (c.ry ? ` rotateY(${f2(c.ry)}deg)` : '') + (c.r ? ` rotate(${f2(c.r)}deg)` : '') + ` scale(${f2(c.z)}) translate3d(${f2(-c.x)}px,${f2(-c.y)}px,0)`;
}
