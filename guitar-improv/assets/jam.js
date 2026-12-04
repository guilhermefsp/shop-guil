/* Jam: a practice panel that plays a groove, listens through the mic, and grades your phrases.
 *
 *   Jam.mount(el, {
 *     groove: 'am7', bpm: 70,
 *     mode: 'call-response' | 'free',
 *     allowed: [9, 0, 2],          // pitch classes you're practising (A, C, D)
 *     root: 9,                     // the "home" note (A)
 *     callPool: [57, 60, 62],      // MIDI notes the computer uses for calls
 *     board: { svg, pos: { 57: [4, 7], ... } }   // optional: flash fretboard dots you play
 *   });
 *
 * call-response: bar 1 the computer plays a short phrase (listen), bar 2 you answer.
 * free: you play continuously; every 2 bars you get feedback on the phrase.
 * Feedback per phrase: notes outside the allowed set, and whether it ended on the root.
 * Requires Backing (backing.js) and Pitch (pitch.js).
 */
(function () {
  const RHYTHMS = [                    // [beat, lengthInBeats] for calls
    [[0, 1], [1, 1], [2, 2]],
    [[0, .5], [.5, .5], [1, 1.5], [3, 1]],
    [[.5, .5], [1, .5], [1.5, 2]],
    [[0, 1.5], [2, 1], [3, .5], [3.5, .5]],
    [[1, .5], [1.5, .5], [2, .5], [2.5, 1.5]],
    [[0, 2], [2.5, 1.5]],
  ];
  const css = `
  .jam .phase { font: 700 1.6rem var(--sans); letter-spacing: .04em; margin: .4rem 0; min-height: 2rem; }
  .jam .phase.listen { color: var(--mute); } .jam .phase.you { color: var(--accent); }
  .jam .beats { display: flex; gap: .3rem; margin: .2rem 0 .6rem; }
  .jam .beats i { width: .7rem; height: .7rem; border-radius: 50%; background: var(--line); }
  .jam .beats i.on { background: var(--accent); }
  .jam .heard { font: 600 1.1rem var(--sans); min-height: 1.5rem; letter-spacing: .05em; }
  .jam .heard .out { color: var(--bad); text-decoration: underline wavy; }
  .jam .meter { height: 4px; background: var(--line); border-radius: 2px; overflow: hidden; width: 10rem; }
  .jam .meter b { display: block; height: 100%; width: 0; background: var(--good); }
  .jam ol.log { margin: .6rem 0 0; padding-left: 1.4rem; max-height: 11rem; overflow: auto; }
  .jam ol.log li { margin: .2rem 0; }
  .jam .tally { font-weight: 600; margin-top: .5rem; }
  .jam .good { color: var(--good); } .jam .bad { color: var(--bad); }`;

  function mount(el, o) {
    if (!document.getElementById('jam-css')) {
      const s = document.createElement('style'); s.id = 'jam-css'; s.textContent = css; document.head.appendChild(s);
    }
    const NAMES = Pitch.NAMES, root = NAMES[o.root];
    const allowedNames = o.allowed.map(p => NAMES[p]).join(' ');
    el.classList.add('jam');
    el.innerHTML = `
      <div class="row">
        <button class="primary go">▶ Start</button>
        <label>Tempo <input type="range" class="bpm" min="50" max="110" value="${o.bpm || 70}"><span class="bpmv">${o.bpm || 70}</span> bpm</label>
      </div>
      <div class="row">
        <button class="mic">🎙 Turn on mic feedback</button>
        <label><input type="checkbox" class="hp"> I'm wearing headphones</label>
        <span class="meter"><b></b></span>
      </div>
      <div class="phase">Press start</div>
      <div class="beats"><i></i><i></i><i></i><i></i></div>
      <div>Heard: <span class="heard">–</span></div>
      <ol class="log"></ol>
      <div class="tally"></div>`;
    const $ = s => el.querySelector(s);
    const phaseEl = $('.phase'), beats = [...el.querySelectorAll('.beats i')], heard = $('.heard'), log = $('.log'), tally = $('.tally');

    let backing = null, pitch = null, bars = [], stats = { phrases: 0, home: 0, clean: 0 };
    const ensureBacking = () => backing || (backing = Backing.create({ bpm: +$('.bpm').value, groove: o.groove || 'am7' }));

    $('.bpm').oninput = e => { $('.bpmv').textContent = e.target.value; if (backing) backing.setBpm(+e.target.value); };

    $('.mic').onclick = async () => {
      if (pitch) return;
      try {
        pitch = await Pitch.start({ ctx: ensureBacking().ctx });
        $('.mic').textContent = '🎙 Mic on'; $('.mic').disabled = true;
        pitch.onLevel = rms => { $('.meter b').style.width = Math.min(100, rms * 900) + '%'; };
        pitch.onNote = n => {
          const bar = bars.find(b => n.time >= b.start && n.time < b.end);
          if (bar) bar.notes.push(n);
          const ok = o.allowed.includes(n.pc);
          const span = document.createElement('span'); span.textContent = n.name + ' ';
          if (!ok) span.className = 'out';
          heard.appendChild(span);
          while (heard.childNodes.length > 12) heard.removeChild(heard.firstChild);
          if (o.board && o.board.pos[n.midi]) Fretboard.flash(o.board.svg, ...o.board.pos[n.midi]);
        };
        heard.textContent = '';
      } catch (err) {
        phaseEl.textContent = 'Mic blocked'; phaseEl.className = 'phase';
        log.insertAdjacentHTML('afterbegin', `<li class="bad">Couldn't open the microphone (${err.name}). You can still jam; feedback needs the mic.</li>`);
      }
    };

    function grade(bar, callBar) {
      if (!pitch) return;
      const notes = bar.notes, li = document.createElement('li');
      if (!notes.length) { li.textContent = 'Silence. Fine now and then, but try answering.'; log.prepend(li); return; }
      const outs = notes.filter(n => !o.allowed.includes(n.pc)).map(n => n.name);
      const last = notes[notes.length - 1], home = last.pc === o.root;
      stats.phrases++; if (home) stats.home++; if (!outs.length) stats.clean++;
      const bits = [`${notes.length} note${notes.length > 1 ? 's' : ''}: ${notes.map(n => n.name).join(' ')}.`];
      bits.push(outs.length ? `<span class="bad">Outside ${allowedNames}: ${[...new Set(outs)].join(', ')}.</span>` : `<span class="good">All in ${allowedNames}.</span>`);
      bits.push(home ? `<span class="good">Ended on ${root}: home.</span>` : `Ended on ${last.name}, sounds unfinished. Try landing on ${root}.`);
      if (callBar && $('.hp').checked && callBar.notes.length) bits.push(`<span class="bad">You played over the call; wait your turn.</span>`);
      li.innerHTML = bits.join(' ');
      log.prepend(li);
      tally.textContent = `${stats.phrases} phrases · ${Math.round(100 * stats.home / stats.phrases)}% ended on ${root} · ${Math.round(100 * stats.clean / stats.phrases)}% used only ${allowedNames}`;
    }

    function playCall(t) {
      const r = RHYTHMS[Math.floor(Math.random() * RHYTHMS.length)], b = 60 / +$('.bpm').value;
      r.forEach(([at, len], i) => {
        const last = i === r.length - 1;
        const pool = last && Math.random() < .6 ? o.callPool.filter(m => m % 12 === o.root) : o.callPool;
        backing.playNote(pool[Math.floor(Math.random() * pool.length)], t + at * b, len * b * .9);
      });
    }

    const at = (t, fn) => setTimeout(fn, Math.max(0, (t - backing.ctx.currentTime) * 1000));

    $('.go').onclick = async () => {
      const b = ensureBacking();
      if (b.running()) {
        b.stop(); $('.go').textContent = '▶ Start'; phaseEl.textContent = 'Stopped'; phaseEl.className = 'phase';
        beats.forEach(x => x.classList.remove('on')); return;
      }
      bars = [];
      b.onBar = (i, t) => {
        const len = b.barLength(), cr = o.mode === 'call-response';
        const isCall = cr ? i % 2 === 0 : false;
        const isCountIn = i === 0 && !cr;
        const bar = { start: t, end: t + len, notes: [], call: isCall };
        bars.push(bar); if (bars.length > 8) bars.shift();
        if (isCall) playCall(t);
        at(t, () => {
          if (!b.running()) return;
          phaseEl.textContent = isCountIn ? 'Get ready…' : isCall ? 'Listen…' : 'Your turn';
          phaseEl.className = 'phase ' + (isCall || isCountIn ? 'listen' : 'you');
        });
        for (let k = 0; k < 4; k++) at(t + k * len / 4, () => beats.forEach((x, j) => x.classList.toggle('on', j === k)));
        // Grade answer bars (call-response) or every 2-bar phrase (free) once they end.
        if (cr && !isCall) at(t + len + .05, () => grade(bar, bars[bars.indexOf(bar) - 1]));
        if (!cr && i % 2 === 0 && i > 0) at(t + 2 * len + .05, () => {
          const idx = bars.indexOf(bar); const both = { notes: bar.notes.concat(bars[idx + 1] ? bars[idx + 1].notes : []) };
          grade(both);
        });
      };
      await b.start(); $('.go').textContent = '■ Stop';
    };
  }

  window.Jam = { mount };
})();
