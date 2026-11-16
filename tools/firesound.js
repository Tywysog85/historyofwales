/* The sound of a wood fire for the 3D courts: a recording of a real fireplace (Fireplace by inchadney on Freesound, CC0,
   as tidied by Muges for MoodyRain), cut to a 26-second loop with its ends crossfaded (src/static/court/fire.mp3).
   It is fetched only once the sound is turned on, and plays on a loop whose loudness the court sets as the walker
   comes near a hearth or a bonfire. Until it has loaded (or if it cannot), the court's old made-up crackle stands in.

   fireLoop(AC, dest, url) -> { g (a GainNode), ready } */
export function fireLoop(AC, dest, url) {
  const g = AC.createGain(); g.gain.value = 0; g.connect(dest);
  const api = { g, ready: false };
  fetch(url).then((r) => r.arrayBuffer()).then((b) => AC.decodeAudioData(b)).then((buf) => {
    const s = AC.createBufferSource(); s.buffer = buf; s.loop = true;
    s.loopStart = .06; s.loopEnd = buf.duration - .06;   // step over the silence an MP3 encoder leaves at each end
    s.connect(g); s.start(0, .06 + Math.random() * (buf.duration - 1)); api.ready = true;
  }).catch(() => {});
  return api;
}
