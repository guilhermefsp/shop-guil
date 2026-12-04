/* Pitch: listens to the microphone and reports the notes you play.
 *
 *   const p = await Pitch.start({ ctx });     // pass the Backing ctx so clocks match
 *   p.onNote = ({ midi, name, pc, time }) => {} // fired once per new note (onset)
 *   p.onLevel = (rms, hz) => {}               // fired every frame, for meters
 *   p.stop()
 *
 * Detection: autocorrelation over ~46 ms windows, tuned for guitar (E2 82 Hz to ~1.3 kHz).
 * A note fires when the same pitch is held for 2 frames after either silence, a pitch change,
 * or a fresh pick attack (sudden rise in level). Works best with headphones on, so the
 * backing track doesn't leak into the mic.
 */
(function () {
  const NAMES = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B'];
  const nameOf = m => NAMES[((m % 12) + 12) % 12];

  function detect(buf, sr) {
    let rms = 0;
    for (let i = 0; i < buf.length; i++) rms += buf[i] * buf[i];
    rms = Math.sqrt(rms / buf.length);
    if (rms < 0.008) return { rms, hz: -1 };
    const minLag = Math.floor(sr / 1300), maxLag = Math.floor(sr / 75), n = buf.length - maxLag;
    const c = new Float32Array(maxLag + 2);
    for (let lag = minLag; lag <= maxLag + 1; lag++) {
      let s = 0, e1 = 0, e2 = 0;
      for (let i = 0; i < n; i++) { const a = buf[i], b = buf[i + lag]; s += a * b; e1 += a * a; e2 += b * b; }
      c[lag] = s / Math.sqrt(e1 * e2 + 1e-12);           // normalised autocorrelation
    }
    let best = -1, bestLag = -1;
    for (let lag = minLag; lag <= maxLag; lag++) if (c[lag] > best) { best = c[lag]; bestLag = lag; }
    if (best < 0.82) return { rms, hz: -1 };
    // Prefer the shortest lag that's nearly as good: avoids octave-down errors.
    for (let lag = minLag + 1; lag < bestLag; lag++) {
      if (c[lag] > c[lag - 1] && c[lag] >= c[lag + 1] && c[lag] > best * 0.94) { bestLag = lag; break; }
    }
    const a = c[bestLag - 1], b = c[bestLag], d = c[bestLag + 1];     // parabolic interpolation
    const shift = (a - d) / (2 * (a - 2 * b + d) || 1);
    return { rms, hz: sr / (bestLag + shift) };
  }

  async function start({ ctx } = {}) {
    ctx = ctx || new AudioContext();
    await ctx.resume();
    const stream = await navigator.mediaDevices.getUserMedia({
      audio: { echoCancellation: false, noiseSuppression: false, autoGainControl: false } });
    const src = ctx.createMediaStreamSource(stream);
    const an = ctx.createAnalyser(); an.fftSize = 2048;
    src.connect(an);
    const buf = new Float32Array(an.fftSize);
    const api = { onNote: null, onLevel: null, ctx };
    let cand = null, candCount = 0, current = null, lastRms = 0, raf = 0, alive = true;

    function frame() {
      if (!alive) return;
      an.getFloatTimeDomainData(buf);
      const { rms, hz } = detect(buf, ctx.sampleRate);
      if (api.onLevel) api.onLevel(rms, hz);
      const attack = rms > lastRms * 1.8 && rms > 0.02;
      lastRms = rms;
      if (hz < 0) { cand = null; candCount = 0; if (rms < 0.006) current = null; }
      else {
        const midi = Math.round(69 + 12 * Math.log2(hz / 440));
        if (attack) current = null;                       // re-picked the same note counts again
        if (midi === cand) candCount++; else { cand = midi; candCount = 1; }
        if (candCount === 2 && midi !== current) {
          current = midi;
          if (api.onNote) api.onNote({ midi, name: nameOf(midi), pc: ((midi % 12) + 12) % 12, hz, time: ctx.currentTime });
        }
      }
      raf = requestAnimationFrame(frame);
    }
    frame();
    api.stop = () => { alive = false; cancelAnimationFrame(raf); stream.getTracks().forEach(t => t.stop()); };
    return api;
  }

  window.Pitch = { start, nameOf, NAMES };
})();
