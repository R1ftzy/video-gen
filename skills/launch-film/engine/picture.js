'use strict';
/* Pictures with depth. The camera moves past near things faster than past far things; snow, rain, sparks and mist lie between them.
   One WebGL canvas serves every picture of the film; each scene keeps its own flat copy. */
const PIX = (() => {
  let gl, cv, prog = {}, buf; const tex = new Map();
  const VS = `#version 300 es
in vec2 a; out vec2 uv; void main(){ uv = vec2(a.x, 1. - a.y); gl_Position = vec4(a * 2. - 1., 0., 1.); }`;
  /* walk from near to far along the line of sight; the first surface that is met is what the eye sees. Behind a rim there is no picture: the ground beside it is used */
  const FS = `#version 300 es
precision highp float; in vec2 uv; out vec4 o; uniform sampler2D pic, dep, cut; uniform vec2 cover, shift, mid; uniform float zoom, dolly, focus, time, fog, even, glow, shade, lift, ink, old, only; uniform vec3 tint;
vec2 at(vec2 q, float d){ return mid + ((q - .5) * cover - shift * (d - focus)) / (zoom * (1. + dolly * (d - focus))); }
float hash(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
float noise(vec2 p){ vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f); return mix(mix(hash(i), hash(i + vec2(1, 0)), f.x), mix(hash(i + vec2(0, 1)), hash(i + 1.), f.x), f.y); }
float fbm(vec2 p){ return .5 * noise(p) + .3 * noise(p * 2.1 + 7.) + .2 * noise(p * 4.3 + 19.); }
float grey(vec3 c){ return dot(c, vec3(.3, .59, .11)); }
void main(){
  vec2 p = at(uv, 1.), q = p, side = p; float d = 1., z = texture(dep, p).r, z0 = z, d0 = 1., low = 2.; bool hit = z >= .999;
  for (int i = 1; i <= 14 && !hit; i++) { q = p; z0 = z; d0 = d; d = 1. - float(i) / 14.; p = at(uv, d); z = texture(dep, p).r; if (z < low) { low = z; side = p; } if (z >= d) { if (z - d < .15 || i == 14) { float a = max(d0 - z0, 0.), b = max(z - d, 0.); p = mix(q, p, a / max(a + b, 1e-4)); hit = true; } } }
  if (z - d > .15) p = side;
  vec3 c = texture(pic, p).rgb; float far = even > 0. ? .6 : 1. - texture(dep, p).r;                          // even: the figure moves, but its depth is that of the first moment
  vec3 soft = textureLod(pic, p, 5.5).rgb; c = 1. - (1. - c) * (1. - max(soft - .5, 0.) * glow);
  if (fog > 0.) { float m = fog * smoothstep(.35, 1., far) * (.35 + .9 * fbm(p * vec2(3., 5.) + vec2(time * .05, 0.))) + fog * .5 * smoothstep(.55, 1.05, uv.y) * fbm(uv * vec2(2.5, 7.) - vec2(time * .07, 0.)); c = mix(c, tint, clamp(m, 0., .85)); }
  if (ink < 2.) { // drawn by hand: what is darker than the ground around it is a pencil line, from left to right; then the colour runs over the paper like water
    float g = grey(texture(pic, p).rgb) + .08, e = 0.; for (float i = 1.5; i < 5.; i += 1.) e = max(e, 1. - smoothstep(.5, .95, g / (grey(textureLod(pic, p, i).rgb) + .08)));
    float at = uv.x * .72 + uv.y * .1 + .18 * fbm(uv * vec2(6., 4.)), wet = smoothstep(at, at + .16, ink * 1.05 - .94);
    vec3 paper = vec3(.95, .93, .89) - .05 * noise(uv * vec2(960., 540.)) - .03 * fbm(uv * 9.), line = mix(paper, vec3(.2, .18, .22), e * smoothstep(at, at + .03, ink * 1.1) * (.75 + .5 * noise(uv * vec2(700., 420.)))); c = mix(line, c * (1. - .3 * wet * (1. - wet)), wet); }
  if (old > 0.) { // old film, 12 pictures each second: brown and cream, grain, scratches, dust
    float f = floor(time * 12.), l = hash(vec2(f, 3.)); vec3 s = mix(vec3(.12, .09, .06), vec3(.97, .89, .74), smoothstep(.03, .9, grey(c) * (1. + .12 * l))) + (hash(floor(uv * vec2(960., 540.)) + f) - .5) * .1;
    for (float i = 0.; i < 3.; i += 1.) s += .25 * step(.5, hash(vec2(floor(time * 2.5), i))) * smoothstep(.0011, 0., abs(uv.x - hash(vec2(floor(time * (.7 + i * .4)), i + 9.)) - .003 * noise(vec2(uv.y * 5., f * .3)))) * noise(vec2(uv.y * 12., f + i));
    vec2 w = uv * vec2(8., 4.5), k = floor(w); if (hash(k + f * 1.7) > .955) s -= .55 * smoothstep(.045, .02, length((fract(w) - .2 - .6 * vec2(hash(k + f), hash(k - f))) * vec2(1., .4 + 1.6 * l)) + .02 * noise(uv * 160.)); c = mix(c, s, old); }
  vec2 v = (uv - .5) * vec2(1.02, .96); c *= 1. - .42 * smoothstep(.38, .86, length(v)); c = (c - .5) * 1.04 + .5 + lift; c *= 1. - shade * smoothstep(.45, 1., uv.y);
  float m = only > 0. ? smoothstep(.2, .8, texture(cut, p).r) : 1.; o = vec4(clamp(c, 0., 1.) * m, m); }`;                                   // only: nothing but what stands in front
  const VP = `#version 300 es
in vec4 a; in vec4 b; in vec4 col; out vec2 k; out vec4 c; out vec3 w; void main(){ k = a.zw; c = col; w = vec3(a.x, a.y, b.x); gl_Position = vec4(a.x * 2. - 1., 1. - a.y * 2., 0., 1.); w.z = b.x; }`;
  const FP = `#version 300 es
precision highp float; in vec2 k; in vec4 c; in vec3 w; out vec4 o; uniform sampler2D dep; uniform vec2 cover, mid; uniform float zoom, soft, add; uniform int shape;
void main(){ float r = length(k), a = shape == 1 ? (1. - abs(k.x)) * smoothstep(1., .2, abs(k.y)) : shape == 2 ? smoothstep(1., .82, length(vec2(k.x * 1.9, k.y))) : shape == 3 ? exp(-5.5 * r * r) + .55 * exp(-60. * r * r) : smoothstep(1., soft, r);
  float z = texture(dep, mid + (w.xy - .5) * cover / zoom).r; a *= c.a * (1. - smoothstep(w.z, w.z + .07, z)); o = vec4(c.rgb * a, a * (1. - add)); }`;
  const build = (v, f) => { const p = gl.createProgram(); for (const [k, s] of [[gl.VERTEX_SHADER, v], [gl.FRAGMENT_SHADER, f]]) { const q = gl.createShader(k); gl.shaderSource(q, s); gl.compileShader(q); if (!gl.getShaderParameter(q, gl.COMPILE_STATUS)) throw Error('picture shader: ' + gl.getShaderInfoLog(q)); gl.attachShader(p, q); } gl.linkProgram(p); const u = new Proxy({}, { get: (m, n) => m[n] ??= gl.getUniformLocation(p, n) }); return { p, u }; };
  const start = () => { if (gl) return; cv = document.createElement('canvas'); cv.width = W; cv.height = H; gl = cv.getContext('webgl2', { antialias: false, preserveDrawingBuffer: true }); if (!gl) throw Error('pictures need WebGL 2'); prog.pic = build(VS, FS); prog.air = build(VP, FP); buf = gl.createBuffer(); gl.pixelStorei(gl.UNPACK_COLORSPACE_CONVERSION_WEBGL, gl.NONE); };
  const upload = (b, mip) => { const t = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, t); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, b); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR); if (mip) gl.generateMipmap(gl.TEXTURE_2D); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, mip ? gl.LINEAR_MIPMAP_LINEAR : gl.LINEAR); return t; };
  const bitmap = src => fetch(src).then(r => r.blob()).then(createImageBitmap);
  return {
    /* a texture that stays: a picture or its depth */
    load(src, mip) { start(); if (!tex.has(src)) { const q = { t: null }; q.p = bitmap(src).then(b => { q.t = upload(b, mip); if (!mip) { const s = document.createElement('canvas'); s.width = s.height = 64; const g = s.getContext('2d'); g.drawImage(b, 0, 0, 64, 64); const px = g.getImageData(0, 0, 64, 64).data; q.near = (x, y) => px[4 * (64 * Math.min(63, Math.floor(y * 64)) + Math.min(63, Math.floor(x * 64)))] / 255; } if (mip) { const s = document.createElement('canvas'); s.width = s.height = 8; const g = s.getContext('2d'); g.drawImage(b, 0, 0, 8, 8); const px = g.getImageData(0, 0, 8, 3).data; q.sky = [0, 1, 2].map(i => { let v = 0; for (let k = i; k < px.length; k += 4) v += px[k]; return v / (px.length / 4) / 255; }); s.width = s.height = 32; g.drawImage(b, 0, 0, 32, 32); q.small = g.getImageData(0, 0, 32, 32).data; } b.close(); }); tex.set(src, q); } return tex.get(src); },
    /* a texture for one frame of a moving picture */
    frame(src) { start(); return bitmap(src).then(b => { const t = upload(b, true); b.close(); return t; }); },
    draw(g, o, parts) {
      const q = prog.pic; gl.viewport(0, 0, W, H); gl.disable(gl.BLEND); gl.useProgram(q.p); gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, o.pic); gl.activeTexture(gl.TEXTURE1); gl.bindTexture(gl.TEXTURE_2D, o.dep); gl.uniform1i(q.u.pic, 0); gl.uniform1i(q.u.dep, 1); gl.uniform1i(q.u.cut, 2); if (o.only) { gl.activeTexture(gl.TEXTURE2); gl.bindTexture(gl.TEXTURE_2D, o.cut); }
      gl.uniform2f(q.u.cover, ...o.cover); gl.uniform2f(q.u.shift, ...o.shift); gl.uniform2f(q.u.mid, ...o.mid); gl.uniform3f(q.u.tint, ...o.tint); for (const k of ['zoom', 'dolly', 'focus', 'time', 'fog', 'even', 'glow', 'shade', 'lift', 'ink', 'old', 'only']) gl.uniform1f(q.u[k], o[k] || 0);
      gl.bindBuffer(gl.ARRAY_BUFFER, buf); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([0, 0, 1, 0, 0, 1, 1, 1]), gl.STREAM_DRAW); for (let i = 0; i < 4; i++) gl.disableVertexAttribArray(i); const a = gl.getAttribLocation(q.p, 'a'); gl.enableVertexAttribArray(a); gl.vertexAttribPointer(a, 2, gl.FLOAT, false, 0, 0); gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
      for (const s of parts || []) {                                      // quads: x y, corner, depth, colour
        const r = prog.air; gl.useProgram(r.p); gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA); gl.uniform1i(r.u.dep, 1); gl.uniform2f(r.u.cover, ...o.cover); gl.uniform2f(r.u.mid, ...o.mid); gl.uniform1f(r.u.zoom, o.zoom); gl.uniform1f(r.u.soft, s.soft ?? .1); gl.uniform1f(r.u.add, s.add || 0); gl.uniform1i(r.u.shape, s.shape || 0);
        gl.bufferData(gl.ARRAY_BUFFER, s.v, gl.STREAM_DRAW); [['a', 0], ['b', 16], ['col', 32]].forEach(([n, off]) => { const k = gl.getAttribLocation(r.p, n); if (k >= 0) { gl.enableVertexAttribArray(k); gl.vertexAttribPointer(k, 4, gl.FLOAT, false, 48, off); } }); gl.drawArrays(gl.TRIANGLES, 0, s.v.length / 12);
      }
      g.drawImage(cv, 0, 0);
    },
    drop(t) { gl.deleteTexture(t); },
  };
})();

/* what floats in the air. f(i, t) gives one piece: x y (0..1, y down), z depth, size (of the height), turn, long, alpha, colour */
const AIR = (() => {
  const mod = (v, m = 1) => ((v % m) + m) % m, R = (k, i, n) => rand(k, i, n), warm = [1, .72, .34];
  const near = (k, i) => .12 + .95 * R(k, i, 'z') ** 1.5;
  return {
    snow: { n: 420, soft: .1, f: (k, i, t) => { const z = near(k, i), v = .035 + .14 * z; return { x: mod(R(k, i, 1) + .02 * Math.sin(t * .8 + i) + t * .012, 1.1) - .05, y: mod(R(k, i, 2) + t * v, 1.15) - .07, z, s: .0016 + .0075 * z ** 3, a: z > .95 ? .4 : .85, c: [1, 1, 1] }; } },
    rain: { n: 520, shape: 1, lift: -.05, f: (k, i, t) => { const z = near(k, i), v = 1.3 + 1.3 * z; return { x: mod(R(k, i, 1) - t * .16 * v, 1.2) - .1, y: mod(R(k, i, 2) + t * v, 1.3) - .15, z, s: .0011 + .0012 * z, long: 14 + 20 * z, turn: .12, a: .16 + .3 * z, c: [.82, .9, 1] }; } },
    dust: { n: 150, shape: 3, add: .8, f: (k, i, t) => { const z = near(k, i); return { x: mod(R(k, i, 1) + t * .006 * (R(k, i, 3) - .3) + .02 * Math.sin(t * .3 + i), 1.1) - .05, y: mod(R(k, i, 2) - t * .008 + .015 * Math.sin(t * .4 + i * 2), 1.1) - .05, z, s: .004 + .011 * z * z, a: .32 * (.55 + .45 * Math.sin(t * .9 + i * 3)), c: [1, .93, .78] }; } },
    embers: { n: 170, shape: 3, add: .9, f: (k, i, t) => { const z = near(k, i), v = .06 + .13 * z, y = mod(R(k, i, 2) - t * v, 1.2); return { x: R(k, i, 1) + .035 * Math.sin(t * 1.1 + i) + .05 * (1.1 - y), y: y - .1, z, s: .003 + .011 * z * z, a: (.45 + .4 * Math.sin(t * 7 + i * 5)) * clamp(y * 1.4), c: [1, .45 + .2 * R(k, i, 4), .14] }; } },
    fireflies: { n: 46, shape: 3, add: .85, f: (k, i, t) => { const z = near(k, i), w = .05 * wobble(t, k + i, .09); return { x: R(k, i, 1) + w, y: .3 + .65 * R(k, i, 2) + .05 * wobble(t, k + i + 'y', .11), z, s: .008 + .02 * z, a: .95 * Math.max(0, Math.sin(t * (1.1 + R(k, i, 5)) + i * 2)) ** 2, c: [.88, 1, .42] }; } },
    leaves: { n: 60, shape: 2, soft: .8, f: (k, i, t) => { const z = near(k, i), v = .06 + .1 * z; return { x: mod(R(k, i, 1) + t * .05 + .05 * Math.sin(t * .9 + i), 1.2) - .1, y: mod(R(k, i, 2) + t * v, 1.2) - .1, z, s: .006 + .016 * z * z, turn: t * (.8 + R(k, i, 3)) + i, flat: .35 + .65 * Math.abs(Math.sin(t * 1.3 + i)), a: .92, c: [[.86, .42, .12], [.93, .63, .16], [.7, .26, .12]][i % 3] }; } },
    petals: { n: 70, shape: 2, soft: .8, f: (k, i, t) => { const q = AIR.leaves.f(k, i, t); return { ...q, s: q.s * .8, c: [[1, .78, .86], [1, .88, .92], [.97, .68, .78]][i % 3] }; } },
    bubbles: { n: 60, soft: .7, f: (k, i, t) => { const z = near(k, i); return { x: R(k, i, 1) + .012 * Math.sin(t * 1.4 + i), y: 1.1 - mod(R(k, i, 2) + t * (.05 + .09 * z), 1.2), z, s: .003 + .009 * z * z, a: .3, c: [.85, .97, 1] }; } },
    stars: { n: 90, shape: 3, add: 1, f: (k, i, t) => ({ x: R(k, i, 1), y: .55 * R(k, i, 2), z: .05, s: .0035 + .006 * R(k, i, 3) ** 3, a: .8 * Math.max(0, Math.sin(t * (.7 + R(k, i, 5)) + i * 7)) ** 3, c: [1, .97, .9] }) },
    fog: { n: 0, fog: .75 }, oldfilm: { n: 0, old: 1 }, none: { n: 0 },
  };
})();
/* the weather that the words of a picture name */
const AIR_WORDS = [['oldfilm', /\b(old film|newsreel|silent film)/i], ['rain', /\b(rain(?!bow|coat)|storm|monsoon|downpour)/i], ['snow', /\b(snow|blizzard|winter|arctic|ice field|glacier)/i], ['embers', /\b(fire(?!fl|fight|m[ae]n)|forge|furnace|campfire|burn|lava|volcano|sparks?\b|rocket launch|lifts? off|liftoff)/i], ['fireflies', /\b(firefl|meadow at night|forest at night|jungle at night|garden at night)/i], ['petals', /\b(blossom|petal|spring garden)/i], ['leaves', /\b(autumn|fall leaves|falling leaves)/i], ['bubbles', /\b(underwater|under the sea|deep sea|coral|ocean floor|submarine)/i], ['fog', /\b(fog|mist|haze|smoke|swamp|harbour at dawn|harbor at dawn)/i], ['stars', /\b(night sky|starry|stars|galaxy|milky way|space|orbit|planet)/i], ['dust', /\b(library|attic|workshop|study|old room|desert|archive|museum|sunbeam|sunlight|lamp|candle|desk|kitchen|dusk|golden)/i]];

function quads(A, key, t, o) {
  const v = new Float32Array(A.n * 72), ar = W / H; let n = 0;
  for (let i = 0; i < A.n; i++) {
    const q = A.f(key, i, t); if (q.a <= .01) continue; const x0 = q.x + (o.shift[0] * (q.z - o.focus)) / o.cover[0], y0 = q.y + (o.shift[1] * (q.z - o.focus)) / o.cover[1], c = Math.cos(q.turn || 0), s = Math.sin(q.turn || 0), w = q.s * (q.flat || 1), l = q.s * (q.long || 1);
    for (const [a, b] of [[-1, -1], [1, -1], [-1, 1], [-1, 1], [1, -1], [1, 1]]) { const X = a * w, Y = b * l; v.set([x0 + (X * c - Y * s) / ar, y0 + X * s + Y * c, a, b, q.z, 0, 0, 0, ...q.c, q.a * o.dry], n); n += 12; }
  }
  return { ...A, v: v.subarray(0, n) };
}

/* camera moves: x y is where the camera stands (-1..1), z how close it is, d how much the near things grow */
const MOVES = {
  push: p => ({ x: .25 - .5 * p, y: .1 - .2 * p, z: 1.05 + .13 * p, d: .05 + .16 * p }), pull: p => ({ x: -.2 + .4 * p, y: 0, z: 1.19 - .13 * p, d: .2 - .17 * p }),
  left: p => ({ x: 1 - 2 * p, y: .1, z: 1.08, d: .05 }), right: p => ({ x: 2 * p - 1, y: -.1, z: 1.08, d: .05 }), up: p => ({ x: .1, y: 1 - 2 * p, z: 1.1, d: .06 }), down: p => ({ x: -.1, y: 2 * p - 1, z: 1.1, d: .06 }),
  orbit: p => ({ x: -Math.cos(Math.PI * p), y: .55 * Math.sin(Math.PI * p), z: 1.07 + .05 * p, d: .06 }), still: p => ({ x: .16 * p, y: .1 * p, z: 1.05 + .02 * p, d: .03 }), draw: p => ({ x: 0, y: 0, z: 1.03 + .07 * p, d: .02 + .06 * p }),
};

/* in a tall film the captions stand low, so the words of the scene go up; a soft shade behind them */
const topShade = () => h('div', { style: { position: 'absolute', left: -20, top: -20, width: W + 40, height: H * .46, background: 'linear-gradient(rgba(0,0,0,.28), rgba(0,0,0,.4) 52%, transparent)' } });
/* words that stand on a picture: white, with a light tint of the accent */
const onPicture = e => { e.style.color = '#fff'; e.style.setProperty('--a', css([.87, Math.max(.1, Math.min(.17, TONES.C)), TONES.H])); e.style.setProperty('--a2', TONES.two ? css([.87, Math.max(.1, Math.min(.17, TONES.two[1])), TONES.two[2]]) : 'var(--a)'); e.style.setProperty('--onA', '#14110c'); };
/* the same, for one picture: as much soft shade behind the words as white letters need there (contrast 4.5), and a marked word in a colour that the picture does not have. dim(y): how much the frame is already darkened at that height */
function shadeFor(e, q, cover, dim) {
  const r = e.getBoundingClientRect(), v = h('div', { style: { position: 'absolute', left: r.left - r.width * .35, top: r.top - r.height * .9, width: r.width * 1.7, height: r.height * 2.8 } }), cell = (x, size, k) => clamp(Math.floor(32 * ((x / size - .5) * cover[k] + .5)), 0, 31); e.before(v); onPicture(e);
  q.p.then(() => {
    const cells = []; for (let y = cell(r.top, H, 1); y <= cell(r.bottom, H, 1); y++) for (let x = cell(r.left, W, 0); x <= cell(r.right, W, 0); x++) cells.push([0, 1, 2].map(i => q.small[4 * (32 * y + x) + i] / 255));
    const light = cells.map(p => .2126 * lin(p[0]) + .7152 * lin(p[1]) + .0722 * lin(p[2])).sort((a, b) => a - b)[Math.floor(cells.length * .8)] * dim((r.top + r.bottom) / 2 / H) ** 2.2, a = clamp(1 - (.17 / Math.max(.17, light)) ** (1 / 2.2), 0, .7), k = x => `rgba(8,10,16,${f2(a * x)})`;
    v.style.background = `radial-gradient(closest-side, ${k(1)}, ${k(.96)} 40%, ${k(.62)} 64%, ${k(.2)} 85%, transparent)`;
    const [, C, Hb] = rgb2lch([0, 1, 2].map(i => cells.reduce((s, p) => s + p[i], 0) / cells.length)), away = x => Math.abs((x - Hb + 540) % 360 - 180); if (C > .035 && away(TONES.H) < 60) { e.style.setProperty('--a', css([.9, .15, away(95) > 60 ? 95 : 205])); e.style.setProperty('--a2', 'var(--a)'); }
  }); return v;
}
/* large words between the ground and what stands in front of it. They look for a height where they are partly covered, but can still be read */
function standBehind(str, c, q, cover) {
  const b = text(str, { letters: true }), cv = h('canvas', { width: W, height: H, style: { position: 'absolute', left: 0, top: 0, width: W, height: H } }); c.wrap.append(b.el, cv); b.el.style.position = 'absolute'; onPicture(b.el); b.em = fit(b.el, base() * (countWords(str) < 3 ? .42 : .28), W * .94, H * .5); const r = b.el.getBoundingClientRect();
  const L = b.words.flatMap(w => w.letters || []), n = L.length, X0 = r.left + r.width / 2, Y0 = r.top + r.height / 2, cells = L.map(l => { const q = l.getBoundingClientRect(); return [(q.left + q.width / 2 - X0) / W, (q.top + q.height / 2 - Y0) / H, q.width / W, q.height / H * .6]; });      /* where each letter is, from the middle of the words */
  const under = (x, y) => { const gx = ((x - .5) * cover[0] + .5) * 32, gy = ((y - .5) * cover[1] + .5) * 18; return gx < 0 || gy < 0 || gx >= 32 || gy >= 18 ? 0 : +q.grid[Math.floor(gy)][Math.floor(gx)] / 9; }, hidden = (x, y, [cx, cy, w, k]) => { let v = 0; for (const a of [-.35, 0, .35]) for (const e of [-.4, 0, .4]) v += under(x + cx + a * w, y + cy + e * k); return v / 9; };
  const free = Math.max(0, .47 - r.width / W / 2); let best = [99, .5, .4]; for (let y = r.height / H / 2 + .04; y < .7; y += .02) for (let x = .5 - free; x <= .5 + free + 1e-6; x += Math.max(.01, free / 6)) { const v = cells.map(q => hidden(x, y, q)), all = v.reduce((a, q) => a + q, 0) / Math.max(1, v.length), k = 3 * Math.max(0, Math.max(...v) - .5) + Math.abs(all - .16) + .22 * Math.abs(y - .36) + .3 * Math.abs(x - .5); if (k < best[0]) best = [k, x, y]; } place(b, W * best[1], H * best[2]);
  return { g: cv.getContext('2d'), play(t, o) { const z = .3 - o.focus; b.el.style.transform = `translate(${f2(o.shift[0] * z / cover[0] * W)}px,${f2(o.shift[1] * z / cover[1] * H)}px) scale(${f2(1 + (o.zoom - 1) * .5)})`; b.words.forEach(w => set(w.i, { o: seg(t, .1, .2) })); L.forEach((l, i) => { const p = spring(t - .12 - .5 * i / Math.max(1, n), 1.5, .8); set(l, { y: .9 * b.em * (1 - p), o: seg(t - .12 - .5 * i / Math.max(1, n), 0, .12) }); }); } };
}
/* ---- one drawn or found picture that fills the frame ---- */
K.picture = (s, c) => {
  const Q = FILM.pictures[c.i]; if (Q.length > 1) return prints(s, c, Q);
  const q = Q[0], cv = h('canvas', { width: W, height: H, style: { position: 'absolute', left: 0, top: 0, width: W, height: H } }), g = cv.getContext('2d', { alpha: false }), move = c.fresh('move', ['push', 'orbit', 'pull', 'right', 'up', 'left'], s.move), airs = s.air ? [].concat(s.air) : AIR_WORDS.filter(([, r]) => r.test(typeof s.picture === 'string' ? s.picture : '')).slice(0, 1).map(a => a[0]), A = airs.map(n => AIR[n]).filter(Boolean);
  c.wrap.prepend(cv); const r = q.frames ? q.frames.w / q.frames.h : q.w / q.h, ar = W / H, cover = r > ar ? [ar / r, 1] : [1, r / ar], pic = q.frames ? null : PIX.load(q.src, true), dep = PIX.load(q.depth), seen = new Map(), start = q.frames ? null : pic;
  const film = q.frames, frame = k => { if (!seen.has(k)) { if (seen.size > 6) { const [o, p] = seen.entries().next().value; seen.delete(o); p.then(PIX.drop); } seen.set(k, PIX.frame(`${film.dir}/${String(k + 1).padStart(5, '0')}.jpg`)); } return seen.get(k); };
  const b = s.say ? caption(s.say, c, { cls: 'big' }) : null, mid = s.place === 'center', up = P && !!c.vo && !!b && !mid, low = !!b && !mid && !up; if (up) c.wrap.append(topShade()); if (b) { c.wrap.append(b.el); b.el.style.position = 'absolute'; b.el.style.textShadow = `0 0 ${5 * U}px rgba(0,0,0,.3), 0 ${2 * U}px ${40 * U}px rgba(0,0,0,.45)`; b.place(base() * (mid ? .14 : .1), W * .8, H * .5); place(b, W / 2, mid ? H * .47 : H * (up ? .24 : P ? .74 : .8), .5, .5); b.time(c.lead + (c.vo ? 0 : .3)); }
  const veil = b ? shadeFor(b.el, PIX.load(q.src, true), cover, y => 1 - (low ? .74 : .28) * (k => k * k * (3 - 2 * k))(clamp((y - .45) / .55))) : null;
  const word = s.behind && q.mask ? standBehind(s.behind, c, q, cover) : null, cut = word && PIX.load(q.mask);
  const tag = s.name ? nametag(s, c) : null, from = q.credit ? h('div', { text: q.credit, style: { position: 'absolute', right: W * .02, bottom: H * .018, fontSize: 19 * U, fontWeight: 500, color: '#fff', opacity: .5, letterSpacing: '-.01em', textShadow: '0 0 6px rgba(0,0,0,.6)' } }) : null; if (from) c.wrap.append(from);
  const spot = s.spot && s.spot.length > 1 ? s.spot : null, tS = spot ? (c.vo?.marks?.length ? c.v0 + c.vo.marks[0] : c.lead + 1.5) : 0, near = spot ? clamp(q.w * cover[0] / 1100, 1.5, 2.3) : 1;
  const ring = spot ? svg('path', { d: 'M62 6C30 1 5 20 5 50 5 80 25 96 52 95 80 94 96 76 95 48 94 22 76 4 44 8', pathLength: 1, fill: 'none', stroke: css([.87, Math.max(.1, Math.min(.17, TONES.C)), TONES.H]), 'stroke-width': 4.5, 'stroke-linecap': 'round' }) : null, pen = spot ? h('div', { style: { position: 'absolute', left: 0, top: 0, width: 150 * U, height: 150 * U } }, svg('svg', { viewBox: '0 0 100 100', style: 'width:100%;height:100%;overflow:visible' }, ring), spot[2] ? h('div', { 'data-t': 1, text: spot[2], style: { position: 'absolute', left: 178 * U, top: 48 * U, whiteSpace: 'nowrap', fontSize: 42 * U, fontWeight: 600, letterSpacing: '-.02em', color: '#fff', textShadow: `0 0 ${18 * U}px rgba(0,0,0,.7)` } }) : null) : null; if (pen) c.wrap.append(pen);
  const end = Math.max(b ? b.done + .5 : 0, spot ? tS + 1.8 : 0), reach = .021;
  return { need: Math.max(c.vo ? c.v0 + c.vo.dur : 0, c.vo ? 1.6 : 3.4, end), words: b ? countWords(s.say) : 0, energy: .7, heavy: true, subs: !b, notes: [], cues: [s.name && [.45, 'whoosh3', -30], spot && [tS + .1, 'chime', -26]].filter(Boolean), settle: T => T * .6, draw(t, T) {
    const k = clamp((t + STILL + .25) / (T + .5)), m = MOVES[move](lerp(k, E.io(k), .5)), far = clamp(T / 5, .6, 1.25), o = { pic: null, dep: dep.t, cover, shift: [m.x * reach * far * cover[0], m.y * reach * .8 * far * cover[1]], focus: .4, zoom: 1 + (m.z - 1) * lerp(.8, 1, far - .25), dolly: m.d * far, time: t, ink: move === 'draw' ? 2 * seg(t, 0, clamp(T * .6, 1.6, 3.8)) : 2, dry: 1, old: A.some(a => a.old) ? 1 : 0, fog: A.reduce((v, a) => Math.max(v, a.fog || 0), 0), lift: A.reduce((v, a) => v + (a.lift || 0), 0), glow: .5 + .12 * wobble(t, c.key, .4), shade: low ? .74 : b ? .28 : .5, tint: [.8, .84, .9] }; o.dry = clamp(o.ink * 2 - 3); o.fog *= o.dry;
    { // the camera also travels over the picture: to a spot, or along a picture that is taller or wider than the frame
      const go = spot ? E.io(seg(t, Math.min(tS - 1.6, T * .12), Math.max(tS + .5, T * .5))) : 0; if (spot) { o.zoom *= Math.exp(Math.log(near) * go) * (1 + .03 * k); o.shift = o.shift.map(v => v * (1 - .7 * go)); }
      const room = [0, 1].map(j => .5 - (.5 * cover[j] + Math.abs(o.shift[j]) * .6) / (o.zoom * (1 - o.dolly * .4))).map(v => Math.max(0, v)), run = (j, dir) => { const far = Math.min(room[j] * .9, .055 * (T + .5) * cover[j]); return dir * far * (2 * k - 1); };
      o.mid = spot ? [0, 1].map(j => .5 + clamp((spot[j] - .5) * go, -room[j], room[j])) : [move === 'right' ? .5 + run(0, 1) : move === 'left' ? .5 + run(0, -1) : .5, move === 'down' ? .5 + run(1, 1) : move === 'up' ? .5 + run(1, -1) : .5];
    }
    if (o.old) o.mid = o.mid.map((v, j) => v + .0022 * (rand(c.key, j, Math.floor(t * 12)) - .5));
    aim(c.cam, { x: W / 2, y: H / 2, z: 1 }); b?.play(t); if (veil) veil.style.opacity = f2(seg(t, 0, .5)); tag?.(t, T);
    if (pen) { const z = (dep.near?.(spot[0], spot[1]) ?? .3) - o.focus, at = [0, 1].map(j => .5 + ((spot[j] - o.mid[j]) * o.zoom * (1 + o.dolly * z) + o.shift[j] * z) / cover[j]), p = E.io(seg(t, tS, tS + .75)); ring.style.strokeDasharray = '1 1'; ring.style.strokeDashoffset = f2(1 - p); set(pen, { x: at[0] * W - 75 * U, y: at[1] * H - 75 * U, o: p > .004 ? 1 : 0 }); if (pen.children[1]) pen.children[1].style.opacity = f2(seg(t, tS + .4, tS + .8)); }
    word?.play(t, o); const go = p => { o.pic = p; o.dep = dep.t; if (start?.sky) o.tint = start.sky.map(v => lerp(v, 1, .25)); PIX.draw(g, o, A.filter(a => a.n).map(a => quads(a, c.key, t + 20, o))); if (word) { word.g.clearRect(0, 0, W, H); PIX.draw(word.g, { ...o, only: 1, cut: cut.t }); } };
    if (film) { const i = clamp(Math.floor((t + STILL) / T * film.n), 0, film.n - 1); o.shift = [0, 0]; o.dolly = 0; o.even = 1; return Promise.all([dep.p, frame(i), cut?.p]).then(x => go(x[1])); }
    if (pic.t && dep.t && (!cut || cut.t)) return go(pic.t); return Promise.all([pic.p, dep.p, cut?.p]).then(() => go(pic.t));
  } };
};

/* ---- several pictures: photo prints that land on the table one after the other, then spread so that all are seen ---- */
function prints(s, c, Q) {
  const n = Q.length, big = P ? .5 : .62, B = 20 * U, items = Q.map((q, i) => {
    const r = clamp(q.w / q.h, .5, 1.6), hh = Math.min(H * big, W * (P ? .8 : .6) / r), w = hh * r, e = h('div', { style: { left: 0, top: 0, width: w + 2 * B, height: hh + 2 * B + (q.label ? 74 * U : 0), background: '#fbf9f4', borderRadius: 5 * U, boxShadow: `0 ${3 * U}px ${8 * U}px rgba(0,0,0,.2), 0 ${26 * U}px ${60 * U}px ${-8 * U}px rgba(0,0,0,.45)` } }, h('img', { src: q.src, style: { position: 'absolute', left: B, top: B, width: w, height: hh, objectFit: 'cover', borderRadius: 2 * U } }), q.label ? h('div', { 'data-t': 1, text: q.label, style: { position: 'absolute', left: B, right: B, bottom: 16 * U, textAlign: 'center', fontFamily: 'Hand', fontSize: 64 * U, lineHeight: 1, fontWeight: 600, letterSpacing: '-.02em', color: '#26221c', whiteSpace: 'nowrap' } }) : null);
    c.cam.append(e); const lb = q.label && e.lastChild; if (lb && lb.scrollWidth > lb.clientWidth) lb.style.fontSize = Math.max(38 * U, 63 * U * lb.clientWidth / lb.scrollWidth) + 'px'; return { e, w: w + 2 * B, h: hh + 2 * B + (q.label ? 74 * U : 0), rot: (rand(c.key, i, 'r') - .5) * 13, dx: (rand(c.key, i, 'x') - .5) * W * .1, dy: (rand(c.key, i, 'y') - .5) * H * .05 };
  }), cols = P ? Math.min(2, n) : Math.ceil(n / 2), rows = Math.ceil(n / cols), few = !P && n <= 4, wide = Math.max(...items.map(q => q.w)), side = W * .94 / wide / (1 + 1.1 * (n - 1)), free = few && side >= .62, k = free ? Math.min(1, side) : few ? Math.min(.86, W * .94 / wide / (1 + .52 * (n - 1))) : Math.min(1, W * .92 / cols / wide * 1.06, H * .9 / rows / Math.max(...items.map(q => q.h)) * (Q.some(q => q.label) ? .96 : 1.06)), cap = s.say ? topline(c, s.say) : null, at = c.cue(s.picture.map(x => String(x).replace(/^search:/, '')), j => c.lead + .1 + j * Math.max(c.beat, .62)), last = at(n - 1) + .7, spread = Math.max(last, c.vo ? c.v0 + c.vo.dur - .9 : 0);
  return { need: spread + 1.5, words: s.say ? countWords(s.say) : 0, energy: 1.1, notes: [], subs: !s.say, settle: T => T - .3, cues: items.flatMap((q, i) => [[at(i) - .06, 'whoosh3', -27], [at(i) + .16, 'thud', -21]]).concat([[spread, 'whoosh', -23]]), draw(t, T) {
    aim(c.cam, camera(t, [[-1, { z: 1.06 }], [spread, { z: 1 }]], T, { drift: .03 })); cap?.play(t); const f = E.io5(seg(t, spread, spread + .8)), top = cap ? H * .06 : 0;
    items.forEach((q, i) => {
      const p = spring(t - at(i), 1.35, .8), under = clamp(items.slice(i + 1).reduce((a, _, j) => a + seg(t, at(i + 1 + j), at(i + 1 + j) + .3), 0), 0, 3), row = Math.floor(i / cols), inRow = Math.min(cols, n - row * cols), mid = i - (n - 1) / 2, gx = few ? W / 2 + mid * wide * k * (free ? 1.1 : .56) : W / 2 + ((i % cols) - (inRow - 1) / 2) * W * .92 / cols, gy = few ? H / 2 + top + Math.abs(mid) * H * .035 : H / 2 + top + (row - (rows - 1) / 2) * H * .9 / rows, tilt = few ? mid * (free ? 2.5 : 7) : q.rot * .45;
      const x = lerp(W / 2 + q.dx, gx, f), y = lerp(H / 2 + top + q.dy, gy, f), z = lerp(1, k, f) * (1 + .5 * (1 - p)); set(q.e, { x: x - q.w / 2, y: y - q.h / 2 - H * .28 * (1 - p), s: z, r: lerp(q.rot, tilt, f) + 16 * (1 - p) * (i % 2 ? 1 : -1), o: seg(t, at(i) - .02, at(i) + .09) }); q.e.style.filter = under * (1 - f) > .01 ? `brightness(${f2(1 - .13 * under * (1 - f))})` : '';
    });
  } };
}
