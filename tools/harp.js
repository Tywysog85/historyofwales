/* Harp music in the halls of the 3D courts and Llys Rhosyr (Ifan: "make the music better").
   Built the way the old Welsh harp music was: the oldest written Welsh harp music, in Robert ap Huw's book (about 1613,
   copying music much older), stands on "measures", set patterns of two chords taking turns, written as 1s and 0s.
   Here the two chords are G and F; each bar takes its chord from a measure, the left hand plays the root and fifth low
   down, and the right hand plays a tune that moves by step and leaps to the notes of the chord, broken into the
   rippling figures a harper uses, now and then a run or a trill. Every note is a plucked string (Karplus and Strong)
   with a warm, gut-like tone, its shape baked once per pitch and kept; the sound then goes through a made-up hall
   (a convolution reverb), and it all fades in and out as you come near the harper.

   harp(AC, dest) -> { tick(dt, vol) }   vol 0..1, call every frame */
const MEASURES = ["11110000", "11001100", "10101100", "11011101", "11101110", "10111011", "11100011"];
// notes as semitones from G3 (196 Hz); the two chords, and the scale of G with F natural (the old Welsh tuning)
const SCALE = [-12, -10, -8, -7, -5, -3, -2, 0, 2, 4, 5, 7, 9, 10, 12, 14, 16, 17, 19];
const CHORD = { 1: [0, 4, 7], 0: [-2, 2, 5] };   // G B D, and F A C

export function harp(AC, dest) {
  const sr = AC.sampleRate, cache = new Map();
  const out = AC.createGain(); out.gain.value = 0;
  // the hall: a reverb from a decaying, darkening noise
  const verb = AC.createConvolver(), len = Math.floor(sr * 2.4), ir = AC.createBuffer(2, len, sr);
  for (let c = 0; c < 2; c++) { const d = ir.getChannelData(c); let lp = 0; for (let i = 0; i < len; i++) { const t = i / sr; lp += ((Math.random() * 2 - 1) - lp) * (.5 - .4 * Math.min(1, t / 2)); d[i] = lp * Math.exp(-t * 2.6) * .5; } }
  verb.buffer = ir;
  const dry = AC.createGain(), wet = AC.createGain(); dry.gain.value = .8; wet.gain.value = .32;
  out.connect(dry); out.connect(verb); verb.connect(wet); dry.connect(dest); wet.connect(dest);
  const tone = AC.createBiquadFilter(); tone.type = "lowpass"; tone.frequency.value = 3800; tone.connect(out);

  function string(semi) {   // one plucked string, baked once
    if (cache.has(semi)) return cache.get(semi);
    const f = 196 * Math.pow(2, semi / 12), n = Math.max(2, Math.round(sr / f)), dur = Math.min(3.2, 1.1 + 260 / f), L = Math.ceil(sr * dur);
    const b = AC.createBuffer(1, L, sr), d = b.getChannelData(0), ring = new Float32Array(n);
    // pluck a third of the way along, with a soft fingertip: smoothed noise less a delayed copy of itself
    let s = 0; const raw = new Float32Array(n); for (let i = 0; i < n; i++) { s += ((Math.random() * 2 - 1) - s) * .55; raw[i] = s; }
    const pp = Math.max(1, Math.round(n / 3)); for (let i = 0; i < n; i++) ring[i] = raw[i] - raw[(i + pp) % n] * .6;
    const loss = Math.pow(.5, 1 / (f * (dur * .42)));   // the note dies away over about its length
    let p = 0;
    for (let i = 0; i < L; i++) { const cur = ring[p]; d[i] = cur; const nx = ring[(p + 1) % n]; ring[p] = (cur * .5 + nx * .5) * loss * .999; p = (p + 1) % n; }
    let pk = 0; for (let i = 0; i < L; i++) pk = Math.max(pk, Math.abs(d[i])); for (let i = 0; i < L; i++) d[i] /= pk || 1;
    for (let i = 0; i < 64 && i < L; i++) d[L - 1 - i] *= i / 64;
    cache.set(semi, b); return b;
  }
  function note(semi, at, v) {
    const s = AC.createBufferSource(); s.buffer = string(semi);
    const g = AC.createGain(); g.gain.value = v; const pan = AC.createStereoPanner ? AC.createStereoPanner() : null;
    if (pan) { pan.pan.value = Math.max(-.6, Math.min(.6, semi / 30)); s.connect(g); g.connect(pan); pan.connect(tone); } else { s.connect(g); g.connect(tone); }
    s.start(at);
  }

  // the composer: one bar at a time, a little ahead of the clock
  const BEAT = .62;
  let measure = MEASURES[0], bar = 0, mel = 7, next = 0, bars = 0;
  const near = (target, from) => { let best = target; for (const o of [-12, 0, 12]) if (Math.abs(target + o - from) < Math.abs(best - from)) best = target + o; return best; };
  function scaleStep(m, d) { let i = SCALE.indexOf(m); if (i < 0) i = SCALE.findIndex((x) => x > m); return SCALE[Math.max(0, Math.min(SCALE.length - 1, i + d))]; }
  function playBar(t0) {
    if (bar >= measure.length) { measure = MEASURES[(Math.random() * MEASURES.length) | 0]; bar = 0; }
    const ch = CHORD[measure[bar]], last = bar === measure.length - 1; bar++; bars++;
    const swing = () => (Math.random() - .5) * .025;
    // left hand: the root low, and its fifth or octave
    note(ch[0] - 12, t0, .5); note(ch[0] - 5, t0 + BEAT * 2 + swing(), .3);
    // right hand: four beats; on 1 and 3 a chord tone near the tune, between them steps, broken chords or a run
    let t = t0;
    for (let beat = 0; beat < 4; beat++) {
      if (beat % 2 === 0) { mel = near(ch[(Math.random() * 3) | 0] + 12, mel); if (mel > 19) mel -= 12; if (mel < 5) mel += 12; }
      else mel = scaleStep(mel, Math.random() < .5 ? -1 : 1);
      const kind = Math.random();
      if (last && beat === 3) { note(ch[0] + 12, t + swing(), .5); note(ch[0] + 7, t + .02, .25); }
      else if (kind < .45) note(mel, t + swing(), beat === 0 ? .55 : .42);
      else if (kind < .75) { note(mel, t + swing(), .45); note(scaleStep(mel, -1), t + BEAT / 2 + swing(), .3); }
      else if (kind < .92) { for (let k = 0; k < 3; k++) note(near(ch[k] + 12, mel), t + k * BEAT / 3 + swing(), .32 + (k === 0 ? .1 : 0)); }
      else { let m = mel; for (let k = 0; k < 4; k++) { note(m, t + k * BEAT / 4, .3); m = scaleStep(m, k % 2 ? 1 : -1); } }   // a little trill
      t += BEAT * (1 + (beat === 3 && last ? .25 : 0));
    }
    return t;
  }
  return {
    tick(dt, vol) {
      const now = AC.currentTime;
      out.gain.setTargetAtTime(vol * .55, now, .4);
      if (vol <= .01) { next = 0; return; }
      if (!next || next < now) next = now + .1;
      while (next < now + .5) next = playBar(next);
    },
  };
}
