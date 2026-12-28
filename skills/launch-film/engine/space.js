/* The 3D engine: one WebGL renderer for the whole film. Every 3D scene has its own flat canvas that receives the finished picture,
   so any number of 3D scenes can share the renderer. Loaded only when a film has a 3D scene. Uses three.js (MIT). */
import * as THREE from 'three';
import { RoundedBoxGeometry } from './lib/RoundedBoxGeometry.js';
import { RoomEnvironment } from './lib/RoomEnvironment.js';

const V3 = (x, y, z) => new THREE.Vector3(x, y, z), rgb = c => { const m = /(\d+),\s*(\d+),\s*(\d+)/.exec(c); return new THREE.Color().setRGB(m[1] / 255, m[2] / 255, m[3] / 255, THREE.SRGBColorSpace); };
let R, ENV;
function engine() {
  if (R) return R;
  R = new THREE.WebGLRenderer({ antialias: true, alpha: true, preserveDrawingBuffer: true }); R.setPixelRatio(1); R.setSize(W, H, false); R.toneMapping = THREE.NeutralToneMapping; R.toneMappingExposure = 1;
  const p = new THREE.PMREMGenerator(R); ENV = p.fromScene(new RoomEnvironment(), .03).texture; return R;
}
export function stage(cv, T, fov = 26) {
  engine(); const g = cv.getContext('2d'), sc = new THREE.Scene(), cam = new THREE.PerspectiveCamera(fov, cv.width / cv.height, .05, 120), marks = []; sc.environment = ENV; sc.environmentIntensity = T.dark ? .55 : .8;
  const key = new THREE.DirectionalLight(0xffffff, T.dark ? 2.2 : 1.6); key.position.set(-3, 6, 5); const rim = new THREE.PointLight(rgb(T.a), T.dark ? 60 : 22, 0, 2); rim.position.set(3.4, 2.2, -3.2); sc.add(key, rim);
  return {
    sc, cam, T,
    /* follow points of an object so the shutter knows how fast it moves on screen */
    track(obj, pts) { marks.push(() => { const q = pts.map(p => obj.localToWorld(p.clone()).project(cam)); const xs = q.map(v => (v.x + 1) / 2 * W), ys = q.map(v => (1 - v.y) / 2 * H), l = Math.min(...xs), t = Math.min(...ys), r = Math.max(...xs), b = Math.max(...ys); return { left: l, top: t, right: r, bottom: b, width: r - l, height: b - t }; }); marks.els = marks.map(f => ({ getBoundingClientRect: f })); },
    shoot() { sc.updateMatrixWorld(true); cam.updateMatrixWorld(true); R.render(sc, cam); g.clearRect(0, 0, cv.width, cv.height); g.drawImage(R.domElement, 0, 0, cv.width, cv.height); if (marks.els) put.push(...marks.els); },
  };
}
const metal = (hex, rough = .36) => new THREE.MeshStandardMaterial({ color: hex, metalness: .92, roughness: rough });
/* the top of a long page; a picture that is wider than the screen gets black bars, as on a real device */
const picture = (img, aspect) => { const w = img.naturalWidth, hh = img.naturalHeight, bars = w / aspect / hh > 1.04, x = bars ? paint(w, Math.round(w / aspect), g => { g.fillRect(0, 0, w, w); g.drawImage(img, 0, (w / aspect - hh) / 2); }) : new THREE.Texture(img); x.colorSpace = THREE.SRGBColorSpace; x.anisotropy = 8; x.wrapS = x.wrapT = THREE.ClampToEdgeWrapping; const part = bars ? 1 : Math.min(1, w / aspect / hh); x.repeat.set(1, part); x.offset.set(0, 1 - part); x.needsUpdate = true; return { x, part }; };
const paint = (w, hh, draw) => { const c = h('canvas', { width: w, height: hh }); draw(c.getContext('2d')); const x = new THREE.CanvasTexture(c); x.colorSpace = THREE.SRGBColorSpace; x.anisotropy = 8; return x; };
const roundShape = (w, hh, r) => { const s = new THREE.Shape(), x = -w / 2, y = -hh / 2; s.moveTo(x + r, y); s.lineTo(x + w - r, y); s.absarc(x + w - r, y + r, r, -Math.PI / 2, 0); s.lineTo(x + w, y + hh - r); s.absarc(x + w - r, y + hh - r, r, 0, Math.PI / 2); s.lineTo(x + r, y + hh); s.absarc(x + r, y + hh - r, r, Math.PI / 2, Math.PI); s.lineTo(x, y + r); s.absarc(x + r, y + r, r, Math.PI, Math.PI * 1.5); return s; };
const flat = (w, hh, r) => { const g = new THREE.ShapeGeometry(roundShape(w, hh, r), 10), p = g.attributes.position, u = g.attributes.uv; for (let i = 0; i < p.count; i++) u.setXY(i, p.getX(i) / w + .5, p.getY(i) / hh + .5); return g; };
const shadow = (w, d, T) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, d), new THREE.MeshBasicMaterial({ transparent: true, depthWrite: false, toneMapped: false, color: T.dark ? 0x000000 : 0x14121f, map: null, alphaMap: paint(256, 256, g => { const q = g.createRadialGradient(128, 128, 0, 128, 128, 128); q.addColorStop(0, 'rgb(150,150,150)'); q.addColorStop(.45, 'rgb(95,95,95)'); q.addColorStop(1, '#000'); g.fillStyle = q; g.fillRect(0, 0, 256, 256); }) })); m.rotation.x = -Math.PI / 2; return m; };

/* ---- a laptop; the screen shows the real page ---- */
function laptop(img, T) {
  const g = new THREE.Group(), w = 3.24, d = 2.2, body = metal(T.dark ? 0x3a3c43 : 0xc4c7cd), lid = new THREE.Group(), sw = 3.08, sh = sw / 1.6, L = sh + .13;
  const base = new THREE.Mesh(new RoundedBoxGeometry(w, .1, d, 5, .048), body); g.add(base);
  const deck = new THREE.Mesh(new THREE.PlaneGeometry(w * .97, d * .955), new THREE.MeshStandardMaterial({ metalness: .75, roughness: .5, map: paint(1400, 940, c => { c.fillStyle = T.dark ? '#3a3c43' : '#bfc2c8'; c.fillRect(0, 0, 1400, 940); c.fillStyle = '#17181c'; const kw = 80, kh = 72, x0 = 119; c.beginPath(); c.roundRect(x0 - 14, 62, 1190, 462, 18); c.fill();
    for (let r = 0; r < 6; r++) { let x = x0; const n = 14; for (let i = 0; i < n; i++) { const wide = r === 5 && i === 4 ? 5 : 1; c.fillStyle = '#26282e'; c.beginPath(); c.roundRect(x, 74 + r * (kh + 3), (kw + 3) * wide - 5, kh - 4, 11); c.fill(); x += (kw + 3) * wide; if (x > x0 + 1160) break; } } c.fillStyle = T.dark ? '#33353b' : '#b5b8bf'; c.beginPath(); c.roundRect(430, 566, 540, 336, 22); c.fill(); }) })); deck.rotation.x = -Math.PI / 2; deck.position.y = .0508; g.add(deck);
  lid.position.set(0, .058, -d / 2 + .03); g.add(lid); const shell = new THREE.Mesh(new RoundedBoxGeometry(w, .052, L, 5, .025), body); shell.position.set(0, 0, L / 2); lid.add(shell);
  const inside = (geo, mat, y) => { const m = new THREE.Mesh(geo, mat); m.rotation.x = Math.PI / 2; m.position.set(0, y, L / 2); lid.add(m); return m; }; inside(flat(w - .03, L - .03, .06), new THREE.MeshStandardMaterial({ color: 0x050506, roughness: .3 }), -.0268);
  const pic = picture(img, 1.6), screen = inside(flat(sw, sh, .035), new THREE.MeshBasicMaterial({ map: pic.x, toneMapped: false }), -.0275), sheen = inside(flat(sw, sh, .035), new THREE.MeshBasicMaterial({ transparent: true, toneMapped: false, depthWrite: false, blending: THREE.AdditiveBlending, map: paint(256, 160, c => { const q = c.createLinearGradient(0, 0, 256, 160); q.addColorStop(.3, '#000'); q.addColorStop(.5, '#fff'); q.addColorStop(.62, '#000'); c.fillStyle = '#000'; c.fillRect(0, 0, 256, 160); c.fillStyle = q; c.fillRect(0, 0, 256, 160); }) }), -.0282);
  const sd = shadow(w * 1.7, d * 1.9, T); sd.position.y = -.056; g.add(sd);
  /* p: how open, u,v: a point of the screen from its top left corner (0..1) in world space */
  return { g, lid, screen, pic, sheen, sw, sh, open(p) { lid.rotation.x = -THREE.MathUtils.degToRad(2 + 104 * p); }, point: (u, v) => screen.localToWorld(V3((u - .5) * sw, (.5 - v) * sh, 0)), normal: () => V3(0, 0, 1).transformDirection(screen.matrixWorld) };
}
function phone(img, T) {
  const g = new THREE.Group(), w = 1.5, hh = 3.16, r = .27; const b = new THREE.ExtrudeGeometry(roundShape(w - .04, hh - .04, r - .02), { depth: .11, bevelEnabled: true, bevelThickness: .025, bevelSize: .02, bevelSegments: 5, curveSegments: 14 }); b.translate(0, 0, -.11); g.add(new THREE.Mesh(b, metal(T.dark ? 0x4b4d55 : 0x8f939b, .28)));
  const f = new THREE.Mesh(flat(w - .035, hh - .035, r - .015), new THREE.MeshStandardMaterial({ color: 0x030304, roughness: .2 })); f.position.z = .0256; const sw = w - .13, sh = hh - .13, pic = picture(img, sw / sh), screen = new THREE.Mesh(flat(sw, sh, r - .065), new THREE.MeshBasicMaterial({ map: pic.x, toneMapped: false })); screen.position.z = .027; const isl = new THREE.Mesh(flat(.4, .115, .057), new THREE.MeshBasicMaterial({ color: 0x050506, toneMapped: false })); isl.position.set(0, sh / 2 - .12, .0285); g.add(f, screen, isl);
  const back = new THREE.Mesh(flat(w - .05, hh - .05, r - .02), new THREE.MeshStandardMaterial({ color: T.dark ? 0x24262c : 0xd6d8dd, roughness: .42, metalness: .25 })); back.rotation.y = Math.PI; back.position.z = -.1365; g.add(back); return { g, screen, pic, sw, sh };
}
const corners = (w, hh) => [V3(-w / 2, -hh / 2, 0), V3(w / 2, -hh / 2, 0), V3(w / 2, hh / 2, 0), V3(-w / 2, hh / 2, 0)];

/* The lid opens while the camera comes round to the front; then it travels into the screen, to the place that matters.
   o: {img, side, cap (part of the height the caption takes), at: [u, v, size] | null, scroll: [from, to] in screen heights, t1, t2, mate: phone picture} */
export function openLaptop(st, o) {
  const { sc, cam, T } = st, m = laptop(o.img, T), ph = o.mate && phone(o.mate, T), far = Math.max(1, 3.7 / (2 * Math.tan(THREE.MathUtils.degToRad(cam.fov / 2)) * cam.aspect * 6.15));                    // the whole width fits a tall frame too
  sc.add(m.g); st.track(m.screen, corners(m.sw, m.sh)); st.track(m.g, [V3(-1.62, 0, 1.1), V3(1.62, 0, 1.1), V3(1.62, 0, -1.1), V3(-1.62, 0, -1.1)]); if (ph) { ph.g.scale.setScalar(.52); sc.add(ph.g); st.track(ph.screen, corners(ph.sw, ph.sh)); }
  return (t, len) => {
    const op = E.io(seg(t, -.1, 1.15)) * .55 + E.out5(seg(t, -.1, 1.3)) * .45, a = spring(t + .25, .62, 1), q = o.at ? E.io5(seg(t, o.t2, o.t2 + 1.15)) * .5 + E.io(seg(t, o.t2, o.t2 + 1.15)) * .5 : 0, s = o.side; m.open(op); m.g.rotation.y = s * lerp(.95, .1, a) * (1 - q) + s * .03 * Math.sin(t * .8) * (1 - q); m.g.position.y = -.12 * (1 - a);
    if (o.scroll) { const p = E.io(seg(t, o.t1, o.t1 + o.scroll[2])), v = o.scroll[0] + (o.scroll[1] - o.scroll[0]) * p; m.pic.x.offset.y = 1 - m.pic.part - v * m.pic.part; if (p > 0 && p < 1) extraSpeed = Math.max(extraSpeed, 14 * U); }
    m.sheen.material.map.offset.x = lerp(.9, -.9, seg(t, .4, 2.1)); m.sheen.material.map.wrapS = THREE.RepeatWrapping; m.sheen.material.opacity = .16 * (1 - q); if (ph) { const p = spring(t - .75, 1.1, .8); ph.g.position.set(1.42 * s * -1, .36 - 1.4 * (1 - p), 1.25); ph.g.rotation.set(-.12, s * lerp(-1.6, .26, p), 0); ph.g.visible = p > .01; }
    sc.updateMatrixWorld(true); const mid = V3(0, .9 + .34 * o.cap, -.2), hgt = lerp(3.1, 1.5 + .25 * o.cap, a), dist = (lerp(5.4, 6.15, a) + .75 * o.cap - .25 * seg(t, 1, len)) * far, eye = V3(0, hgt, dist);
    if (q > 0) { const to = m.point(o.at[0], o.at[1]), n = m.normal(), z = o.at[2] * m.sw / (2 * Math.tan(THREE.MathUtils.degToRad(cam.fov / 2)) * Math.min(cam.aspect, 1.78)), e2 = to.clone().addScaledVector(n, z * (1 - .05 * seg(t, o.t2 + 1, len + .5))); eye.lerp(e2, q); mid.lerp(to, q); }
    cam.position.copy(eye); cam.up.set(0, 1, 0); cam.lookAt(mid); if (o.split) cam.setViewOffset(W, H, -W * .235 * (1 - q), 0, W, H); st.shoot();
  };
}
/* a phone turns in from its back */
export function spinPhone(st, o) {
  const { sc, cam, T } = st, m = phone(o.img, T); sc.add(m.g); st.track(m.screen, corners(m.sw, m.sh));
  return (t, len) => {
    const a = spring(t + .1, .75, .92), q = o.at ? E.io(seg(t, o.t2, o.t2 + 1)) : 0; m.g.rotation.set(lerp(.5, .04, a) * (1 - q), o.side * (lerp(-3.3, -.36, a) + .16 * Math.sin(t * .9)) * (1 - q), o.side * lerp(.5, .07, a) * (1 - q)); m.g.position.set(0, lerp(-2.4, -.3 * o.cap, a) + .03 * Math.sin(t * 1.4), 0);
    if (o.scroll) { const p = E.io(seg(t, o.t1, o.t1 + o.scroll[2])), v = o.scroll[0] + (o.scroll[1] - o.scroll[0]) * p; m.pic.x.offset.y = 1 - m.pic.part - v * m.pic.part; if (p > 0 && p < 1) extraSpeed = Math.max(extraSpeed, 14 * U); }
    sc.updateMatrixWorld(true); const eye = V3(0, .1, (o.split ? 7 : 7.9 + 1.5 * o.cap - .35 * seg(t, 1, len)) * (P ? 1.1 : 1)), mid = V3(0, 0, 0); if (q > 0) { const to = m.screen.localToWorld(V3((o.at[0] - .5) * m.sw, (.5 - o.at[1]) * m.sh, 0)); eye.lerp(to.clone().add(V3(0, 0, 3.6)), q); mid.lerp(to, q); } cam.position.copy(eye); cam.lookAt(mid); if (o.split) cam.setViewOffset(W, H, -W * .2 * (1 - q), 0, W, H); st.shoot();
  };
}

/* ---- solid letters ---- */
let GLYPHS;
const shapesOf = d => { const p = new THREE.ShapePath(), n = d.match(/[MLHVQCZ]|-?\d+/g) || []; let i = 0, x = 0, y = 0; const v = () => +n[i++]; while (i < n.length) { const k = n[i++]; if (k === 'M') { x = v(); y = v(); p.moveTo(x, y); while (i < n.length && !/[A-Z]/.test(n[i])) { x = v(); y = v(); p.lineTo(x, y); } } else if (k === 'Z') { /* shapes close themselves */ } else while (i < n.length && !/[A-Z]/.test(n[i])) { if (k === 'L') { x = v(); y = v(); p.lineTo(x, y); } else if (k === 'H') { x = v(); p.lineTo(x, y); } else if (k === 'V') { y = v(); p.lineTo(x, y); } else if (k === 'Q') { const a = v(), b = v(); x = v(); y = v(); p.quadraticCurveTo(a, b, x, y); } else { const a = v(), b = v(), c = v(), e = v(); x = v(); y = v(); p.bezierCurveTo(a, b, c, e, x, y); } } } return p.toShapes(); };
/* o: {lines: [[{s, acc}]], font, color, accent, side} */
export async function solidText(st, o) {
  GLYPHS ||= await (await fetch('glyphs.json')).json(); const F = GLYPHS[o.font] || GLYPHS.Geist, { sc, cam, T } = st, k = 1 / F.u, root = new THREE.Group(), L = [], lh = 1.02; sc.add(root);
  const cx = document.createElement('canvas').getContext('2d'); cx.font = `700 100px ${GLYPHS[o.font] ? o.font : 'Geist'}`; const adv = (a, b) => (cx.measureText(a + b).width - cx.measureText(b).width) / 100;
  const front = c => { const k = rgb(c), dim = .2126 * k.r + .7152 * k.g + .0722 * k.b < .05; return new THREE.MeshPhysicalMaterial({ color: k, metalness: .1, roughness: dim ? .6 : .36, clearcoat: dim ? .15 : .45, clearcoatRoughness: .3 }); }, mats = { a: [front(o.accent), new THREE.MeshStandardMaterial({ color: rgb(o.accent === o.color ? o.under : T.deepA), metalness: .3, roughness: .4 })], b: [front(o.color), new THREE.MeshStandardMaterial({ color: rgb(o.under), metalness: .3, roughness: .45 })] }, geo = {}; let widest = 0;
  o.lines.forEach((words, li) => {
    let x = 0; const row = []; words.forEach((w, wi) => { [...w.s].forEach((ch, i) => { const q = F.g[ch] || F.g['?'], next = w.s[i + 1]; if (q[1]) { geo[ch] ||= (() => { const e = new THREE.ExtrudeGeometry(shapesOf(q[1]), { depth: 150 * F.u / 1000, bevelEnabled: true, bevelThickness: 13 * F.u / 1000, bevelSize: 7 * F.u / 1000, bevelSegments: 3, curveSegments: 7 }); e.scale(k, k, k); e.computeBoundingBox(); return e; })(); const m = new THREE.Mesh(geo[ch], w.acc ? mats.a : mats.b), g = new THREE.Group(), bb = geo[ch].boundingBox; m.position.set(-(bb.min.x + bb.max.x) / 2, -.36, -.075); g.add(m); g.userData = { x: x + (bb.min.x + bb.max.x) / 2, y: 0, i: L.length }; root.add(g); L.push(g); row.push(g); st.track(m, [bb.min.clone(), bb.max.clone()]); } x += (next ? adv(ch, next) : adv(ch, ' ')) - .012; }); if (wi < words.length - 1 && !words[wi + 1].glue) x += .23; });
    row.forEach(g => { g.userData.x -= x / 2; g.userData.y = ((o.lines.length - 1) / 2 - li) * lh; }); widest = Math.max(widest, x);
  });
  const tall = o.lines.length * lh, tan = Math.tan(THREE.MathUtils.degToRad(cam.fov / 2)), dist = Math.max(tall / (.62 * 2 * tan), widest / (.8 * 2 * tan * cam.aspect));
  return (t, len) => {
    L.forEach(g => { const { x, y, i } = g.userData, u = t - .02 - i * .035, p = spring(u, 1.7, .68); g.position.set(x, y - 1.35 * (1 - p), .9 * (1 - p)); g.rotation.set(-1.9 * (1 - p), .5 * (1 - p), 0); g.visible = u > 0; });
    const a = spring(t + .2, .5, 1), e = seg(t, 0, len); root.rotation.y = o.side * lerp(-.62, .2, a) + o.side * .05 * e; root.rotation.x = lerp(.34, -.07, a); cam.position.set(0, 0, dist * lerp(.8, 1.04 - .06 * e, a)); cam.lookAt(0, 0, 0); st.shoot();
  };
}
