'use strict';
/* Stick figures that act. One line of the brief is one action: "Ana: walks in", "Ben: says It works.", "both: cheer".
   launch.py turns each line into { who, act, way, thing, words } (FILM.acts), and this file moves the bodies.
   A pose says where the hip, the hands and the feet are; elbows and knees follow (inverse kinematics). All lengths are parts of
   the height of the body, x points forward, y points up and the ground is 0. Feet that stand do not slide: the step follows the way. */
{
  const HEAD = .1, NECK = .035, BACK = .275, ARM = .165, LEG = .245, TURN = TAU / 360;
  /* what a figure wears by "wear" in the brief, in place of its hair: a mark on the forehead, or a round prayer cap with a light edge, so that it shows on a dark head too */
  const WEAR = {
    tilak: () => svg('path', { d: 'M.015 -.09V-.05', stroke: '#FF6A00', 'stroke-width': .024, fill: 'none' }),
    cap: T => svg('path', { d: `M${-HEAD * 1.04} ${-HEAD * .42}C${-HEAD * 1.04} ${-HEAD * 1.5} ${HEAD * 1.04} ${-HEAD * 1.5} ${HEAD * 1.04} ${-HEAD * .42}Q0 ${-HEAD * .66} ${-HEAD * 1.04} ${-HEAD * .42}Z`, stroke: T.bg, 'stroke-width': .012, fill: '#0B0B0D' }),
  };
  const mixed = (a, b, p) => typeof a === 'number' ? lerp(a, b, p) : Array.isArray(a) ? a.map((v, i) => lerp(v, b[i], p)) : p < .5 ? a : b;
  const blend = (a, b, p) => { if (p >= 1) return b; const o = {}; for (const k in b) o[k] = k in a ? mixed(a[k], b[k], p) : b[k]; return o; };
  /* from a to b with two bones: [joint, end that can be reached] */
  const bones = (a, b, l, bend) => {
    let dx = b[0] - a[0], dy = b[1] - a[1], d = Math.hypot(dx, dy) || 1e-6; dx /= d; dy /= d; d = Math.min(d, 2 * l * .999);
    const r = Math.sqrt(l * l - d * d / 4) * bend; return [[a[0] + dx * d / 2 - dy * r, a[1] + dy * d / 2 + dx * r], [a[0] + dx * d, a[1] + dy * d]];
  };
  const wave = (t, f, a = 0) => Math.sin(TAU * (f * t + a)), up = v => Math.max(0, v), hop = p => 4 * p * (1 - p);

  // ---------- poses. t: seconds in the film, u: seconds since the action began, w: how far the body has walked ----------
  const stand = t => ({ hip: [0, .476 + .004 * wave(t, .3)], lean: 1, nod: 0, turn: 0, lift: 0, move: 0, hands: [-.045, -.315, .05, -.312], feet: [-.055, 0, .06, 0], toes: [0, 0], look: [.018, 0], mood: 0, open: 0, shut: 0, brow: 0 });
  /* one foot of a walk or a run: p is its place in the step, 0 to 1; hold: the part of the step on the ground; far: how far the body goes in that time */
  const foot = (p, hold, far, high, kick) => {
    if (p < hold) { const q = p / hold; return [far * (.5 - q), 0, lerp(16, 0, clamp(q * 5)) - 34 * E.in(seg(q, .62, 1))]; }
    const q = (p - hold) / (1 - hold), s = E.io(q); return [far * (s - .5) - kick * Math.sin(Math.PI * q) * (1 - q), high * Math.sin(Math.PI * Math.pow(q, .8)), lerp(-58, 18, s)];
  };
  const STEP = { walk: .7, run: 1.3, push: .4, climb: .62 };                  // the way of one whole step (left and right)
  const pace = (t, w, run) => {
    const p = w / STEP[run ? 'run' : 'walk'], a = ((p % 1) + 1) % 1, b = (a + .5) % 1, [hold, far, high, kick] = run ? [.3, .39, .27, .16] : [.6, .42, .075, .03], A = foot(a, hold, far, high, kick), B = foot(b, hold, far, high, kick), sw = Math.cos(TAU * a);
    return { ...stand(t), hip: [0, run ? .462 + .03 * Math.sin(2 * TAU * a + 1.1) : .449 - .01 * Math.cos(2 * TAU * a + .5)], lean: run ? 15 : 4, nod: run ? -9 : -2, feet: [B[0], B[1], A[0], A[1]], toes: [B[2], A[2]],
      hands: run ? [.015 + .13 * sw, -.17 + .05 * sw, .015 - .13 * sw, -.17 - .05 * sw] : [.02 + .15 * sw, -.297 + .03 * Math.abs(sw), .02 - .15 * sw, -.297 + .03 * Math.abs(sw)] };
  };
  const seat = t => ({ ...stand(t), hip: [-.05, .275], lean: 5, feet: [.13, 0, .19, 0] });
  const ACT = {
    stand, walk: (t, u, w) => pace(t, w, 0), run: (t, u, w) => pace(t, w, 1),
    cheer(t, u) {                                                            // down, up, in the air, and into the knees
      const c = 1.05, k = Math.floor(u / c), q = k < 3 ? u / c - k : 1, down = q < .26 ? Math.sin(Math.PI * q / .26) : q > .74 && q < 1 ? .75 * Math.sin(Math.PI * (q - .74) / .26) : 0, air = hop(clamp((q - .24) / .52)), arms = E.io(seg(u, .12, .34));
      return { ...stand(t), lift: .2 * air, hip: [-.015 * down, .476 - .11 * down + .008 * air], lean: 14 * down * (1 - arms) + 2, nod: -10 * air, hands: [lerp(-.12, -.17, arms), lerp(-.27, .265, arms) - .05 * down, lerp(-.04, .19, arms), lerp(-.3, .26, arms) - .05 * down], feet: [-.06, .05 * air, .065, .09 * air], toes: [-46 * air, -30 * air], mood: 1, open: .7 };
    },
    wave: (t, u) => ({ ...stand(t), nod: 4, hands: [-.045, -.315, .13 + .06 * wave(u, 1.9), .265 - .012 * Math.abs(wave(u, 1.9))], mood: 1 }),
    point: (t, u) => ({ ...stand(t), hip: [.012, .474], lean: 5, nod: 2, hands: [-.06, -.3, .325, .055 + .02 * (1 - spring(u - .1, 2.4, .5))], look: [.032, .004], mood: .4 }),
    talk: (t, u) => ({ ...stand(t), nod: 2.5 * wave(u, .9), hands: [.1 + .045 * wave(u, .62, .3), -.16 + .05 * wave(u, .93), .19 + .05 * wave(u, .74), -.075 + .07 * wave(u, 1.07, .2)], open: up(wave(u, 3.1) * .6 + wave(u, 4.7, .3) * .5), mood: .25 }),
    type: (t, u) => ({ ...seat(t), hands: [.255 + .012 * wave(u, 2.1), -.105 + .013 * up(wave(u, 5.3)), .285 + .012 * wave(u, 1.7, .4), -.105 + .013 * up(wave(u, 6.1, .4))], nod: 7 + 1.5 * wave(u, .35), look: [.026, -.012] }),
    sit: t => ({ ...seat(t), hands: [.12, -.2, .16, -.2] }),
    think: (t, u) => ({ ...stand(t), nod: -6 + 2 * wave(u, .33), hands: [.13, -.155, .1, .035], look: [.02, .02], brow: .5, mood: -.1 }),
    idea: (t, u) => ({ ...stand(t), hip: [0, .476 + .02 * (spring(u, 2.6, .4) - 1)], nod: -8, hands: [-.09, -.27, .125, .3 + .02 * (spring(u, 2.6, .4) - 1)], look: [.012, .022], open: .55, mood: 1 }),
    shrug: (t, u) => { const k = E.io(seg(u, .05, .3)) * (1 - .55 * E.io(seg(u, 1, 1.4))); return { ...stand(t), nod: 7 * k, hip: [0, .476 - .008 * k], hands: [lerp(-.045, -.225, k), lerp(-.315, -.07, k), lerp(.05, .235, k), lerp(-.312, -.07, k)], brow: .8 * k, mood: -.35 * k }; },
    push: (t, u, w) => { const p = w / STEP.push, a = ((p % 1) + 1) % 1, A = foot(a, .66, .264, .05, .02), B = foot((a + .5) % 1, .66, .264, .05, .02); return { ...stand(t), hip: [.02, .425 + .008 * wave(p, 2)], lean: 38, nod: -20, feet: [B[0] - .16, B[1], A[0] - .16, A[1]], toes: [B[2] - 8, A[2] - 8], hands: [.19, .0, .2, .05], brow: -.8, mood: -.3 }; },
    carry: t => ({ ...stand(t), lean: -4, hands: [.15, -.215, .19, -.205] }),
    hold: t => ({ ...stand(t), nod: 3, hands: [-.05, -.312, .185, -.02], look: [.03, .002], mood: .5 }),
    phone: (t, u) => ({ ...stand(t), nod: 20, hands: [-.05, -.312, .15, -.075 + .004 * wave(u, 1.4)], look: [.024, -.024] }),
    fall: (t, u) => { const p = E.in(seg(u, .12, .62)), b = u > .62 ? .035 * Math.exp(-7 * (u - .62)) * Math.abs(wave(u - .62, 2.6)) : 0; return { ...stand(t), turn: -88 * p, move: .4 * p, lift: b + .045 * p, hands: [lerp(-.045, -.16, p), lerp(-.315, .12, p), lerp(.05, .2, p), lerp(-.312, .1, p)], feet: [-.055, .05 * p, .1, .13 * p], open: .8 * seg(u, .1, .3), brow: .9, mood: -.8, shut: seg(u, .75, .85) }; },
    sleep: (t, u) => ({ ...stand(t), turn: -88, move: .5, lift: .045, hip: [0, .474], hands: [-.04, -.31, .06, -.21 + .008 * wave(t, .22)], feet: [-.03, .0, .03, .0], shut: 1, mood: .15 }),
    sad: (t, u) => ({ ...stand(t), hip: [-.012, .468], lean: 11, nod: 26, hands: [.02, -.322, .05, -.322], look: [.012, -.02], brow: 1, mood: -1 }),
    laugh: (t, u) => { const k = Math.abs(wave(u, 3.1)); return { ...stand(t), hip: [0, .47 + .008 * k], lean: -7, nod: -14 + 4 * k, hands: [.1, -.2, .125, -.17], shut: 1, open: .5 + .4 * k, mood: 1 }; },
    angry: (t, u) => ({ ...stand(t), hip: [.004 * wave(u, 8), .47], lean: 7, nod: 4 + 2 * wave(u, 5), hands: [.13, .1 + .035 * wave(u, 5), .17, .13 + .035 * wave(u, 5, .4)], brow: -1, open: .5 + .3 * wave(u, 4), mood: -1 }),
    give: (t, u) => { const k = E.io(seg(u, .05, .45)); return { ...stand(t), hip: [.02 * k, .474], lean: 1 + 7 * k, hands: [-.045, -.315, lerp(.12, .3, k), lerp(-.2, -.075, k)], look: [.03, 0], mood: .6 }; },
    meet: (t, u) => { const k = E.io(seg(u, 0, .3)); return { ...stand(t), hip: [.02 * k, .474], lean: 1 + 6 * k, hands: [-.045, -.315, lerp(.05, .3, k), lerp(-.312, -.16, k) + .035 * wave(u - .3, 1.7) * k * (1 - seg(u, 1.5, 1.9))], look: [.03, 0], mood: .8 }; },
    dance: (t, u) => { const k = wave(u, 1), q = wave(u, 2, .2); return { ...stand(t), hip: [.04 * k, .455 + .018 * q], lean: -7 * k, nod: 8 * k, hands: [-.17, .13 + .12 * k, .18, .13 - .12 * k], feet: [-.09, .035 * up(k), .1, .035 * up(-k)], toes: [-20 * up(k), -20 * up(-k)], mood: 1 }; },
    climb: (t, u, w) => { const q = pace(t, w, 0); return { ...q, hip: [.02, .45], lean: 10, feet: [q.feet[0], q.feet[1] + .5 * (q.feet[0] + .06), q.feet[2], q.feet[3] + .5 * (q.feet[2] + .06)], brow: -.3 }; },
  };
  const held = (q, p) => { if (q.thing && ['walk', 'run', 'climb', 'stand', 'sit'].includes(q.act)) p.hands = [p.hands[0], p.hands[1], .17, -.1]; return p; };
  const FAST = { walk: .8, run: 2.05, push: .3, climb: .42 };                 // heights of the body in one second

  // ---------- places: thin lines behind the figures ----------
  /* each one draws into g around the ground line y = 0 (down is positive) for a width of w heights, and gives back [the group, how fast it goes by] */
  const PLACES = {
    ground: () => [],
    street: (g, w, L) => {
      const far = svg('g'), near = svg('g'); let x = -w; for (let i = 0; x < 2 * w; i++) { const b = .34 + .3 * rand('house', i), y = .5 + .62 * rand('high', i); far.append(svg('path', { d: `M${x} 0V${-y}H${x + b}V0`, fill: L.soft, stroke: 'none' })); for (let k = 0; k < Math.floor(y / .16) - 1; k++) for (let j = 0; j < Math.floor(b / .13); j++) if (rand('lit', i, k, j) > .42) far.append(svg('rect', { x: x + .05 + j * .125, y: -y + .08 + k * .15, width: .055, height: .07, rx: .008, fill: L.bg })); x += b + .035; }
      for (let i = -3; i < w * 1.3; i++) near.append(svg('path', { d: `M${i * 1.5} 0V-1.05q0 -.07 .07 -.07h.12`, stroke: L.mid, fill: 'none' }), svg('path', { d: `M${i * 1.5 + .13} -1.105h.12`, stroke: L.a, fill: 'none' })); return [[far, .25], [near, 1]];
    },
    nature: (g, w, L) => {
      const far = svg('g'), near = svg('g'); let d = `M${-w} 0`; for (let x = -w, i = 0; x < 2 * w; i++) { const b = 1 + .9 * rand('hill', i), y = .32 + .42 * rand('hh', i); d += `C${x + b * .3} ${-y} ${x + b * .7} ${-y} ${x + b} 0`; x += b * .82; d += `L${x} 0`; } far.append(svg('path', { d, fill: L.soft, stroke: 'none' }));
      for (let i = -3; i < w * 1.6; i++) { const x = i * 1.25 + .5 * rand('tree', i), y = .62 + .3 * rand('ty', i); near.append(svg('path', { d: `M${x} 0V${-y}`, stroke: L.mid, fill: 'none' }), svg('circle', { cx: x, cy: -y - .1, r: .17 + .06 * rand('tr', i), fill: L.soft, stroke: L.mid })); } return [[far, .2], [near, 1]];
    },
    room: (g, w, L) => { const a = svg('g', { fill: 'none', stroke: L.mid }); a.append(svg('path', { d: `M${-w * .43} -.62h.52v-.5h-.52zM${-w * .43 + .26} -.62v-.5M${-w * .43} -.87h.52`, fill: L.soft }), svg('path', { d: `M${w * .33} 0v-1.02h.46v1.02`, fill: L.soft }), svg('circle', { cx: w * .33 + .39, cy: -.5, r: .018, fill: L.mid }), svg('path', { d: `M${L.n > 1 ? -.16 : -w * .2} -.98h.3v-.22h-.3z` })); return [[a, 0]]; },
    night: (g, w, L) => { const sky = svg('g'), far = PLACES.nature(g, w, L)[0]; for (let i = 0; i < 46; i++) sky.append(svg('circle', { cx: (rand('sx', i) - .5) * w, cy: -.7 - 1.1 * rand('sy', i), r: .006 + .008 * rand('sr', i), fill: L.dim })); sky.append(svg('circle', { cx: w * .3, cy: -1.36, r: .15, fill: L.a })); return [[sky, 0], far]; },
  };

  K.stick = (s, c) => {
    const acts = FILM.acts[c.i], T = c.T, cap = topline(c, s.say), names = [...new Set(acts.map(q => q.who).filter(q => q !== '*'))], n = names.length, B = Math.min(H * (P ? .3 : cap ? .5 : .56), W * (P ? .74 : .5) / Math.max(1, n * .62)), GY = H * (P ? .64 : cap ? .86 : .84), wide = W / B;
    const at = c.cue(acts.map(q => q.say), i => c.lead + .35 + i * 1.55), Q = acts.map((q, i) => ({ ...q, t: Math.max(0, at(i)), i }));
    if (n > 1) for (const q of Q) if (FAST[q.act] && !q.way && q.who !== '*') q.way = Q.find(z => z.who === q.who) === q ? 'in' : 'out';      // beside others nobody walks on the spot
    const L = { bg: T.bg, ink: T.ink, a: T.a, mid: T.faint, soft: T.line, dim: T.dim, n }, thick = .037, slope = s.set === 'hill' ? 13 : 0;
    const root = svg('svg', { width: W, height: H, viewBox: `0 0 ${W} ${H}`, style: 'position:absolute;left:0;top:0;overflow:visible', 'stroke-linecap': 'round', 'stroke-linejoin': 'round' }), world = svg('g', { transform: `translate(${W / 2} ${GY}) rotate(${-slope}) scale(${B})`, 'stroke-width': thick * .5 }); root.append(world); c.cam.append(root);
    const back = (PLACES[s.set === 'hill' ? 'ground' : s.set] || PLACES.ground)(world, wide, L); back.forEach(q => world.append(q[0]));
    const line = svg('path', { d: `M${-wide * 1.2} ${thick * .72}H${wide * 1.2}`, stroke: L.mid, fill: 'none' }); world.append(line);
    const steps = Q.some(q => q.act === 'climb') && svg('path', { fill: L.soft, stroke: L.mid }); if (steps) { line.setAttribute('opacity', 0); world.append(steps); }
    /* ---- the bodies ---- */
    const near = Q.some(q => q.act === 'meet') ? .69 : Q.some(q => q.act === 'give') ? .84 : 1.05;      // hands must reach each other
    const F = names.map((name, k) => {
      const g = svg('g', { 'stroke-width': thick }), ink = T.ink, dull = `color-mix(in srgb, ${T.ink} 62%, ${T.bg})`, limb = (col, w = thick) => svg('path', { fill: 'none', stroke: col, 'stroke-width': w }), el = { legB: limb(dull), armB: limb(dull), back: limb(ink, thick * 1.12), legA: limb(ink), head: svg('circle', { r: HEAD, fill: ink }), face: svg('g'), armA: limb(ink) };
      const eyes = [0, 1].map(() => svg('ellipse', { fill: T.bg })), brows = [0, 1].map(() => svg('path', { stroke: T.bg, 'stroke-width': .011, fill: 'none' })), mouth = svg('path', { stroke: T.bg, 'stroke-width': .012, fill: T.bg }); const own_ = [null, svg('path', { d: `M-.045 ${-HEAD * .86}q-.012 -.05 -.05 -.062M.004 ${-HEAD * .97}q0 -.05 -.03 -.078M.052 ${-HEAD * .84}q.012 -.045 -.006 -.082`, stroke: ink, 'stroke-width': .02, fill: 'none' }), svg('path', { d: `M${-HEAD * 1.03} ${-HEAD * .3}A${HEAD * 1.06} ${HEAD * 1.06} 0 0 1 ${HEAD * 1.03} ${-HEAD * .3}L${HEAD * 1.75} ${-HEAD * .22}`, stroke: T.a, 'stroke-width': .02, fill: T.a })][k], worn = WEAR[FILM.brief.wear?.[name]]?.(T), sign = worn || own_; if (sign) el.sign = sign;
      el.face.append(...eyes, ...brows, mouth); g.append(el.legB, el.armB, el.back, el.legA, el.head, el.face, ...(sign ? [sign] : []), el.armA); world.append(g);
      const own = Q.filter(q => q.who === name || q.who === '*'), slot = n === 1 ? 0 : (k - (n - 1) / 2) * Math.min(near, wide * .84 / n), face = k ? -1 : 1;
      return { name, g, el, eyes, brows, mouth, own, slot, face };
    });
    const off = wide / 2 + .15;
    for (const f of F) {
      f.own.forEach((q, i) => { if (q.way !== 'in') return; if (!i && !q.early) { q.early = 1; q.t = Math.max(0, q.t - 1.1); } const there = q.t + (off + f.face * f.slot) / FAST[q.act], next = f.own[i + 1]; if (next && next.t < there) next.t = there; });
      f.late = f.own[0]?.way === 'in' ? f.own[0].t : -1;
    }
    for (const q of Q) if (q.act === 'give') { const f = F.find(f => f.own.includes(q)), to = F.filter(z => z !== f).sort((a, z) => Math.abs(a.slot - f?.slot) - Math.abs(z.slot - f?.slot))[0], i = to ? to.own.findIndex(z => z.t > q.t + .4) : 0; q.to = to; if (to) to.own.splice(i < 0 ? to.own.length : i, 0, { act: 'hold', t: q.t + .4 }); }
    /* how far a figure is from its place, and how far it has walked, at the time t */
    const where = (f, t) => {
      let x = f.slot, w = 0, dir = f.face, gone = 0;
      for (let i = 0; i < f.own.length; i++) {
        const q = f.own[i], end = f.own[i + 1]?.t ?? 1e9, v = FAST[q.act]; if (t < q.t && !(q.way === 'in')) break;
        if (!v) continue;
        if (q.way === 'in') { const way = off + f.face * f.slot, from = f.slot - f.face * way, need = way / v, t0 = q.t; if (t < t0) return { x: from, w: 0, dir, hide: 1 }; const u = Math.min(t - t0, need), y = u >= need ? way : u * v; x = from + f.face * y; w = y; if (t - t0 < need) return { x, w, dir, still: 0 }; if (t < end) return { x: f.slot, w, dir, still: 1 }; }
        else if (q.way === 'out') { const u = Math.max(0, Math.min(t, end) - q.t); w += u * v; dir = n > 1 ? -f.face : f.face; x += dir * u * v; gone = 1; }
        else w += Math.max(0, Math.min(t, end) - q.t) * v;                     // on the spot: the place goes by
      }
      return { x, w, dir, gone };
    };
    const scroll = t => n === 1 || Q.some(q => q.who === '*' && FAST[q.act]) ? Q.filter(q => FAST[q.act] && !q.way).reduce((a, q) => a + Math.max(0, Math.min(t, F[0].own[F[0].own.indexOf(q) + 1]?.t ?? 1e9) - q.t) * FAST[q.act], 0) : 0;
    const poseAt = (f, q, t, pos) => { if (!q || t < q.t && q.way !== 'in') return stand(t); if (pos.still && FAST[q.act]) return held(q, stand(t)); return held(q, (ACT[q.act] || stand)(t, Math.max(0, t - q.t), pos.w)); };
    /* ---- what they hold, say and think ---- */
    const extra = Q.map(q => {
      const o = {}, S = B * ({ push: .56, carry: .27, idea: .25, phone: .13 }[q.act] || .19);
      if (q.thing) { o.thing = h('div', { style: { left: 0, top: 0, width: S, height: S, color: T.a } }, icon(q.thing, S, 2.1)); o.S = S; }
      else if (q.act === 'push') { o.ball = svg('g', { 'stroke-width': thick * .8 }, svg('circle', { r: .33, fill: L.soft, stroke: T.a }), svg('path', { d: 'M-.17 -.12q.09 -.1 .2 -.06M.02 .16q.1 .02 .15 -.07', stroke: T.a, fill: 'none' })); world.append(o.ball); }
      if (o.thing) c.cam.append(o.thing);
      if (q.words) { const e = h('div', { style: { left: 0, top: 0, width: 'max-content', maxWidth: W * (P ? .62 : n > 1 ? .36 : .42), background: T.a, color: T.onA, borderRadius: `calc(${B * .055}px*var(--rb))`, padding: `${B * .045}px ${B * .07}px`, fontSize: B * (q.words.length > 34 ? .068 : .082), fontWeight: 620, letterSpacing: '-.02em', lineHeight: 1.22, textAlign: 'left' } }, h('div', { text: q.words, 'data-t': 1 })); o.tail = svg('path', { fill: T.a, stroke: 'none' }); world.append(o.tail); c.cam.append(e); o.say = e; const r = e.getBoundingClientRect(); o.w = r.width; o.h = r.height; }
      if (q.act === 'think' || q.act === 'sleep') { o.dots = [0, 1, 2].map(i => q.act === 'think' ? svg('circle', { r: .018 + .011 * i, fill: T.a, stroke: 'none' }) : svg('path', { d: 'M-.03 -.03H.03L-.03 .03H.03', stroke: T.a, fill: 'none', 'stroke-width': .014 })); world.append(...o.dots); }
      if (q.act === 'type' || q.act === 'sit') { o.desk = svg('g', { 'stroke-width': thick * .8, stroke: L.mid, fill: 'none' }, svg('path', { d: 'M-.17 0V-.24M.07 0V-.24M-.19 -.245H.09M-.19 -.245V-.58' + (q.act === 'type' ? 'M.2 -.39H.72M.27 -.39V0M.65 -.39V0' : '') })); if (q.act === 'type') o.desk.append(svg('path', { d: 'M.29 -.408H.46L.53 -.6', stroke: T.a })); world.insertBefore(o.desk, F.find(f => f.name === q.who || q.who === '*')?.g || null); }
      return o;
    });
    const poseOf = (f, t) => { const pos = where(f, t); let i = -1; f.own.forEach((q, k) => { if (t >= q.t || q.way === 'in' && !k) i = k; }); const q = f.own[i], b = poseAt(f, q, t, pos), prev = i > 0 && t - q.t < .3 ? poseAt(f, f.own[i - 1], t, where(f, q.t - .001)) : i === 0 && q.way !== 'in' && t - q.t < .3 ? stand(t) : null; return { pos, q, pose: prev ? blend(prev, b, E.io(seg(t, q.t, q.t + .3))) : b }; };
    const sounds = Q.flatMap(q => q.words ? [[q.t, 'pop', -14]] : ({ cheer: [[q.t + .2, 'whoosh2', -20], [q.t + .82, 'thud', -18]], fall: [[q.t + .6, 'thud', -9]], idea: [[q.t, 'chime', -13]], meet: [[q.t + .3, 'click2', -12]], push: [[q.t, 'whoosh_long', -26]] })[q.act] || (FAST[q.act] ? [...Array(q.way === 'in' ? Math.min(9, Math.ceil(2 * off / STEP[q.act]) - 1) : 5)].map((_, i) => [q.t + (i + .3) * STEP[q.act] / 2 / FAST[q.act], 'tick2', -27, { rate: .8 + .1 * (i % 2) }]) : [[q.t, 'click2', -24]]));
    const talkEnd = q => q.words ? q.t + readTime(countWords(q.words)) + .6 : q.t + (q.act === 'cheer' ? 2.2 : q.way === 'in' ? 1.9 : 1.5), end = Math.max(...Q.map(talkEnd), cap ? readTime(cap.n) + .6 : 0);
    return {
      need: end, words: (cap ? cap.n : 0) + Q.reduce((a, q) => a + (q.words ? countWords(q.words) : 0), 0), energy: 1.5, cues: sounds, settle: () => Math.min(end - .1, Q.at(-1).t + (Q.at(-1).words ? 1 : .7)),
      draw(t, T0) {
        cap?.play(t); aim(c.cam, camera(t, [[-1, { z: 1.03 }]], T0, { drift: .035 })); const sx = scroll(t); back.forEach(([g, k]) => g.setAttribute('transform', `translate(${f2(-sx * k)} 0)`));
        if (steps) { const k = .16; let d = '', x0 = -Math.ceil(wide / k) * k - (sx % k); for (let x = x0, i = 0; x < wide; x += k, i++) d += `${i ? 'L' : 'M'}${f2(x)} ${f2(-(x - (((x + sx) % k) + k) % k) * .5 + .03)}h${k}`; steps.setAttribute('d', d + `V${wide}H${x0}Z`); }
        const tops = {};
        for (const f of F) {
          const { pos, pose: p } = poseOf(f, t), g = f.g, on = pos.hide || t < f.late ? 0 : 1; g.setAttribute('visibility', on ? 'visible' : 'hidden'); if (!on) { tops[f.name] = null; continue; }
          const rot = p.turn, a = p.lean * TURN, hip = p.hip, sh = [hip[0] + Math.sin(a) * BACK, hip[1] + Math.cos(a) * BACK], ha = a * .55 + p.nod * TURN, hd = [sh[0] + Math.sin(ha) * (NECK + HEAD), sh[1] + Math.cos(ha) * (NECK + HEAD)], y = v => f2(-v);
          const X = pos.x + pos.dir * p.move; g.setAttribute('transform', `translate(${f2(X)} ${f2(-p.lift)}) scale(${pos.dir} 1) rotate(${f2(rot)})`);
          const leg = (e, i) => { const [kn, an] = bones(hip, [p.feet[2 * i], p.feet[2 * i + 1]], LEG, 1), r = p.toes[i] * TURN; e.setAttribute('d', `M${f2(hip[0])} ${y(hip[1])}L${f2(kn[0])} ${y(kn[1])}L${f2(an[0])} ${y(an[1])}l${f2(.052 * Math.cos(r))} ${f2(-.052 * Math.sin(r))}`); };
          const arm = (e, i) => { const [el, ha_] = bones(sh, [sh[0] + p.hands[2 * i], sh[1] + p.hands[2 * i + 1]], ARM, -1); e.setAttribute('d', `M${f2(sh[0])} ${y(sh[1] - .012)}L${f2(el[0])} ${y(el[1])}L${f2(ha_[0])} ${y(ha_[1])}`); return ha_; };
          leg(f.el.legB, 0); leg(f.el.legA, 1); arm(f.el.armB, 0); const hand = arm(f.el.armA, 1); f.el.back.setAttribute('d', `M${f2(hip[0])} ${y(hip[1])}L${f2(sh[0])} ${y(sh[1])}L${f2(hd[0])} ${y(hd[1])}`); f.el.head.setAttribute('cx', f2(hd[0])); f.el.head.setAttribute('cy', y(hd[1]));
          const blink = Math.max(p.shut, (t + rand('blink', f.name) * 3) % 3.1 < .12 ? 1 : 0), lk = p.look; f.el.face.setAttribute('transform', `translate(${f2(hd[0])} ${y(hd[1])}) rotate(${f2(ha / TURN)}) translate(${f2(lk[0] + .012)} ${f2(-lk[1])})`);
          f.el.sign?.setAttribute('transform', `translate(${f2(hd[0])} ${y(hd[1])}) rotate(${f2(ha / TURN)})`);
          f.eyes.forEach((e, i) => { e.setAttribute('cx', i ? .043 : -.014); e.setAttribute('cy', -.012); e.setAttribute('rx', .0115); e.setAttribute('ry', f2(Math.max(.0028, .02 * (1 - blink)))); });
          f.brows.forEach((e, i) => { const x = i ? .043 : -.014, k = p.brow, inner = i ? -1 : 1; e.setAttribute('opacity', Math.abs(k) > .15 ? 1 : 0); e.setAttribute('d', `M${f2(x - .018)} ${f2(-.052 + (inner < 0 ? -.012 : .012) * k)}L${f2(x + .018)} ${f2(-.052 + (inner < 0 ? .012 : -.012) * k)}`); });
          const m = p.mood, o = p.open, mw = .026; f.mouth.setAttribute('d', o > .08 ? `M${f2(.014 - mw)} .038Q.014 ${f2(.038 + .012 * m + .045 * o)} ${f2(.014 + mw)} .038Q.014 ${f2(.038 + .012 * m - .006)} ${f2(.014 - mw)} .038Z` : `M${f2(.014 - mw)} .042Q.014 ${f2(.042 + .024 * m)} ${f2(.014 + mw)} .042`); f.mouth.setAttribute('fill', o > .08 ? L.bg : 'none');
          const co = Math.cos(rot * TURN), si = Math.sin(rot * TURN), raw = q => [X + pos.dir * (q[0] * co + q[1] * si), q[0] * si - q[1] * co - p.lift], out = q => { const [x, y0] = raw(q).map(v => v * B), r = -slope * TURN; return [W / 2 + x * Math.cos(r) - y0 * Math.sin(r), GY + x * Math.sin(r) + y0 * Math.cos(r)]; };
          tops[f.name] = { hand: out(hand), head: out(hd), dir: pos.dir, x: pos.x, lift: p.lift, raw: raw(hd) };
        }
        Q.forEach((q, i) => {
          const o = extra[i], own = F.filter(f => q.who === '*' || f.name === q.who), f = own[0], b = f && tops[f.name], next = f?.own[f.own.indexOf(q) + 1], over = next?.t ?? 1e9, keep = q.act === 'hold' || q.act === 'carry' || q.act === 'phone', on = seg(t, q.t, q.t + .12) * (keep && next && FAST[next.act] ? 1 - seg(t, (f.own[f.own.indexOf(next) + 1]?.t ?? 1e9), 1e9) : 1 - seg(t, over - .05, over + .1)), pop = spring(t - q.t, 2.3, .55);
          if (!b || t < q.t) { o.thing && set(o.thing, { o: 0 }); o.say && set(o.say, { o: 0 }); o.tail?.setAttribute('d', ''); o.dots?.forEach(e => e.setAttribute('opacity', 0)); o.desk?.setAttribute('opacity', f?.own[0] === q && b ? 1 : 0); o.ball?.setAttribute('visibility', 'hidden'); return; }
          if (o.thing) { let [x, y] = b.hand, S = o.S, r = 0; if (q.act === 'idea') { x = b.head[0]; y = b.head[1] - B * .31; } else if (q.act === 'push') { x += b.dir * S * .42; y = b.hand[1] - S * .06; } else if (q.act === 'carry') { x += b.dir * S * .1; y -= S * .3; } else if (q.act === 'give') { const to = q.to && tops[q.to.name]?.hand, k = E.io(seg(t, q.t + .5, q.t + .95)); if (to) { x = lerp(x, to[0], k); y = lerp(y, to[1], k) - B * .1 * hop(k); } y -= S * .3; } else { x += b.dir * S * .12; y -= S * .34; r = 6 * wave(t, .6); } set(o.thing, { x: x - S / 2, y: y - S / 2, s: q.act === 'push' ? 1 : pop, r, o: on }); }
          if (o.ball) { const gone = next?.act === 'fall' ? 2.4 * Math.max(0, t - over) ** 2 : 0; o.ball.setAttribute('visibility', 'visible'); o.ball.setAttribute('transform', `translate(${f2(b.x + b.dir * (.62 - gone))} -.31) rotate(${f2((where(f, Math.min(t, over)).w - gone) / .33 / TURN * b.dir)})`); }      // who falls lets go: the rock rolls back
          if (o.say) { const [hx, hy] = b.head, x = clamp(hx + b.dir * B * .1 - o.w / 2, W * .05, W * .95 - o.w), y = Math.max(H * .035, hy - B * .225 - o.h); set(o.say, { x, y: y + 14 * U * (1 - pop), s: .7 + .3 * pop, o: on }); const r = slope * TURN, back_ = (px, py) => { const dx = (px - W / 2) / B, dy = (py - GY) / B; return [dx * Math.cos(r) - dy * Math.sin(r), dx * Math.sin(r) + dy * Math.cos(r)]; }, a1 = back_(clamp(hx - B * .02, x + 30 * U, x + o.w - 50 * U), y + o.h - 3 * U), a2 = back_(clamp(hx + B * .06, x + 60 * U, x + o.w - 24 * U), y + o.h - 3 * U), a3 = back_(hx + b.dir * B * .02, hy - B * .15); o.tail.setAttribute('d', on > .5 && t > q.t + .06 ? `M${a1.map(f2)}L${a3.map(f2)}L${a2.map(f2)}Z` : ''); }
          o.dots?.forEach((e, k) => { const z = q.act === 'sleep', u = z ? ((t - q.t) * .45 + k / 3) % 1 : seg(t, q.t + .15 + k * .22, q.t + .3 + k * .22); e.setAttribute('opacity', f2(z ? Math.sin(Math.PI * u) * on : u * on)); e.setAttribute('transform', z ? `translate(${f2(b.raw[0] + b.dir * (-.02 + .1 * u))} ${f2(b.raw[1] - .13 - .22 * u)}) scale(${f2(.8 + .9 * u)})` : `translate(${f2(b.raw[0] + b.dir * (.09 + .055 * k))} ${f2(b.raw[1] - .13 - .055 * k)})`); });
          if (o.desk) { o.desk.setAttribute('opacity', f2(f.own[0] === q ? on || 1 : on)); o.desk.setAttribute('transform', `translate(${f2(b.x)} 0) scale(${b.dir} 1)`); }
        });
      },
    };
  };
}
