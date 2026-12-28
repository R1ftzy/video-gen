'use strict';
/* Backgrounds. WORLD.name(box, tone, key) -> draw(t, beatPulse). They stay behind the camera and never carry facts. */
const blob = (box, col, size) => { const e = h('div', { style: { width: size, height: size, left: -size / 2, top: -size / 2, background: `radial-gradient(closest-side, ${col}, transparent)` } }); box.append(e); return e; };
const amber = (C, H) => C > .05 && H > 50 && H < 95;                          // on black, its lighter and greener neighbours are khaki; copper is not
const alpha = (c, a) => css(c, a);
const WORLD = {
  plain() { return () => {}; },
  /* a clean canvas with light coming from one edge and a weaker answer from the far corner */
  glow(box, T, key) {
    const [L, C, Hu] = T.raw, m = Math.max(W, H), on = T.name === 'accent', sgn = rand(key, 'side') < .5 ? 1 : -1, low = rand(key, 'low') < .7, warm = T.dark && !on && amber(C, Hu);
    const cs = on ? [[clamp(L + (T.dark ? .16 : -.12)), .16, T.set.H + 12], [T.dark ? .4 : .75, .17, T.set.H - 14], [.7, .16, T.set.H + 24]] : [[T.dark ? L * .8 : L, C, warm ? Hu - 15 : Hu], ...(warm ? [[L * .8, C, Hu - 30], [L * .8, C, Hu - 45]] : [[clamp(L + .12), C * .8, Hu + 16], [clamp(L + .08), C * .85, Hu - 14]])], al = on ? [.6, .55, .4] : T.dark ? [.62, .3, .2] : [.5, .3, .2];
    const at = low ? [[.5 + .1 * sgn, 1.2, 1.3], [.5 - .5 * sgn, 1.05, .8], [.5 + .62 * sgn, -.12, .6]] : [[.5 + .62 * sgn, .1, 1.2], [.5 - .6 * sgn, 1.1, .9], [.5 + .5 * sgn, 1.1, .5]];
    const spots = at.map(([x, y, s], i) => ({ x, y, e: blob(box, alpha(cs[i], al[i]), m * s) }));
    return (t, pulse) => spots.forEach((q, i) => { q.e.style.transform = `translate(${f2(W * (q.x + .06 * wobble(t, key + i, .1)))}px,${f2(H * (q.y + .05 * wobble(t, key + i + 'y', .08)))}px) scale(${f2(1 + .06 * pulse)})`; });
  },
  /* the edge of a planet with the light behind it */
  horizon(box, T, key) {
    const r = Math.max(W * 1.15, H * 1.05), d = r * 2.5, rim = [T.dark ? .93 : clamp(T.raw[0] + .1), T.raw[1] * .45, T.raw[2]], halo = blob(box, alpha(T.raw, T.dark ? .75 : .5), W * 1.5);
    const e = h('div', { style: { width: d, height: d, left: (W - d) / 2, top: 0, background: `radial-gradient(circle ${r}px at 50% 50%, ${T.bg} 97%, ${alpha(T.raw, T.dark ? .55 : .4)} 99.55%, ${alpha(rim, 1)} 99.93%, ${alpha(rim, .9)} 100%, ${alpha(T.raw, .6)} 100.25%, ${alpha(T.raw, .22)} 102.5%, transparent 109%)` } });
    e.style.webkitMaskImage = `radial-gradient(ellipse ${f2(W * .56)}px ${f2(H * 1.2)}px at 50% ${f2(d / 2 - r)}px, #000 20%, transparent 100%)`; const lid = h('div', { style: { width: d, height: d, left: (W - d) / 2, top: 0, background: `radial-gradient(circle ${r}px at 50% 50%, ${T.bg} 98.6%, transparent 99.6%)` } }); box.append(lid, e);
    return (t, pulse) => { const y = H * ((box.dataset.low ? .965 : .83) - .05 * E.out(seg(t, 0, 7))), q = `translateY(${f2(y - (d / 2 - r))}px)`; e.style.transform = lid.style.transform = q; e.style.opacity = f2(.82 + .18 * pulse); halo.style.transform = `translate(${W / 2}px,${f2(y + H * .02)}px) scale(${f2(1 + .05 * pulse)},${f2(.42 + .05 * pulse)})`; };
  },
  grid(box, T, key) {
    const g = 120 * U, e = h('div', { style: { inset: `-${g}px`, background: `linear-gradient(${T.line} ${1.5 * U}px, transparent 0) 0 0/${g}px ${g}px, linear-gradient(90deg, ${T.line} ${1.5 * U}px, transparent 0) 0 0/${g}px ${g}px` } });
    const glow = blob(box, alpha(T.raw, T.dark ? .4 : .3), Math.max(W, H) * 1.1), cells = [...Array(9)].map((_, i) => h('div', { style: { width: g - 1.5 * U, height: g - 1.5 * U, background: css(T.raw) } }));
    e.append(...cells); box.append(e); box.style.webkitMaskImage = ''; e.style.webkitMaskImage = 'radial-gradient(ellipse 62% 62% at 50% 50%, transparent 26%, #000 92%)';
    return (t, pulse) => { glow.style.transform = `translate(${f2(W * (.5 + .1 * wobble(t, key)))}px,${f2(H * 1.02)}px)`; e.style.transform = `translate(${f2(-t * 14 * U % g)}px,${f2(-t * 9 * U % g)}px)`; cells.forEach((c, i) => { const n = Math.floor(t / 1.1 + i * .37), u = (t / 1.1 + i * .37) % 1; c.style.position = 'absolute'; c.style.left = Math.floor(rand(key, i, n) * (W / g + 2)) * g + 1.5 * U + 'px'; c.style.top = Math.floor(rand(key, i, n, 2) * (H / g + 2)) * g + 1.5 * U + 'px'; c.style.opacity = f2(.5 * Math.sin(Math.PI * u) ** 2); }); };
  },
  dots(box, T, key) {
    const step = 30 * U, cv = h('canvas', { width: W, height: H }), g = cv.getContext('2d'); box.append(blob(box, alpha(T.raw, T.dark ? .3 : .24), Math.max(W, H) * 1.2), cv);
    const cx = W * (.5 + .3 * (rand(key) - .5)), cy = H * 1.08, first = box.firstChild; first.style.transform = `translate(${W / 2}px,${H}px)`;
    return (t, pulse) => {
      g.clearRect(0, 0, W, H); g.fillStyle = T.a;
      for (let y = step / 2; y < H + step; y += step) for (let x = step / 2; x < W + step; x += step) {
        const d = Math.hypot(x - cx, (y - cy) * 1.25) / (H * 1.15), mid = Math.hypot((x - W / 2) / W, (y - H / 2) / H) * 2, w = Math.sin(d * 9 - t * 2.3 + Math.sin(x / W * 5 + t * .6) * .8);
        const r = step * .27 * clamp(.18 + .5 * w + .25 * pulse) * clamp(mid * 1.15 - .42);
        if (r > .35 * U) { g.globalAlpha = clamp(.95 - d * .55, .1, .85); g.beginPath(); g.arc(x, y, r, 0, TAU); g.fill(); }
      }
    };
  },
  aurora(box, T, key) {
    const [L, C, Hu] = T.raw, m = Math.max(W, H), dark = T.dark && T.name !== 'accent', base = T.name === 'accent' ? rgb2lch([0, 0, 0].map((_, i) => +T.bg.match(/\d+/g)[i] / 255)) : [L, C, Hu];
    const green = base[2] > 90 && base[2] < 230, olive = d => { const q = (base[2] + d + 360) % 360; return dark ? amber(base[1], base[2]) && q > 95 && q < 180 : q > (green ? 40 : 100) && q < 136; };      // a light that would turn to olive or khaki goes to the other side of the colour circle: beside amber, copper
    const cols = [0, 45, -40, 80, -70].map((d, i) => { const c = [clamp(base[0] + (dark ? -.18 : .08) + (i % 2 ? .1 : -.06)), Math.min(.21, Math.max(base[1], .12)), base[2] + (olive(d) ? -d : d)]; return olive(d) && T.dark && !dark ? readable(c, [1, 0, 0], 2.2) : c; });
    const bs = cols.map((c, i) => blob(box, alpha(c, dark ? .55 : .8), m * (.75 + .2 * rand(key, i))));
    return (t, pulse) => bs.forEach((e, i) => { const a = t * .22 + i * TAU / 5 + rand(key, i, 'a') * 2; e.style.transform = `translate(${f2(W * (.5 + .46 * Math.cos(a)))}px,${f2(H * (.55 + .5 * Math.sin(a * 1.3)))}px) scale(${f2(1 + .06 * pulse)})`; });
  },
  rays(box, T, key) {
    const m = Math.hypot(W, H) * 1.7, n = 9, stops = [...Array(n)].map((_, i) => { const a = i * 40, w = 8 + 12 * rand(key, i); return `transparent ${a}deg, ${alpha(T.raw, T.dark ? .3 : .24)} ${f2(a + w / 2)}deg, transparent ${f2(a + w)}deg`; }).join(',');
    const e = h('div', { style: { width: m, height: m, left: W / 2 - m / 2, top: H * 1.02 - m / 2, background: `conic-gradient(${stops})` } }), g = blob(box, alpha(T.raw, T.dark ? .6 : .5), W * 1.1);
    e.style.webkitMaskImage = 'radial-gradient(closest-side, #000 10%, transparent 82%)'; box.append(e); g.style.transform = `translate(${W / 2}px,${H * 1.05}px)`;
    return (t, pulse) => { e.style.transform = `rotate(${f2(t * 5)}deg)`; e.style.opacity = f2(.75 + .25 * pulse); };
  },
  /* wide discs, one in the other, that breathe with the beat */
  rings(box, T, key) {
    const m = Math.max(W, H), on = T.name === 'accent', c = on ? null : [T.dark ? T.raw[0] : clamp(T.raw[0] + .12, .56, .84), T.raw[1], T.raw[2]], deep = T.dark || on, under = WORLD.bloom(box, T, key), rs = [[1.04, .16], [.78, .3], [.57, .9]].map(([k, o], i) => { const e = h('div', { style: { width: m * k, height: m * k, left: (W - m * k) / 2, top: (H - m * k) / 2, borderRadius: '50%', background: on ? `rgba(255,255,255,${.12 + .08 * i})` : deep ? css(c, .1 + .04 * i) : i === 2 ? alpha(rgb2lch([1, 1, 1]), o) : css(c, o) } }); box.append(e); return e; });
    return (t, pulse) => { under(t, pulse); rs.forEach((e, i) => { e.style.transform = `scale(${f2(spring(t - .1 * (2 - i), 1.1, .8) * (1 + .03 * wobble(t, key + i, .1) + .022 * pulse) + .001)})`; }); };
  },
  /* the colour stands at the foot of the frame like water and breathes; on a strong ground it fills the frame and leaves white at the top */
  bloom(box, T, key) {
    const on = T.name === 'accent', c = on ? null : [clamp(T.dark ? T.raw[0] * .86 : T.raw[0] + .12, .56, .84), T.raw[1], T.raw[2]], a = q => on ? T.bg.replace('rgb(', 'rgba(').replace(')', `,${q})`) : css(c, q), [cy, ry, rx, core] = on ? [1.3, 1.46, 1.21, .48] : T.dark ? [1.05, .85, .62, 0] : [1.3, .88, 1.36, 0], n = 10, k = P ? 1.5 : 1;
    const stops = [...Array(n + 1)].map((_, i) => { const u = 1 - i / n; return `${a(f2(Math.min(.999, u * u * (3 - 2 * u))))} ${f2(100 * (core + (1 - core) * i / n))}%`; }).join(','); if (on) box.append(h('div', { style: { inset: 0, background: T.set.light.bg } }));
    const e = h('div', { style: { left: -W * .3, top: -H * .3, width: W * 1.6, height: H * 1.6, background: `radial-gradient(ellipse ${f2(rx * W * k)}px ${f2(ry * H)}px at 50% ${f2(H * (cy + .3))}px, ${stops})` } }); box.append(e);
    return (t, pulse) => { e.style.transform = `translate(${f2(W * (-.03 + .075 * wobble(t, key, .07)))}px,${f2(H * (.03 * wobble(t, key + 'y', .09) + (on ? -.05 : .16) * (1 - E.out(seg(t, 0, 1.3))) - .012 * pulse))}px)`; };
  },
  /* a field of dots seen from low above, with slow swell */
  waves(box, T, key) {
    const cv = h('canvas', { width: W, height: H }), g = cv.getContext('2d'), hy = H * (box.dataset.low ? .74 : .5), nx = 84, nz = 46, glow = blob(box, alpha(T.raw, T.dark ? .55 : .36), Math.max(W, H) * 1.25), ph = rand(key) * 9; glow.style.transform = `translate(${W / 2}px,${f2(hy + H * .1)}px) scale(1.1,.4)`; box.append(cv);
    return (t, pulse) => {
      g.clearRect(0, 0, W, H); g.fillStyle = T.a;
      for (let j = 0; j < nz; j++) {
        const z = 1 + (1 - ((j + t * .55) % nz) / nz) * 9, k = 1 / z, fog = clamp((10 - z) / 6) * clamp((z - 1) * 3);
        for (let i = 0; i < nx; i++) {
          const x = (i - nx / 2 + .5) * .2, y = .62 - .2 * Math.sin(x * 1.1 + t * .9 + ph) * Math.cos(z * .9 - t * .7) - .09 * Math.sin(x * 2.7 - z * 1.7 + t * 1.3) * (1 + .5 * pulse), X = W / 2 + x * k * W * .62, Y = hy + y * k * H * .82;
          if (X < -9 || X > W + 9 || Y > H + 9) continue; const up = (.62 - y) / .29, r = Math.max(.9 * U, 11 * U * k * (.75 + .6 * up)); g.globalAlpha = clamp(fog * (.55 + .7 * up)); g.beginPath(); g.arc(X, Y, r, 0, TAU); g.fill();
        }
      }
    };
  },
  /* light falling through haze */
  beams(box, T, key) { return shade(box, T, key, `
    vec2 q = vec2((uv.x-.5)*A, uv.y); float side = s<.5?-1.:1.; vec2 src = vec2(side*.75*A, 1.35); vec2 d = q-src; float an = atan(d.x, -d.y), r = length(d);
    float v = .55*pow(.5+.5*sin(an*17.+t*.5+s*20.), 3.)+.35*pow(.5+.5*sin(an*31.-t*.7+s*7.), 2.)+.3*pow(.5+.5*sin(an*7.+t*.23), 2.);
    v *= smoothstep(1.75, .1, r)*1.25; float haze = .5+.5*sin(q.x*2.1+t*.2+3.*sin(q.y*1.4-t*.13)); v *= .72+.45*haze; col = mix(bg, mix(a, c, v*.6), clamp(v*(dark>.5?.95:.6),0.,1.)); col += dark*c*pow(max(0.,1.-r*.72), 3.)*.5;`); },
  /* folded cloth, lit from above, in one colour */
  silk(box, T, key) { return shade(box, T, key, `
    vec2 p = (uv-.5)*vec2(A,1.)*1.55+s*9.; float e = .006, z = hgt(p), dx = hgt(p+vec2(e,0.))-z, dy = hgt(p+vec2(0.,e))-z; vec3 N = normalize(vec3(-dx,-dy,e*1.35)), Lg = normalize(vec3(-.45,.75,.5));
    float li = clamp(dot(N,Lg),0.,1.), sp = pow(clamp(dot(N,normalize(Lg+vec3(0.,0.,1.))),0.,1.), 26.), rim = pow(1.-N.z, 2.); vec2 m = (uv-.5)*vec2(1.,1.2); float away = smoothstep(.12,.62,length(m));
    vec3 lo = accent>.5 ? d : dark>.5 ? bg*.7 : mix(bg,a,.42), hi = accent>.5 ? mix(bg,c,.42) : dark>.5 ? mix(bg,a,.72) : vec3(1.);
    vec3 cloth = mix(lo, hi, smoothstep(0.,.95,li)) + sp*(accent>.5?.28:dark>.5?.42:.1)*c + rim*b*(dark>.5?.16:.04); col = mix(mix(bg, cloth, dark>.5?.34:.4), cloth, away);`,
    `float hgt(vec2 p){ float q = t*.13; for (float i=1.; i<4.; i++) { p.x += .6/i*sin(i*1.1*p.y+q+i*1.7); p.y += .5/i*cos(i*1.25*p.x-q*.8+i*2.3); } return .3*sin(p.x*1.9+p.y*1.1)+.12*sin(p.y*2.7-p.x*.6+q); }`); },
};
/* a landscape, or any picture, as the ground. Where words stand alone it is sharp and woven of small cells; behind cards and windows it is out of focus. A veil keeps the words readable on every picture */
const IMG = {}, HORIZON = { hills: .5, sky: .7, dusk: .58, peaks: .46, meadow: .68, dunes: .52 };
/* how light is a picture where the words stand? */
const light = (q, w, hh, y0, y1) => { const px = q.getImageData(w * .2, hh * y0, w * .6, hh * (y1 - y0)).data; let L = 0; for (let i = 0; i < px.length; i += 4) L += .2126 * lin(px[i] / 255) + .7152 * lin(px[i + 1] / 255) + .0722 * lin(px[i + 2] / 255); return L / (px.length / 4); };
/* a picture far out of focus, small, because the blur hides every detail */
function soften(src) {
  const im = IMG[src], w = Math.round(W / 8), hh = Math.round(H / 8), cv = h('canvas', { width: w, height: hh, style: { left: 0, top: 0, width: W, height: H } }), q = cv.getContext('2d', { willReadFrequently: true }), k = Math.max(w / im.width, hh / im.height) * 1.12;
  q.filter = `blur(${f2(24 * U / 8)}px) saturate(1.15)`; q.drawImage(im, (w - im.width * k) / 2, (hh - im.height * k) / 2, im.width * k, im.height * k); return { cv, L: light(q, w, hh, .25, .75) };
}
/* a story ends on its last picture, out of focus; the veil is only as strong as the words need. Under white words, a bright spot becomes grey: the average of the picture does not show it */
function after(box, T, { cv, L }) {
  if (T.dark) { const q = cv.getContext('2d'), d = q.getImageData(0, 0, cv.width, cv.height), p = d.data; for (let i = 0; i < p.length; i += 4) { const k = (1 + (.2126 * lin(p[i] / 255) + .7152 * lin(p[i + 1] / 255) + .0722 * lin(p[i + 2] / 255)) / .14) ** -.45; for (let j = 0; j < 3; j++) p[i + j] *= k; } q.putImageData(d, 0, 0); L = light(q, cv.width, cv.height, .25, .75); }
  const want = T.dark ? .07 : .7, a = clamp(T.dark ? 1 - want / L : (want - L) / (1 - L), .18, .8); box.append(cv, h('div', { style: { inset: 0, background: `rgba(${T.dark ? '6,8,14' : '255,255,255'},${f2(a)})` } }));
  return t => { cv.style.transform = `scale(${(1.02 + .008 * t).toFixed(4)})`; };
}
function land(box, T, key, name, kind) {
  let im = IMG[FILM.lands[name]]; const low = !!box.dataset.low && kind !== 'logo', g = Math.round(14.4 * U), nx = Math.ceil(W / g) + 1, ny = Math.ceil(H / g) + 1, hz = HORIZON[name] || .5, vx = rand(key, 'x') < .5 ? -1 : 1, ink = T.dark ? [9, 20, 38] : [255, 255, 255];
  /* white words on a bright landscape: the sky turns slate blue, the ground keeps its colours */
  if (T.dark) { const [cv, q] = [h('canvas', { width: im.width, height: im.height })].map(e => [e, e.getContext('2d', { willReadFrequently: true })])[0]; q.drawImage(im, 0, 0); const L = light(q, im.width, im.height, hz - .3, hz), k = Math.min(1, .17 / L) ** .45, col = f => `rgb(${[.8, .96, 1.24].map(m => Math.round(255 * Math.min(1, lerp(k * m, 1, f)))).join()})`, up = q.createLinearGradient(0, 0, 0, im.height); [[0, 0], [hz, .08], [Math.min(1, hz + .13), .74]].forEach(([y, f]) => up.addColorStop(y, col(f))); q.globalCompositeOperation = 'multiply'; q.fillStyle = up; q.fillRect(0, 0, im.width, im.height); im = cv; }
  /* the part of the picture that is seen: it covers the frame, its horizon lies under the words, and it moves slowly */
  const view = (q, w, hh, t, z0 = 1.1) => { const k = Math.max(w / im.width, hh / im.height) * (z0 + .005 * t), dw = im.width * k, dh = im.height * k; q.drawImage(im, (w - dw) * (.5 + vx * .012 * (t - 4)), clamp((low ? .5 : .63) * hh - hz * dh, hh - dh, 0), dw, dh); };
  const make = (w, hh, st) => { const cv = h('canvas', { width: w, height: hh, style: { left: 0, top: 0, ...st } }), q = cv.getContext('2d', { willReadFrequently: true }); q.imageSmoothingQuality = 'high'; return [cv, q]; }, [soft, sq] = make(Math.round(W / 6), Math.round(H / 6), { width: W, height: H, transformOrigin: '50% 50%' });
  sq.filter = `blur(${f2((low ? 34 : 20) * U / 6)}px)`; view(sq, soft.width, soft.height, 0, 1.16); const [cell, cq] = make(nx, ny, { width: nx * g, height: ny * g, imageRendering: 'pixelated' }); if (!low) { box.append(cell);
    const [net, nq] = make(nx * g, ny * g, { width: nx * g, height: ny * g }); for (let y = 0; y < ny; y++) for (let x = 0; x < nx; x++) { nq.fillStyle = 'rgba(0,0,0,.17)'; nq.fillRect(x * g, y * g, g, 1.6 * U); nq.fillRect(x * g, y * g, 1.6 * U, g); nq.fillStyle = 'rgba(255,255,255,.24)'; const d = Math.round(g * .36); nq.fillRect(x * g + (g - d) / 2 + .8 * U, y * g + (g - d) / 2 + .8 * U, d, d); } box.append(net); } box.append(soft);
  /* how light is it where the words stand? The veil is only as strong as it must be */
  const L = light(sq, soft.width, soft.height, low ? .1 : .3, low ? .9 : .7), want = T.dark ? .17 : low ? .74 : .56, a = clamp(T.dark ? (L - want) / Math.max(L - .008, .01) : (want - L) / (1 - L), low ? .16 : .04, .86);
  box.append(h('div', { style: { inset: 0, background: low ? `rgba(${ink},${f2(a)})` : `radial-gradient(ellipse 72% 62% at 50% 46%, rgba(${ink},${f2(a)}), rgba(${ink},${f2(a * .35)}))` } }));
  const [dots, dq] = kind === 'logo' ? make(W, H, {}) : []; if (dots) { box.append(dots); dq.fillStyle = T.set.light.a; }
  return t => {
    if (low) { soft.style.transform = `scale(${f2(1.04 + .004 * t)}) translate(${f2(vx * 18 * U * Math.sin(t * .2))}px,0)`; return; } view(cq, nx, ny, t); soft.style.opacity = f2(1 - E.io(seg(t, .05, .85))); soft.style.visibility = t < .85 ? '' : 'hidden';
    if (dots) { dq.clearRect(0, 0, W, H); if (t < 2.4) { const R0 = Math.hypot(W, H) * .62 * E.out(seg(t, .05, 1.9)), w = W * .13, k = 1 - seg(t, 1.1, 2.4); dq.beginPath(); for (let y = 0; y < ny; y++) for (let x = 0; x < nx; x++) { const X = (x + .5) * g, Y = (y + .5) * g, d = Math.hypot(X - W / 2, (Y - H * .46) * 1.35), e = Math.exp(-(((d - R0) / w) ** 2)) * k * (.35 + .9 * Math.sin(x * .33 + Math.sin(y * .21 + t * 2) * 2.2 + t * 3) ** 2), r = g * .5 * clamp(e); if (r > .6 * U) { dq.moveTo(X + r, Y); dq.arc(X, Y, r, 0, TAU); } } dq.fill(); } }
  };
}
/* a place that Blender has drawn, for a film with "real". Behind cards and windows it is far out of focus; behind words it is sharp, under a veil that is strongest in the middle */
const soft3 = (box, kind) => !!box.dataset.low && !/^(logo|model)$/.test(kind);
function place3(box, T, i, shot, veil, kind) {
  const low = soft3(box, kind), cv = h('canvas', { style: { left: 0, top: 0, width: W, height: H } }), g = cv.getContext('2d'), q = () => FILM.blends?.[shot], load = reel(q), ink = T.dark ? '6,9,16' : '255,255,255';
  box.append(cv, kind === 'model' ? topShade() : h('div', { style: { inset: 0, background: low ? `rgba(${ink},${veil})` : `radial-gradient(ellipse 78% 72% at 50% 48%, rgba(${ink},${veil}), rgba(${ink},${f2(veil * .3)}))` } }));
  return t => {
    const b = q(), s = film.scenes[i]; if (!b) return; const k = clamp(picNo(t + s.t0 - s.roll, b.fps), 0, b.n - 1); if (film.dry) { film.dry.push([shot, k]); return; }
    const [w, hh] = low ? [Math.round(W / 6), Math.round(H / 6)] : [b.w, b.h], e = low ? .05 : 0; if (cv.width !== w) { cv.width = w; cv.height = hh; if (low) g.filter = `blur(${f2(5 * U)}px)`; } return load(k).then(p => g.drawImage(p, -e * w, -e * hh, (1 + 2 * e) * w, (1 + 2 * e) * hh));
  };
}
/* one small WebGL picture for all shader backgrounds; soft pictures do not need full size */
let GLS;
function shade(box, T, key, body, fn = '') {
  const w = Math.round(W / 2.5), hh = Math.round(H / 2.5), cv = h('canvas', { width: w, height: hh, style: { width: W, height: H } }), g2 = cv.getContext('2d'); box.append(cv);
  if (!GLS) { const c = h('canvas', { width: w, height: hh }), g = c.getContext('webgl', { preserveDrawingBuffer: true, antialias: false }); if (!g) return () => {}; const b = g.createBuffer(); g.bindBuffer(g.ARRAY_BUFFER, b); g.bufferData(g.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), g.STATIC_DRAW); g.enableVertexAttribArray(0); g.vertexAttribPointer(0, 2, g.FLOAT, false, 0, 0); GLS = { c, g, made: {} }; }
  const { c, g, made } = GLS, on = T.name === 'accent', bg = rgb2lch(T.bg.match(/\d+/g).slice(0, 3).map(v => v / 255)), [L, C, Hu] = on ? bg : T.raw;
  const prog = made[body] ||= (() => { const p = g.createProgram(), add = (k, src) => { const s = g.createShader(k); g.shaderSource(s, src); g.compileShader(s); if (!g.getShaderParameter(s, g.COMPILE_STATUS)) throw Error(g.getShaderInfoLog(s)); g.attachShader(p, s); }; add(g.VERTEX_SHADER, 'attribute vec2 v;varying vec2 uv;void main(){uv=v*.5+.5;gl_Position=vec4(v,0.,1.);}');
    add(g.FRAGMENT_SHADER, `precision highp float;varying vec2 uv;uniform float t,s,A,dark,accent;uniform vec3 bg,a,b,c,d;float n(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}${fn}void main(){vec3 col;${body}gl_FragColor=vec4(clamp(col+(n(gl_FragCoord.xy)-.5)/160.,0.,1.),1.);}`); g.bindAttribLocation(p, 0, 'v'); g.linkProgram(p); return p; })();
  const rgb = q => lch2rgb(fitC(q)).map(v => gam(clamp(v))), col = { bg: rgb(bg), a: rgb([on ? clamp(L - .09) : T.dark ? clamp(L * .62) : L, Math.max(C, .1), Hu]), b: rgb([on ? clamp(L + .05) : T.dark ? clamp(L * .85) : clamp(L + .12), Math.max(C, .1), Hu + 38]), c: rgb([on ? clamp(L + .16) : T.dark ? .86 : .93, Math.min(C, .11), Hu - 18]), d: rgb(on && sunny(Hu) ? [L - .13, C, Hu + (Hu < 104 ? -24 : 20)] : [L * .74, C, Hu]) };
  return t => { g.useProgram(prog); const u = n => g.getUniformLocation(prog, n); g.uniform1f(u('t'), t); g.uniform1f(u('s'), rand(key, 'sh')); g.uniform1f(u('A'), W / H); g.uniform1f(u('dark'), T.dark && !on ? 1 : 0); g.uniform1f(u('accent'), on ? 1 : 0); for (const k in col) g.uniform3fv(u(k), col[k]); g.drawArrays(g.TRIANGLES, 0, 3); g2.drawImage(c, 0, 0); };
}
