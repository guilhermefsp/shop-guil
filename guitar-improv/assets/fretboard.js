/* Fretboard: draws a horizontal guitar neck as SVG.
 *
 *   Fretboard.render(el, {
 *     from: 3, to: 10,                       // fret window
 *     notes: [{ s: 4, f: 7, label: 'A', kind: 'root' }, ...]
 *   });
 *
 * Strings: s = 1 (high e, top) ... 6 (low E, bottom), as in tab.
 * kind: 'root' (accent), 'cell' (notes in play), 'ghost' (rest of the scale, for context).
 * Returns the <svg> so callers can highlight notes later via Fretboard.flash(svg, s, f).
 */
(function () {
  const NS = 'http://www.w3.org/2000/svg';
  const INLAYS = [3, 5, 7, 9, 15, 17, 19, 21];
  const DOUBLE = [12, 24];
  const OPEN = { 1: 'e', 2: 'B', 3: 'G', 4: 'D', 5: 'A', 6: 'E' };

  function el(tag, attrs, parent) {
    const n = document.createElementNS(NS, tag);
    for (const k in attrs) n.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(n);
    return n;
  }

  function render(container, opts) {
    const from = opts.from ?? 0, to = opts.to ?? 12;
    const fw = 64, sh = 26, left = 34, top = 18;
    const nFrets = to - from + 1;
    const W = left + nFrets * fw + 12, H = top + 5 * sh + 34;
    const svg = el('svg', { viewBox: `0 0 ${W} ${H}`, width: '100%', role: 'img',
      'aria-label': opts.label || 'Fretboard diagram', style: 'max-width:' + W + 'px;display:block;font-family:var(--sans)' });
    const x = f => left + (f - from) * fw + fw / 2;        // centre of a fret space
    const y = s => top + (s - 1) * sh;

    // inlays
    for (let f = from; f <= to; f++) {
      if (INLAYS.includes(f)) el('circle', { cx: x(f), cy: top + 2.5 * sh, r: 5, fill: 'var(--line)' }, svg);
      if (DOUBLE.includes(f)) { el('circle', { cx: x(f), cy: top + 1.5 * sh, r: 5, fill: 'var(--line)' }, svg);
                                el('circle', { cx: x(f), cy: top + 3.5 * sh, r: 5, fill: 'var(--line)' }, svg); }
    }
    // frets (wires)
    for (let f = from; f <= to + 1; f++) {
      const isNut = from === 1 && f === from;   // window starting at fret 1: left wire is the nut
      el('line', { x1: left + (f - from) * fw, x2: left + (f - from) * fw, y1: top, y2: top + 5 * sh,
        stroke: 'var(--mute)', 'stroke-width': isNut ? 5 : 1.2 }, svg);
    }
    // strings
    for (let s = 1; s <= 6; s++) {
      el('line', { x1: left, x2: left + nFrets * fw, y1: y(s), y2: y(s), stroke: 'var(--ink)', 'stroke-width': 0.6 + s * 0.25, opacity: .75 }, svg);
      const t = el('text', { x: left - 14, y: y(s) + 4, 'text-anchor': 'middle', 'font-size': 11, fill: 'var(--mute)' }, svg);
      t.textContent = OPEN[s];
    }
    // fret numbers
    for (let f = from; f <= to; f++) {
      const t = el('text', { x: x(f), y: top + 5 * sh + 24, 'text-anchor': 'middle', 'font-size': 11,
        fill: INLAYS.includes(f) || DOUBLE.includes(f) ? 'var(--ink)' : 'var(--mute)' }, svg);
      t.textContent = f;
    }
    // notes
    for (const n of opts.notes || []) {
      const g = el('g', { 'data-s': n.s, 'data-f': n.f }, svg);
      const fill = n.kind === 'root' ? 'var(--accent)' : n.kind === 'ghost' ? 'var(--ghost)' : 'var(--cell)';
      el('circle', { cx: x(n.f), cy: y(n.s), r: 10.5, fill, class: 'dot' }, g);
      if (n.label) {
        const t = el('text', { x: x(n.f), y: y(n.s) + 4, 'text-anchor': 'middle', 'font-size': 11, 'font-weight': 700,
          fill: n.kind === 'ghost' ? 'var(--ink)' : 'var(--bg)' }, g);
        t.textContent = n.label;
      }
    }
    container.innerHTML = '';
    container.appendChild(svg);
    return svg;
  }

  // Briefly ring a dot (e.g. when the mic hears that note).
  function flash(svg, s, f) {
    const g = svg.querySelector(`g[data-s="${s}"][data-f="${f}"]`);
    if (!g) return;
    const c = g.querySelector('circle');
    const ring = el('circle', { cx: c.getAttribute('cx'), cy: c.getAttribute('cy'), r: 10.5, fill: 'none', stroke: 'var(--accent)', 'stroke-width': 3 }, g);
    ring.animate([{ r: 10.5, opacity: 1 }, { r: 20, opacity: 0 }], { duration: 500 }).onfinish = () => ring.remove();
  }

  window.Fretboard = { render, flash };
})();
