'use strict';
/* People and halves: the speaker on camera, a small speaker who stays in the corner, two scenes side by side.
   The speaker is the picture of the recording that carries the voice. */

/* the speaker in a box of w x hh, framed on the face. Where the speech was cut the picture jumps a little closer or further away, as an editor would do it.
   o.face: height of the face as a part of the box; o.at: where the face sits in the box */
function speaker(c, w, hh, o = {}) {
  const q = c.vo?.pic; if (!q) throw Error('"talk" and "corner" need "voice": a video of the speaker, and "vo": the numbers of its lines');
  const cv = h('canvas', { width: Math.round(w), height: Math.round(hh), style: { width: w, height: hh, display: 'block' } }), g = cv.getContext('2d'), seen = new Map(), some = q.runs.map(r => r.face).find(Boolean) || [.5, .4, .3], cover = Math.max(w / q.w, hh / q.h), at = o.at || [.5, .42];
  const load = k => { if (!seen.has(k)) { if (seen.size > 24) seen.delete(seen.keys().next().value); seen.set(k, fetch(`${q.dir}/${String(k + 1).padStart(5, '0')}.jpg`).then(a => a.blob()).then(createImageBitmap)); } return seen.get(k); };
  return { el: cv, draw(t, T) {
    const k = clamp(Math.floor((t + STILL - c.v0) * q.fps) + q.first, 0, q.n - 1), i = Math.max(0, q.runs.findIndex(r => k < r.to)), f = q.runs[i].face || some, near = o.face ? clamp(o.face * hh / (f[2] * q.h * cover), 1, 2.4) : 1, s = cover * near * (i % 2 ? 1.13 : 1) * (1 + .04 * seg(t, 0, T)), sw = w / s, sh = hh / s, x = clamp(f[0] * q.w - sw * at[0], 0, q.w - sw), y = clamp(f[1] * q.h - sh * at[1], 0, q.h - sh);
    return load(k).then(b => { g.imageSmoothingQuality = 'high'; g.drawImage(b, x, y, sw, sh, 0, 0, cv.width, cv.height); });
  } };
}
/* who is speaking: a name and what they do */
function nametag(s, c) {
  const e = h('div', { style: { position: 'absolute', left: W * .06, bottom: H * (P ? .3 : .15), display: 'flex', alignItems: 'stretch', gap: 20 * U, textAlign: 'left' } }, h('div', { style: { width: 9 * U, borderRadius: 9 * U, background: 'var(--a)' } }), h('div', { style: { color: '#fff', textShadow: `0 ${2 * U}px ${22 * U}px rgba(0,0,0,.7)` } }, h('div', { 'data-t': 1, text: s.name, style: { fontSize: 50 * U, fontWeight: 680, letterSpacing: '-.03em', lineHeight: 1.12 } }), s.role ? h('div', { 'data-t': 1, text: s.role, style: { fontSize: 32 * U, fontWeight: 500, letterSpacing: '-.015em', marginTop: 4 * U, opacity: .88 } }) : null));
  c.wrap.append(e); return (t, T) => { const p = E.expo(seg(t, .45, 1.05)), q = seg(t, Math.min(T - .5, 4.2), Math.min(T - .1, 4.6)); e.style.clipPath = `inset(-20% ${f2(100 - 130 * p)}% -20% -5%)`; set(e, { x: -36 * U * (1 - p), o: 1 - E.io(q) }); };
}
/* ---- the speaker on camera; say: words beside or below the face ---- */
K.talk = (s, c) => {
  const card = s.style === 'card', cw = card ? (P ? W * .86 : W * (s.say ? .46 : .62)) : W, ch = card ? (P ? H * .5 : H * .78) : H, x = card ? (P ? W * .07 : s.say ? W * .94 - cw : (W - cw) / 2) : 0, y = card ? (P ? H * .08 : H * .11) : 0;
  const sp = speaker(c, cw, ch, card ? { face: .34 } : { at: [.5, .4], face: P ? .2 : 0 }), fr = h('div', { style: { overflow: 'hidden', borderRadius: card ? `calc(${44 * U}px*var(--rd))` : 0, boxShadow: card ? `0 ${50 * U}px ${110 * U}px ${-30 * U}px rgba(0,0,0,.5)` : '' } }, sp.el); c.cam.append(fr); box(fr, x, y, cw, ch);
  const low = !card && (s.say || s.name), shade = low ? h('div', { style: { position: 'absolute', left: 0, top: 0, width: W, height: H, background: 'linear-gradient(transparent 48%, rgba(0,0,0,.66))' } }) : null; if (shade) c.wrap.append(shade);
  const b = s.say ? caption(s.say, c, { cls: card && !P ? 'big.left' : 'big' }) : null; if (b) { c.wrap.append(b.el); b.el.style.position = 'absolute'; b.place(base() * (card ? .1 : .105), card && !P ? W * .4 : W * .86, H * .4); if (!card) onPicture(b.el); place(b, card && !P ? W * .06 : W / 2, card && !P ? H / 2 : P ? H * .74 : H * .82, card && !P ? 0 : .5, .5); b.time(c.lead + .1); }
  const tag = s.name ? nametag(s, c) : null, end = c.v0 + (c.vo?.dur || 3);
  return { need: end, words: s.say ? countWords(s.say) : 0, energy: 1.2, subs: !s.say, in: card ? fr : null, out: card ? fr : null, settle: T => T - .3, cues: s.name ? [[.45, 'whoosh3', -26]] : [], draw(t, T) { aim(c.cam, { x: W / 2, y: H / 2, z: 1 }); if (card) { const p = spring(t + .05, 1.2, .92); set(fr, { p: 2000 * U, y: H * .22 * (1 - p), rx: 14 * (1 - p), s: .94 + .06 * p, o: seg(t, 0, .1) }); } b?.play(t); tag?.(t, T); return sp.draw(t, T); } };
};
/* ---- two scenes at the same time; each one is laid out as if its half were the whole frame ---- */
const inFrame = (w, hh, fn) => { const k = [W, H, U, P]; W = w; H = hh; U = Math.min(w, hh) / 1080; P = hh > w * 1.05; try { return fn(); } finally { [W, H, U, P] = k; } };
K.split = (s, c) => {
  const m = 26 * U, hw = P ? W - 2 * m : (W - 3 * m) / 2, hh = P ? (H - 3 * m) / 2 : H - 2 * m, home = c.tone, other = home === 'accent' ? 'dark' : 'accent', kinds = s.split.map(kindOf);
  const part = s.split.map((q, j) => {
    const k = kinds[j], T = c.T.set[q.tone || (k === 'talk' ? home : kinds.includes('talk') || !j ? home : other)], e = h('div', { style: { position: 'absolute', left: P || !j ? m : 2 * m + hw, top: P && j ? 2 * m + hh : m, width: hw, height: hh, overflow: 'hidden', borderRadius: `calc(${40 * U}px*var(--rd))`, background: k === 'talk' ? '#000' : T === c.T ? 'transparent' : T.bg, color: T.ink, ...toneVars(T) } }), cam = h('div.cam', { style: { width: hw, height: hh } }); e.append(cam); c.wrap.append(e);
    const sc = inFrame(hw, hh, () => K[k](k === 'screen' ? { ...q, style: 'flat' } : k === 'cards' && !P ? { ...q, style: 'row' } : q, { ...c, key: c.key + j, wrap: e, cam, T, tone: T.name })); return { sc, e, x: P || !j ? m : 2 * m + hw };
  }), S = part.map(q => q.sc), face = kinds.indexOf('talk');
  return { need: Math.max(...S.map(q => q.need)), words: S.reduce((a, q) => a + (q.words || 0), 0), energy: 1.5, heavy: S.some(q => q.heavy), notes: S.flatMap(q => q.notes || []), subs: face >= 0 && S[face].subs ? (P ? true : [part[face].x + hw / 2, hw * .9]) : false, settle: T => Math.max(...S.map(q => q.settle ? inFrame(hw, hh, () => q.settle(T)) : T - .5)), arrange: T => S.forEach(q => inFrame(hw, hh, () => q.arrange?.(T))), cues: [[0, 'whoosh', -19], ...S.flatMap(q => (typeof q.cues === 'function' ? q.cues(3) : q.cues || []).slice(0, 8))],
    draw(t, T) { aim(c.cam, { x: W / 2, y: H / 2, z: 1 }); return Promise.all(part.map(({ sc, e }, j) => { const p = spring(t + .06 - .07 * j, 1.25, .9), d = (j ? 1 : -1) * (1 - p); set(e, { x: P ? 0 : W * .32 * d, y: P ? H * .3 * d : 0, o: seg(t, -.02 + .04 * j, .12 + .04 * j) }); return inFrame(hw, hh, () => sc.draw(t, T)); })); } };
};
/* a character of the film stands beside the scenes. It hops in, breathes, looks alive on the beat, and changes its pose with a small jump at a cut */
function friends() {
  const S = film.scenes, on = S.map(s => s.spec.friend && FILM.poses?.[String(s.spec.friend)]); if (!on.some(Boolean)) return;
  const who = i => String(S[i].spec.friend).split(':')[0] + (S[i].spec.side || ''), e = h('div', { id: 'friend', style: { position: 'absolute', left: 0, top: 0, zIndex: 85, transformOrigin: '50% 100%' } }), shade = h('div', { style: { position: 'absolute', left: '14%', right: '14%', bottom: -10 * U, height: 26 * U, borderRadius: '50%', background: 'radial-gradient(closest-side, rgba(0,0,0,.3), transparent)' } }), pics = S.map((s, i) => { if (!on[i]) return null; const q = on[i], hh = H * (P ? .26 : .4) * (s.spec.friendSize || 1), im = h('img', { src: q.src, style: { display: 'none', height: hh, width: hh * q.w / q.h, transformOrigin: '50% 100%' } }); e.append(im); return { im, hh, w: hh * q.w / q.h }; }); e.prepend(shade); film.stage.append(e);
  film.friend = t => {
    const i = S.findIndex(s => t >= s.cut && t < s.next); if (i < 0 || !on[i]) { e.style.display = 'none'; return; } const s = S[i], stay = i > 0 && on[i - 1] && who(i - 1) === who(i), goes = !(S[i + 1] && on[i + 1] && who(i + 1) === who(i)) && i < S.length - 1, u = t - s.cut - (stay ? 0 : .22), q = pics[i], B = film.beat;
    e.style.display = u < 0 ? 'none' : ''; pics.forEach((p, k) => { if (p) p.im.style.display = k === i ? 'block' : 'none'; }); const at = u % (B * 4), J = B * .9, hop = u > .9 && at < J ? Math.sin(Math.PI * at / J) : 0, come = stay ? 1 : spring(u, 1.6, .62), first = stay ? Math.exp(-7 * u) * Math.cos(16 * u) * .16 : (1 - come) * .3, land = u > .9 && at >= J ? Math.exp(-9 * (at - J)) * Math.sin(24 * (at - J)) * .05 : 0, out = goes ? E.in(seg(t, s.next - .24, s.next)) : 0;
    const left = s.spec.side === 'left', x = left ? W * .045 : W * .955 - q.w, y = H * .965 - q.hh; e.style.width = q.w + 'px'; e.style.height = q.hh + 'px';
    set(e, { x: x + (left ? -1 : 1) * W * .3 * out, y: y + H * .5 * (1 - Math.min(1, come)) - q.hh * .09 * hop - q.hh * .3 * (stay ? 0 : Math.sin(Math.PI * seg(u, 0, .34))) }); set(q.im, { sx: 1 + first + land - .03 * hop, sy: 1 - first - land + .05 * hop + .01 * Math.sin(u * 3.2), r: 1.2 * Math.sin(u * 1.7) }); shade.style.opacity = f2(1 - .5 * hop);
  };
}
/* the speaker in the corner stays where it is while the scenes behind it change */
function corners() {
  const S = film.scenes, on = S.map(s => !!(s.spec.corner && s.vo?.pic)); if (!on.some(Boolean)) return; const D = Math.min(W, H) * (P ? .34 : .3), views = S.map((s, i) => on[i] ? speaker(s, D, D, { face: .46, at: [.5, .48] }) : null), e = h('div', { id: 'corner', style: { position: 'absolute', width: D, height: D, [S.find(s => s.spec.corner).spec.corner === 'left' ? 'left' : 'right']: W * .035, bottom: H * (P ? .05 : .055), borderRadius: '50%', overflow: 'hidden', zIndex: 80, boxShadow: `0 0 0 ${7 * U}px #fff, 0 ${30 * U}px ${70 * U}px ${-14 * U}px rgba(0,0,0,.6)` } }); film.stage.append(e);
  film.corner = t => { const i = S.findIndex(s => t >= s.cut && t < s.next); if (i < 0 || !on[i]) { e.style.display = 'none'; return 0; } const s = S[i], p = Math.min(on[i - 1] ? 1 : spring(t - s.cut - .12, 1.9, .7), on[i + 1] || i === S.length - 1 ? 1 : 1 - E.in(seg(t, s.next - .22, s.next))); e.style.display = ''; e.style.transform = `scale(${f2(Math.max(.001, p))})`; if (e.firstChild !== views[i].el) e.replaceChildren(views[i].el); return views[i].draw(t - s.t0, s.T); };
}
