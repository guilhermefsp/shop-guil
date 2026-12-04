from engine import *
from content_front import cite as c, sources_html

# (name, scale key in engine, viz number, formula, relation to pentatonic, use over, weeks, diagram fn)
CATALOG = [
 ('Minor pentatonic', 'minor pentatonic', 17, 'The home base. Rectangle + stack.', 'm7, minor grooves, blues', '1–11',
  lambda: draw_form('A', 'minor pentatonic', 0, 'deg', caption='A minor pentatonic, Form 1')),
 ('Major pentatonic', 'major pentatonic', 18, 'Same shapes as minor pentatonic, root a minor 3rd higher (C = Am).', 'maj, maj7, 6, dominant (country/soul)', '12',
  lambda: draw_form('C', 'major pentatonic', 1, 'deg', caption='C major pentatonic, Form 2')),
 ('Minor blues', 'minor blues', 19, 'Minor pentatonic + ♭5.', 'blues, rock, minor grooves', '13',
  lambda: draw_form('A', 'minor pentatonic', 0, 'deg', colour_scale='minor blues', caption='A minor pentatonic + ♭5 (blue)')),
 ('Major blues', 'major blues', 20, 'Major pentatonic + ♭3.', 'major blues, soul, country', '13',
  lambda: draw_form('A', 'major pentatonic', 0, 'deg', colour_scale='major blues', caption='A major pentatonic + ♭3 (blue)')),
 ('Minor hexatonic', 'minor hexatonic', 21, 'Minor pentatonic + 2. Fits both Dorian and Aeolian.', 'm7, m9, minor ballads', '13',
  lambda: draw_form('A', 'minor pentatonic', 0, 'deg', colour_scale='minor hexatonic', caption='A minor pentatonic + 2 (blue)')),
 ('Dorian', 'dorian', 2, 'Minor pentatonic + 2 + 6.', 'm7, m9, m11, minor funk/soul vamps, ii chord', '22, 25',
  lambda: draw_form('A', 'minor pentatonic', 0, 'deg', colour_scale='dorian', caption='A minor pentatonic + Dorian 2 and 6')),
 ('Aeolian (natural minor)', 'aeolian', 6, 'Minor pentatonic + 2 + ♭6.', 'minor key (i–♭VI–♭VII), vi chord', '23',
  lambda: draw_form('A', 'minor pentatonic', 0, 'deg', colour_scale='aeolian', caption='A minor pentatonic + Aeolian 2 and ♭6')),
 ('Phrygian', 'phrygian', 3, 'Minor pentatonic + ♭2 + ♭6.', 'iii chord, dark/Spanish vamps', '23',
  lambda: draw_form('A', 'minor pentatonic', 0, 'deg', colour_scale='phrygian', caption='A minor pentatonic + Phrygian ♭2 and ♭6')),
 ('Ionian (major)', 'ionian', 1, 'Major pentatonic + 4 + 7.', 'maj7 as I chord', '24',
  lambda: draw_form('C', 'major pentatonic', 1, 'deg', colour_scale='ionian', caption='C major pentatonic + Ionian 4 and 7')),
 ('Lydian', 'lydian', 4, 'Major pentatonic + ♯4 + 7.', 'maj7 as IV, maj7♯11', '24',
  lambda: draw_form('C', 'major pentatonic', 1, 'deg', colour_scale='lydian', caption='C major pentatonic + Lydian ♯4 and 7')),
 ('Mixolydian', 'mixolydian', 5, 'Major pentatonic + 4 + ♭7.', 'dominant 7, 9, 13 (V chord, funk, blues)', '24',
  lambda: draw_form('C', 'major pentatonic', 1, 'deg', colour_scale='mixolydian', caption='C major pentatonic + Mixolydian 4 and ♭7')),
 ('Locrian', 'locrian', 7, 'Minor pentatonic with ♭5 instead of 5, + ♭2 + ♭6.', 'm7♭5 (vii, ii of minor)', '25',
  lambda: draw_window('B', 'locrian', 6, 10, 'deg', caption='B Locrian around the 7th fret')),
 ('Harmonic minor', 'harmonic minor', 8, 'Aeolian with a ♮7 (leading tone).', 'minor key with V7 (E7 → Am), m(maj7)', '41',
  lambda: draw_window('A', 'harmonic minor', 4, 9, 'deg', caption='A harmonic minor around the 5th fret')),
 ('Phrygian dominant', 'phrygian dominant', 10, '5th mode of harmonic minor.', 'V7 in a minor key (E7 → Am)', '41',
  lambda: draw_window('E', 'phrygian dominant', 4, 9, 'deg', caption='E Phrygian dominant around the 5th fret')),
 ('Melodic minor', 'melodic minor', 9, 'Dorian with ♮7 / major with ♭3.', 'm6, m(maj7)', '42',
  lambda: draw_window('A', 'melodic minor', 4, 9, 'deg', caption='A melodic minor around the 5th fret')),
 ('Minor-major pentatonic', 'minor-major pentatonic', 24, '1 2 ♭3 5 6: five notes of melodic minor.', 'm6, m(maj7), m6/9', '42',
  lambda: draw_window('A', 'minor-major pentatonic', 4, 9, 'deg', caption='A minor-major pentatonic')),
 ('Lydian dominant', 'lydian dominant', 12, '4th mode of melodic minor; Mixolydian with ♯4.', '7♯11, IV7 in blues, ♭VII7', '45',
  lambda: draw_window('D', 'lydian dominant', 4, 9, 'deg', caption='D Lydian dominant (= A melodic minor)')),
 ('Altered', 'altered', 13, '7th mode of melodic minor (E alt = F mel. minor).', '7alt, 7♯9, 7♭13 resolving to I/i', '43',
  lambda: draw_window('E', 'altered', 5, 10, 'deg', caption='E altered around the 7th fret')),
 ('Diminished (half-whole)', 'dim hw', 15, 'Symmetrical: repeats every 3 frets.', '7♭9, 13♭9', '44',
  lambda: draw_window('E', 'dim hw', 5, 9, 'deg', caption='E half-whole diminished')),
 ('Whole tone', 'whole tone', 14, 'Symmetrical: repeats every 2 frets.', '7♯5 / augmented', '45',
  lambda: draw_window('E', 'whole tone', 5, 9, 'deg', caption='E whole tone')),
 ('Dominant pentatonic', 'dominant pentatonic', 22, '1 2 3 5 ♭7: a five-note Mixolydian.', 'dominant 7 / 9', '24',
  lambda: draw_window('A', 'dominant pentatonic', 4, 9, 'deg', caption='A dominant pentatonic')),
]


def notes_in(key, scale):
    return ' '.join(spell(key, d) for d in degs(scale))


def catalog_html():
    out = ['''<section class="chapter appendix" id="catalog"><h1>Appendix A · Scale catalogue</h1>
<p class="lead">Every scale this course recommends: formula, notes in a reference key, how it relates to the pentatonic (the Fret Science way of seeing it), what to play it over, its number in Scale Visualizer v2, and the weeks that teach it. Learn them in the order of the course, not this list.</p>''']
    for name, key, vn, rel, use, wk, fn in CATALOG:
        ref = 'C' if name in ('Major pentatonic', 'Ionian (major)', 'Lydian', 'Mixolydian') else 'E' if name in ('Phrygian dominant', 'Altered', 'Diminished (half-whole)', 'Whole tone') else 'D' if name == 'Lydian dominant' else 'B' if name == 'Locrian' else 'A'
        formula = ' '.join(d.replace('b', '♭').replace('#', '♯') for d in degs(key))
        out.append(f'''<div class="scale">
<div class="scale-text"><h3>{name} <span class="vn">Visualizer #{vn}</span></h3>
<table class="kv"><tr><td>Formula</td><td><b>{formula}</b></td></tr>
<tr><td>In {ref}</td><td>{notes_in(ref, key)}</td></tr>
<tr><td>Built from</td><td>{rel}</td></tr>
<tr><td>Use over</td><td>{use}</td></tr>
<tr><td>Weeks</td><td>{wk}</td></tr></table></div>
<div class="scale-fig">{fn()}</div></div>''')
    out.append('''<h2>Arpeggios</h2><table class="plan"><tr><th>Arpeggio</th><th>Formula</th><th>Visualizer #</th><th>Note</th></tr>
<tr><td>Minor / major triad</td><td>1 ♭3 5 / 1 3 5</td><td>25 / 26</td><td>Targets; Three strings view.</td></tr>
<tr><td>Minor 7</td><td>1 ♭3 5 ♭7</td><td>29</td><td>= the rectangle.</td></tr>
<tr><td>Major 7</td><td>1 3 5 7</td><td>28</td><td>Superimpose over the vi chord for m9.</td></tr>
<tr><td>Dominant 7</td><td>1 3 5 ♭7</td><td>27</td><td>3 and ♭7 = guide tones.</td></tr>
<tr><td>Half-diminished</td><td>1 ♭3 ♭5 ♭7</td><td>33 (v2)</td><td>vii chord / minor ii.</td></tr>
<tr><td>Diminished 7</td><td>1 ♭3 ♭5 ♭♭7</td><td>34 (v2)</td><td>From the ♭9 of a 7 chord → 7♭9.</td></tr>
<tr><td>Major / minor 6</td><td>1 3 5 6 / 1 ♭3 5 6</td><td>35 / 36 (v2)</td><td>Major 6 = the major-key rectangle.</td></tr>
<tr><td>Major / minor / dominant 9</td><td>1 3 5 7 9 / 1 ♭3 5 ♭7 9 / 1 3 5 ♭7 9</td><td>37 / 38 / 39 (v2)</td><td>Neo-soul colour.</td></tr></table>''')
    out.append('</section>')
    return ''.join(out)


def chords_html():
    return '''<section class="chapter appendix" id="chordapp"><h1>Appendix B · Chord vocabulary</h1>
<p class="lead">Movable voicings used in this course. The orange dot is the root; the numbers under each box are frets from low E to high e (x = muted). All voicings are also in the v2 Chords tab.</p>
<h3>Seventh chords (week 18)</h3>''' + chord_row([('maj7', [None, 3, 5, 4, 5, 3], None, 0), ('m7', [5, None, 5, 5, 5, None], None, 9), ('7', [None, 5, 4, 5, 3, None], None, 2), ('m7♭5', [None, 2, 3, 2, 3, None], None, 11), ('dim7', [None, 3, 4, 2, 4, None], None, 0)]) + '''
<h3>Neo-soul extensions (week 29)</h3>''' + chord_row([('m9', [None, 5, 3, 5, 5, None], None, 2), ('maj9', [None, 3, 2, 4, 3, None], None, 0), ('6/9', [None, 3, 2, 2, 3, 3], None, 0), ('m11', [None, 5, 5, 5, 6, 5], None, 2), ('13', [3, None, 3, 4, 5, None], None, 7), ('7♯9', [None, 7, 6, 7, 8, None], None, 4)]) + '''
<h3>Progressions to practise in every key</h3>
<table class="plan"><tr><th>Name</th><th>Numerals</th><th>In C / A minor</th><th>Weeks</th></tr>
<tr><td>Minor rock loop</td><td>i – ♭VII – ♭VI – ♭VII</td><td>Am – G – F – G</td><td>16</td></tr>
<tr><td>Minor i–iv</td><td>i7 – iv7</td><td>Am7 – Dm7 (or Am9 – Dm9)</td><td>21, 29</td></tr>
<tr><td>Dorian vamp</td><td>i7 – IV7</td><td>Am7 – D7</td><td>22</td></tr>
<tr><td>ii–V–I</td><td>ii7 – V7 – Imaj7</td><td>Dm7 – G7 – Cmaj7</td><td>26</td></tr>
<tr><td>Neo-soul descent</td><td>IVmaj7 – iii7 – ii7 – Imaj7</td><td>Fmaj7 – Em7 – Dm7 – Cmaj7</td><td>27, 36</td></tr>
<tr><td>Minor ii–V–i</td><td>iiø – V7 – i</td><td>Bm7♭5 – E7(♭9/alt) – Am</td><td>41–44</td></tr></table>
</section>'''


def glossary_html():
    terms = [
        ('Rectangle', 'A two-string piece of a pentatonic form whose notes are 3 frets apart on each string. In minor it holds 5 ♭7 1 ♭3 (an m7 arpeggio).'),
        ('Stack', 'A three-string piece of a pentatonic form whose notes are 2 frets apart on each string.'),
        ('Form', 'One of the five positions of a pentatonic (or seven of a 3-note-per-string scale) across all six strings. Also called a box or pattern.'),
        ('G–B shift', 'Shapes crossing from the G to the B string move one fret toward the bridge, because G–B is a major 3rd instead of a 4th.'),
        ('Root', 'The home note of a key, scale or chord (degree 1).'),
        ('Degree', 'A note’s number relative to the root (1, ♭3, 5…). The same in every key.'),
        ('Target note', 'A chord tone you aim a phrase at, usually 1, 3 or 5 of the current chord.'),
        ('Guide tones', 'The 3rd and 7th of a chord: the notes that define its quality and voice-lead between chords.'),
        ('Colour note', 'A note added to a pentatonic to create a mode (e.g. Dorian 2 and 6).'),
        ('Characteristic note', 'The note that makes a mode sound like itself (Dorian ♮6, Lydian ♯4, Mixolydian ♭7).'),
        ('Arpeggio', 'The notes of a chord played one at a time.'),
        ('Triad', 'A three-note chord (1 3 5 or 1 ♭3 5). Inversions put the 3rd or 5th on the bottom.'),
        ('Double-stop', 'Two notes played at once, usually a 3rd, 4th or 6th apart.'),
        ('Motif', 'A short musical idea, developed by repetition and variation.'),
        ('Call and response', 'A phrase (call) followed by an answering phrase.'),
        ('Ghost note', 'A muted, percussive note that keeps the rhythm without pitch.'),
        ('Hybrid picking', 'Using a pick plus the middle and ring fingers.'),
        ('Legato', 'Smooth playing with hammer-ons, pull-offs and slides instead of picking every note.'),
        ('Superimposition', 'Playing an arpeggio or scale built on a different root over a chord to get extensions (Em7 over Cmaj7 = maj9 sound).'),
        ('CAGED', 'The five open-chord shapes (C A G E D) moved up the neck. Each surrounds one pentatonic form.'),
    ]
    rows = ''.join(f'<dt>{t}</dt><dd>{d}</dd>' for t, d in terms)
    return f'<section class="chapter appendix" id="glossary"><h1>Appendix C · Glossary</h1><dl class="gloss">{rows}</dl></section>'


def logs_html():
    rows = ''.join('<tr><td></td><td></td><td></td><td></td><td></td></tr>' for _ in range(16))
    rub = ''.join(f'<tr><td>{x}</td><td></td><td></td><td></td></tr>' for x in ['Time and groove', 'Space and phrasing', 'Motif development', 'Landing on chord tones', 'Expression (bends, vibrato, slides)', 'Use of the week’s idea', 'Arc / story', 'Tone and dynamics'])
    return f'''<section class="chapter appendix" id="logs"><h1>Appendix E · Practice log and solo rubric</h1>
<p>Print this page as often as you need. One line per session. The "felt" column (1–5) is useful: a hard session often means good learning.</p>
<table class="log"><tr><th style="width:12%">Date</th><th style="width:9%">Week</th><th style="width:10%">Minutes</th><th>What I practised / what I noticed</th><th style="width:9%">Felt 1–5</th></tr>{rows}</table>
<h2>Solo rubric (weeks 8, 16, 28, 40, 51)</h2>
<table class="log"><tr><th>Skill</th><th style="width:16%">Score 1–5</th><th style="width:16%">Then</th><th>Next step</th></tr>{rub}</table>
</section>'''


def sources_section():
    return f'''<section class="chapter appendix" id="sources"><h1>Appendix F · Sources and communities</h1>
<p>Numbered citations in the text link here. Fret Science material (blog, videos, courses) is by Keith Martin. Its ideas are summarised and cited, not copied; watch the videos for the full explanations. Communities for feedback: the JustinGuitar Community and r/guitarlessons.</p>
{sources_html()}</section>'''
