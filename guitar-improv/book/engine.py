"""Diagram engine for the book: fretboards, chord boxes. Mirrors the Scale Visualizer's logic
(forms built from the low E string, rectangles = 3-fret gaps, stacks = 2-fret gaps)."""

OPEN = [40, 45, 50, 55, 59, 64]          # string index 0 = low E ... 5 = high e
SN = ['E', 'A', 'D', 'G', 'B', 'e']
L = ['C', 'D', 'E', 'F', 'G', 'A', 'B']
NAT = [0, 2, 4, 5, 7, 9, 11]
KEYS = {'C': 0, 'Db': 1, 'D': 2, 'Eb': 3, 'E': 4, 'F': 5, 'F#': 6, 'G': 7, 'Ab': 8, 'A': 9, 'Bb': 10, 'B': 11}

SCALES = {   # name: degrees   (visualizer number in comments)
    'ionian': '1 2 3 4 5 6 7', 'dorian': '1 2 b3 4 5 6 b7', 'phrygian': '1 b2 b3 4 5 b6 b7',
    'lydian': '1 2 3 #4 5 6 7', 'mixolydian': '1 2 3 4 5 6 b7', 'aeolian': '1 2 b3 4 5 b6 b7',
    'locrian': '1 b2 b3 4 b5 b6 b7', 'harmonic minor': '1 2 b3 4 5 b6 7', 'melodic minor': '1 2 b3 4 5 6 7',
    'phrygian dominant': '1 b2 3 4 5 b6 b7', 'lydian dominant': '1 2 3 #4 5 6 b7', 'altered': '1 b2 b3 3 b5 b6 b7',
    'whole tone': '1 2 3 #4 #5 b7', 'dim hw': '1 b2 b3 3 #4 5 6 b7',
    'minor pentatonic': '1 b3 4 5 b7', 'major pentatonic': '1 2 3 5 6', 'minor blues': '1 b3 4 b5 5 b7',
    'major blues': '1 2 b3 3 5 6', 'minor hexatonic': '1 2 b3 4 5 b7', 'dominant pentatonic': '1 2 3 5 b7',
    'minor-major pentatonic': '1 2 b3 5 6',
    'minor triad': '1 b3 5', 'major triad': '1 3 5', 'dom7': '1 3 5 b7', 'maj7': '1 3 5 7', 'm7': '1 b3 5 b7',
    'm7b5': '1 b3 b5 b7', 'm9': '1 b3 5 b7 9', 'maj9': '1 3 5 7 9',
}


def num(d): return int(''.join(c for c in d if c.isdigit()))
def sem(d): return (NAT[(num(d) - 1) % 7] - d.count('b') + d.count('#')) % 12


def spell(key, d):
    rl = L.index(key[0]); k = KEYS[key]
    i = (rl + num(d) - 1) % 7
    df = (((k + sem(d)) % 12 - NAT[i] + 18) % 12) - 6
    return L[i] + ('♯' * df if df > 0 else '♭' * -df)


def degs(scale): return SCALES[scale].split() if scale in SCALES else scale.split()


def pcs(key, scale): return {(KEYS[key] + sem(d)) % 12: d for d in degs(scale)}


def form_positions(key, scale, j, neck=22):
    """Form j (0-based) exactly like the visualizer's 'In position' view."""
    ds = [d for d in degs(scale) if not (scale == 'minor blues' and d == 'b5')]
    k = KEYS[key]; bs = [sem(d) for d in ds]; per = 2 if len(ds) <= 5 else 3
    a = (k + bs[j] - 4) % 12
    has = lambda p: (p - k) % 12 in bs
    for oc in (0, 12):
        p = 40 + a + oc
        while not has(p): p += 1
        out, low = [], False
        for s in range(6):
            for _ in range(per):
                f = p - OPEN[s]
                if f < 0: low = True
                if 0 <= f <= neck: out.append((s, f))
                p += 1
                while not has(p): p += 1
        if not low: return out
    return out


def window(key, scale, lo, hi):
    pm = pcs(key, scale)
    return [(s, f) for s in range(6) for f in range(lo, hi + 1) if (OPEN[s] + f) % 12 in pm]


def degree_at(key, scale, s, f):
    return pcs(key, scale).get((OPEN[s] + f) % 12)


# ---------- drawing ----------
COL = {'root': '#c8651b', 'tone': '#1d1d1b', 'colour': '#2b6cb0', 'ghost': '#ffffff', 'target': '#c8651b', 'blue': '#1e88e5'}


def fretboard(dots, lo, hi, bars=(), caption='', labels=True, width=None, rings=(), strings=range(6), shift=True):
    """dots: list of dict(s,f,label,kind). bars: (s, f1, f2, 'rect'|'stack'). rings: (s,f) highlighted rings."""
    FW, ML, RH, T = 40, 26, 22, 12
    n = hi - lo + 1
    W = ML + n * FW + 8; H = T + 5 * RH + 26
    y = lambda s: T + (5 - s) * RH
    cx = lambda f: ML + (f - lo + .5) * FW
    o = []
    o.append(f'<rect x="{ML}" y="{T}" width="{n*FW}" height="{5*RH}" fill="#fff"/>')
    for f in range(lo, hi + 1):
        if f in (3, 5, 7, 9, 15, 17, 19, 21): o.append(f'<circle cx="{cx(f)}" cy="{T+2.5*RH}" r="4.5" fill="#e3e1d8"/>')
        if f in (12, 24):
            o.append(f'<circle cx="{cx(f)}" cy="{T+1.5*RH}" r="4.5" fill="#e3e1d8"/><circle cx="{cx(f)}" cy="{T+3.5*RH}" r="4.5" fill="#e3e1d8"/>')
    for i in range(n + 1):
        x = ML + i * FW; nut = (lo + i == 1 and i == 0) or (lo == 0 and i == 0)
        o.append(f'<line x1="{x}" x2="{x}" y1="{T}" y2="{T+5*RH}" stroke="#555" stroke-width="{4 if nut else 1}"/>')
    for s in range(6):
        dim = '' if s in strings else ' opacity=".25"'
        o.append(f'<line x1="{ML}" x2="{ML+n*FW}" y1="{y(s)}" y2="{y(s)}" stroke="#222" stroke-width="{0.7+(5-s)*0.25}"{dim}/>')
        o.append(f'<text x="10" y="{y(s)+3.5}" font-size="9" text-anchor="middle" fill="#777">{SN[s]}</text>')
    for f in range(lo, hi + 1):
        o.append(f'<text x="{cx(f)}" y="{H-6}" font-size="9" text-anchor="middle" fill="{"#222" if f in (3,5,7,9,12,15,17,19,21,24) else "#aaa"}">{f}</text>')
    if shift:
        my = T + RH * 1.5
        o.append(f'<line x1="{ML}" x2="{ML+n*FW}" y1="{my}" y2="{my}" stroke="#e11" stroke-width="1.2" stroke-dasharray="6 4" opacity=".55"/>')
    for s, f1, f2, kind in bars:
        c = '#f26b6b' if kind == 'rect' else '#6b6bf2'
        o.append(f'<line x1="{cx(f1)}" x2="{cx(f2)}" y1="{y(s)}" y2="{y(s)}" stroke="{c}" stroke-width="6" stroke-linecap="round" opacity=".75"/>')
    for d in dots:
        k = d.get('kind', 'tone'); x, yy = cx(d['f']), y(d['s'])
        if k == 'ghost':
            o.append(f'<circle cx="{x}" cy="{yy}" r="8.5" fill="#fff" stroke="#bbb" stroke-width="1.2"/>')
            fill_t = '#999'
        else:
            o.append(f'<circle cx="{x}" cy="{yy}" r="9" fill="{COL.get(k, "#1d1d1b")}"/>')
            fill_t = '#fff'
        if labels and d.get('label'):
            fs = 7.5 if len(d['label']) > 2 else 8.5
            o.append(f'<text x="{x}" y="{yy+3}" font-size="{fs}" font-weight="700" text-anchor="middle" fill="{fill_t}">{d["label"]}</text>')
    for s, f in rings:
        o.append(f'<circle cx="{cx(f)}" cy="{y(s)}" r="12.5" fill="none" stroke="#f5c518" stroke-width="2.6"/>')
    svg = f'<svg viewBox="0 0 {W} {H}" width="{width or W}" xmlns="http://www.w3.org/2000/svg" font-family="Inter, Helvetica, Arial, sans-serif">{"".join(o)}</svg>'
    cap = f'<figcaption>{caption}</figcaption>' if caption else ''
    return f'<figure class="fb">{svg}{cap}</figure>'


def label_for(key, d, mode):
    return d if mode == 'deg' else spell(key, d)


def draw_form(key, scale, j, mode='deg', only=None, bars=True, caption='', caged=None, colour_scale=None, pad=1, up=True):
    pos = form_positions(key, scale, j)
    if up and min(f for _, f in pos) < 3:          # draw open-position forms an octave up, like most books
        pos = [(s, f + 12) for s, f in pos]
    base_pcs = pcs(key, scale)
    dots, barl = [], []
    by_s = {}
    for s, f in pos: by_s.setdefault(s, []).append(f)
    keep = set()
    for s, fs in by_s.items():
        fs.sort()
        for a, b in zip(fs, fs[1:]):
            g = b - a
            if g in (2, 3):
                kind = 'rect' if g == 3 else 'stack'
                if only and kind != only: continue
                if bars: barl.append((s, a, b, kind))
                keep.add(s)
    for s, f in pos:
        if only and s not in keep: continue
        d = base_pcs[(OPEN[s] + f) % 12]
        dots.append(dict(s=s, f=f, label=label_for(key, d, mode), kind='root' if d == '1' else 'tone'))
    fr = [f for _, f in pos]
    lo, hi = max(0, min(fr) - pad), max(fr) + pad
    if colour_scale:
        cpcs = pcs(key, colour_scale)
        for s in range(6):
            for f in range(lo, hi + 1):
                pc = (OPEN[s] + f) % 12
                if pc in cpcs and pc not in base_pcs and min(by_s.get(s, [f])) - 1 <= f <= max(by_s.get(s, [f])) + 1:
                    dots.append(dict(s=s, f=f, label=label_for(key, cpcs[pc], mode), kind='colour'))
    rings = []
    if caged: rings = caged
    return fretboard(dots, lo, hi, barl, caption, rings=rings)


def draw_window(key, scale, lo, hi, mode='deg', colour_scale=None, caption='', strings=range(6), highlight=None, ghost_scale=None):
    """All notes of `scale` in a fret window. colour_scale: notes of that scale not in `scale` drawn blue.
    highlight: set of degrees to draw as 'target' (orange ring style root colour). ghost_scale: show as ghosts."""
    base = pcs(key, scale); dots = []
    for s in strings:
        for f in range(lo, hi + 1):
            pc = (OPEN[s] + f) % 12
            if pc in base:
                d = base[pc]
                kind = 'root' if d == '1' else 'tone'
                if highlight is not None: kind = 'root' if d in highlight else 'ghost'
                dots.append(dict(s=s, f=f, label=label_for(key, d, mode), kind=kind))
            elif colour_scale and pc in pcs(key, colour_scale):
                dots.append(dict(s=s, f=f, label=label_for(key, pcs(key, colour_scale)[pc], mode), kind='colour'))
            elif ghost_scale and pc in pcs(key, ghost_scale):
                dots.append(dict(s=s, f=f, label=label_for(key, pcs(key, ghost_scale)[pc], mode), kind='ghost'))
    return fretboard(dots, lo, hi, caption=caption, strings=strings)


def draw_dots(spec, lo, hi, caption='', key=None):
    """spec: list of (s, f, label, kind)"""
    return fretboard([dict(s=s, f=f, label=l, kind=k) for s, f, l, k in spec], lo, hi, caption=caption)


def chord_box(name, frets, fingers_label=None, root_pc=None):
    """frets: 6 values low E..high e, None = muted, 0 = open."""
    played = [f for f in frets if f]
    base = 1 if not played or max(played) <= 4 else min(played)
    X = lambda i: 14 + i * 12; Y = lambda r: 22 + (r - .5) * 14
    o = [f'<text x="44" y="9" font-size="10" font-weight="700" text-anchor="middle">{name}</text>']
    for i in range(6): o.append(f'<line x1="{X(i)}" x2="{X(i)}" y1="22" y2="92" stroke="#333" stroke-width=".8"/>')
    for r in range(6): o.append(f'<line x1="14" x2="74" y1="{22+r*14}" y2="{22+r*14}" stroke="#333" stroke-width="{3 if r==0 and base==1 else .8}"/>')
    if base > 1: o.append(f'<text x="9" y="{Y(1)+3}" font-size="8" text-anchor="end">{base}</text>')
    for i, f in enumerate(frets):
        if f is None: o.append(f'<text x="{X(i)}" y="19" font-size="8" text-anchor="middle">×</text>')
        elif f == 0: o.append(f'<circle cx="{X(i)}" cy="16" r="2.8" fill="none" stroke="#333"/>')
        else:
            isroot = root_pc is not None and (OPEN[i] + f) % 12 == root_pc
            o.append(f'<circle cx="{X(i)}" cy="{Y(f-base+1)}" r="4.6" fill="{"#c8651b" if isroot else "#1d1d1b"}"/>')
    tab = ' '.join('x' if f is None else str(f) for f in frets)
    return f'<div class="cbox"><svg viewBox="0 0 88 100" width="88" xmlns="http://www.w3.org/2000/svg" font-family="Inter, Helvetica, Arial, sans-serif">{"".join(o)}</svg><div class="ctab">{tab}</div></div>'


def chord_row(chords):
    return '<div class="crow">' + ''.join(chord_box(*c) for c in chords) + '</div>'


def tab(lines, caption=''):
    """lines: dict string-name -> list of tokens per beat column, or raw text."""
    cap = f'<figcaption>{caption}</figcaption>' if caption else ''
    return f'<figure class="tab"><pre>{lines}</pre>{cap}</figure>'
