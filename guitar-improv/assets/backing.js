/* Backing: an in-browser groove (drums, bass, chord stabs) built with Web Audio.
 * No files to download, so every lesson can jam immediately.
 *
 *   const b = Backing.create({ bpm: 80, groove: 'am7' });
 *   b.onBar = (barIndex, startTime) => {};   // called just before each bar is scheduled
 *   b.start(); b.stop(); b.setBpm(90);
 *   b.playNote(midi, when, dur)               // pluck a lead note (used for "calls")
 *   b.ctx, b.now(), b.barLength()
 *
 * Grooves are one- or multi-bar chord loops; add more to GROOVES as lessons need them.
 */
(function () {
  const mtof = m => 440 * Math.pow(2, (m - 69) / 12);

  // Each bar: chord tones (MIDI) for the stabs, bass line as [beatInBar, midi, beats].
  const GROOVES = {
    am7: { name: 'A minor 7 vamp', bars: [
      { chord: [57, 60, 64, 67], bass: [[0, 45, 1.4], [1.5, 45, .4], [2, 52, .9], [3, 55, .4], [3.5, 52, .4]] },
    ]},
    'am7-dm7': { name: 'Am7 – Dm7', bars: [
      { chord: [57, 60, 64, 67], bass: [[0, 45, 1.4], [1.5, 45, .4], [2, 52, .9], [3, 55, .9]] },
      { chord: [57, 60, 62, 65], bass: [[0, 50, 1.4], [1.5, 50, .4], [2, 57, .9], [3, 48, .9]] },
    ]},
  };

  function create(opts = {}) {
    const ctx = new (window.AudioContext || window.webkitAudioContext)();
    const master = ctx.createGain(); master.gain.value = 0.8; master.connect(ctx.destination);
    const noise = (() => {               // shared white-noise buffer for hats/snare
      const b = ctx.createBuffer(1, ctx.sampleRate, ctx.sampleRate), d = b.getChannelData(0);
      for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1;
      return b;
    })();

    let bpm = opts.bpm || 80, groove = GROOVES[opts.groove || 'am7'];
    let running = false, nextBarTime = 0, bar = 0, timer = null;
    const api = { ctx, onBar: null, bar: () => bar };

    const beat = () => 60 / bpm;
    api.barLength = () => 4 * beat();
    api.now = () => ctx.currentTime;
    api.setBpm = v => { bpm = v; };
    api.setGroove = k => { groove = GROOVES[k]; };
    api.volume = v => { master.gain.value = v; };

    function kick(t) {
      const o = ctx.createOscillator(), g = ctx.createGain();
      o.frequency.setValueAtTime(140, t); o.frequency.exponentialRampToValueAtTime(45, t + .12);
      g.gain.setValueAtTime(.9, t); g.gain.exponentialRampToValueAtTime(.001, t + .3);
      o.connect(g).connect(master); o.start(t); o.stop(t + .32);
    }
    function noiseHit(t, freq, dur, vol, type = 'highpass') {
      const s = ctx.createBufferSource(), f = ctx.createBiquadFilter(), g = ctx.createGain();
      s.buffer = noise; f.type = type; f.frequency.value = freq;
      g.gain.setValueAtTime(vol, t); g.gain.exponentialRampToValueAtTime(.001, t + dur);
      s.connect(f).connect(g).connect(master); s.start(t); s.stop(t + dur + .02);
    }
    const snare = t => { noiseHit(t, 1800, .18, .35, 'bandpass'); noiseHit(t, 5000, .08, .12); };
    const hat = (t, v = .07) => noiseHit(t, 7000, .05, v);

    function bass(t, midi, dur) {
      const o = ctx.createOscillator(), f = ctx.createBiquadFilter(), g = ctx.createGain();
      o.type = 'sawtooth'; o.frequency.value = mtof(midi);
      f.type = 'lowpass'; f.frequency.value = 380;
      g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(.32, t + .01); g.gain.setTargetAtTime(0, t + dur * .85, .04);
      o.connect(f).connect(g).connect(master); o.start(t); o.stop(t + dur + .3);
    }
    function stab(t, notes, dur) {
      for (const m of notes) {
        const o = ctx.createOscillator(), f = ctx.createBiquadFilter(), g = ctx.createGain();
        o.type = 'triangle'; o.frequency.value = mtof(m);
        f.type = 'lowpass'; f.frequency.value = 1600;
        g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(.07, t + .015); g.gain.setTargetAtTime(0, t + dur, .08);
        o.connect(f).connect(g).connect(master); o.start(t); o.stop(t + dur + .5);
      }
    }
    // Lead "pluck" for calls: decaying harmonic-rich tone, sits above the groove.
    api.playNote = (midi, t, dur = .4) => {
      const o = ctx.createOscillator(), o2 = ctx.createOscillator(), f = ctx.createBiquadFilter(), g = ctx.createGain();
      o.type = 'sawtooth'; o2.type = 'square'; o.frequency.value = mtof(midi); o2.frequency.value = mtof(midi) * 1.003;
      f.type = 'lowpass'; f.frequency.setValueAtTime(3200, t); f.frequency.exponentialRampToValueAtTime(700, t + dur);
      g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(.16, t + .006); g.gain.exponentialRampToValueAtTime(.001, t + dur + .25);
      o.connect(f); o2.connect(f); f.connect(g).connect(master);
      o.start(t); o2.start(t); o.stop(t + dur + .3); o2.stop(t + dur + .3);
    };

    function scheduleBar(t) {
      const b = beat(), spec = groove.bars[bar % groove.bars.length];
      if (api.onBar) api.onBar(bar, t);
      kick(t); kick(t + 2.5 * b); kick(t + 2 * b);
      snare(t + b); snare(t + 3 * b);
      for (let i = 0; i < 8; i++) hat(t + i * b / 2, i % 2 ? .04 : .08);
      stab(t, spec.chord, b * .9); stab(t + 1.5 * b, spec.chord, b * .4);
      for (const [at, m, d] of spec.bass) bass(t + at * b, m, d * b);
    }
    function tick() {                     // lookahead scheduler
      while (nextBarTime < ctx.currentTime + 0.25) {
        scheduleBar(nextBarTime);
        nextBarTime += api.barLength(); bar++;
      }
    }
    api.start = async () => {
      if (running) return;
      await ctx.resume();
      running = true; bar = 0; nextBarTime = ctx.currentTime + 0.15;
      tick(); timer = setInterval(tick, 50);
    };
    api.stop = () => { running = false; clearInterval(timer); };
    api.running = () => running;
    return api;
  }

  window.Backing = { create, GROOVES, mtof };
})();
