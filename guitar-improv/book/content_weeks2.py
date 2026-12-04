from engine import *
from content_front import cite as c, viz
from content_weeks1 import week, part, A, MP

# ======================= PART II =======================
part('II', 'The whole neck', '9–16', f'''<p>The rectangle and stack repeat over five strings, and the G–B shift moves them. That gives five forms, and you need nothing else to cover the neck. In this part you join them, play horizontally along strings (where much of Asato’s single-string melody lives{c('wiki_asato')}), get the major pentatonic and blues scales "for free", and learn <b>target notes</b>: the notes that make a phrase fit the chord.</p>''')

week(9, 'Forms 3, 4 and 5',
 'play all five forms of A minor pentatonic and name the shapes in each.',
 f'''<p>Each new form starts on the next scale note on the low E string: Form 3 on D (4), Form 4 on E (5), Form 5 on G (♭7). Each form is still just rectangles and stacks: three strings in a row are a stack, two are a rectangle, and the G–B line shifts whatever crosses it. Fret Science’s claim is that knowing these two shapes, plus the shift, lets you rebuild every form instead of memorising five boxes.{c('fs_rect')}{c('fs_pent')}</p>
<table class="plan"><tr><th>Form</th><th>Starts on (low E)</th><th>Shapes, low E → high e</th><th>A minor frets</th></tr>
<tr><td>1</td><td>A (1)</td><td>R · S S S · R R</td><td>5–8</td></tr>
<tr><td>2</td><td>C (♭3)</td><td>S · R R · S S S</td><td>7–10</td></tr>
<tr><td>3</td><td>D (4)</td><td>S S S · R R · S</td><td>9/10–13</td></tr>
<tr><td>4</td><td>E (5)</td><td>R R · S S S · R</td><td>12–15</td></tr>
<tr><td>5</td><td>G (♭7)</td><td>S S · R R · S S</td><td>14/15–17 (also 2/3–5)</td></tr></table>''',
 viz('<b>Forms</b> · Key A · Scale 17 · step through Forms 3, 4, 5 with ▶ · View In position, then Rectangles only, then Stacks only.',
     '<b>Full neck</b> · Scale 17 · Color by form ✓ · show the chips one at a time, then two neighbours together.'),
 ['For each form: find the roots first, then play the form up and down at 60 bpm.',
  'Shape spotting: in each form, play only the rectangle(s), then only the stack.',
  'Root ladder: play every A on the neck from fret 0 to fret 17, using the forms as a map.'],
 'A minor groove: one chorus in each form. Stay in the form and make it musical, especially the unfamiliar ones.',
 ['All 5 forms from memory, starting from their roots.', 'You can name which strings are rectangle and which are stack in any form.'],
 review='Week 5: vibrato on long notes.',
 figs='<div class="figgrid">' + ''.join(draw_form(A, MP, j, 'deg', caption=f'Form {j+1}') for j in (2, 3, 4)) + '</div>')

week(10, 'Diagonal pathways',
 'play across three forms in one phrase, moving up the neck diagonally.',
 f'''<p>Boxes trap you in four frets. Real solos move. A <b>diagonal pathway</b> covers two or three notes per string and shifts up the neck as it climbs across the strings. Fret Science’s scale course includes diagonal pentatonic pathways,{c('fs_lessons')} and your visualizer has a <b>Diagonal</b> view for exactly this.</p>
<p>Shift with a <b>slide</b> on the 3-fret (rectangle) gaps, or by reaching for the next note on the same string, and keep the rhythm going while you move.</p>''',
 viz('<b>Forms</b> · Key A · Scale 17 · View <b>Diagonal</b> · Direction <b>Rising</b> · Band width <b>5</b> · Slope <b>2</b>. Step through the start forms with ▶.',
     'Try Slope 3 and Band width 4: a steeper path. Then Direction <b>Falling</b>.'),
 ['Play the Rising diagonal from Form 1, low E string to high e, then back down.',
  'Three notes per string: on each string play three pentatonic notes (the third one belongs to the next form), sliding up.',
  'Octave climb: start at A (low E, fret 5) and reach A (high e, fret 17) through the diagonal.'],
 'Over a groove: every phrase must use at least two forms. End high, on a bend with vibrato.',
 ['You can climb from fret 5 to fret 17 in time without stopping.', 'Your slides between forms are clean.'],
 review='Week 9: Forms 3 and 4.')

week(11, 'One string, two strings: horizontal melody',
 'improvise a melody on a single string, then on a pair of strings.',
 f'''<p>Singers don’t think in boxes. Playing along one string makes you hear <b>intervals</b> and <b>melody</b>, and it naturally adds slides. Asato is known for single-string melodies and slides.{c('wiki_asato')}{c('gw_asato')} Working on two strings at a time also shows you the rectangle–stack pattern moving horizontally.</p>''',
 viz('<b>Forms</b> · Key A · Scale 17 · View <b>One string</b> · String <b>3 (G)</b>, then 2 (B).',
     'View <b>Two strings</b> · Strings <b>3 &amp; 2 (G B)</b> · Labels Degrees. Notice the B string is one fret "behind" the pattern (the shift).'),
 ['Sing a 4-note phrase, then find it on the G string only.',
  'Play A minor pentatonic along the B string from fret 1 to 17 and back, sliding between the 3-fret gaps.',
  'On G and B strings only: make 5 phrases that travel at least 7 frets.'],
 'Slow groove: solo on <b>one string only</b> for a chorus, then on two strings. Slides everywhere. Make it sing.',
 ['You can play a song melody you know (e.g. "Happy Birthday") by ear on one string.', 'A one-string solo that sounds like a melody.'],
 review='Week 7: G–B shift, Forms 1–2 connection.')

week(12, 'Major pentatonic: same shapes, new home',
 'use the shapes you know to solo in a major key.',
 f'''<p>The major pentatonic is <b>1 2 3 5 6</b>. A minor pentatonic (A C D E G) and <b>C major pentatonic</b> (C D E G A) are the <b>same notes</b>. Only the home note changes. Fret Science teaches major and minor as the same rectangle-and-stack pattern with a different root,{c('fs_rect')} so you already know every major pentatonic shape.</p>
<p>In major, the rectangle holds <b>6 1 3 5</b> (a 6th chord) instead of 5 ♭7 1 ♭3.{c('fs_rect')} Major pentatonic sounds bright and sweet: country, soul and gospel. Mixing major and minor pentatonic over the same chord is a big part of the blues and soul vocabulary.</p>''',
 viz('<b>Forms</b> · Key <b>C</b> · Scale <b>18. Major pentatonic</b> · Form 2 · Labels Degrees. Compare with A minor pentatonic Form 1: same frets, different roots.',
     '<b>Full neck</b> · Key A · Scale <b>18</b> · Overlay <b>17. Minor pentatonic</b>: A major and A minor pentatonic on one neck.'),
 ['Play C major pentatonic in all 5 forms, landing on C. Then A major pentatonic (root A).',
  'Same frets, two keys: play Form 1 shape at fret 5 ending on A (sounds minor), then ending on C over a C major track.',
  'A major pentatonic rectangle at the 2nd fret: find the 6 1 3 5 pattern.'],
 'Over a <i>C major soul/pop</i> track: C major pentatonic only. Then over <i>A major blues</i>: alternate a phrase of A major pentatonic with one of A minor pentatonic.',
 ['You can switch between major and minor feel on purpose.', 'Major pentatonic in any key, from the root on the 6th or 5th string.'],
 review='Week 8: listen to your Part I solo again. What would you change now?',
 figs=draw_form('C', 'major pentatonic', 1, 'deg', caption='C major pentatonic, Form 2: the same frets as A minor Form 1, with C as the root.'))

week(13, 'Blues and hexatonic: one extra note',
 'add the blue note (♭5) and the 9th (2) to the pentatonic on purpose.',
 f'''<p>Adding <b>one</b> note to the pentatonic gives new colours:</p>
<ul><li><b>Minor blues</b> = minor pentatonic + <b>♭5</b> (E♭ in A). A passing tension note: slide or bend through it, don’t sit on it.{c('fs_blues')}</li>
<li><b>Minor hexatonic</b> = minor pentatonic + <b>2</b> (B in A). It sounds softer and more soulful, and is the first step towards Dorian.</li>
<li><b>Major blues</b> = major pentatonic + <b>♭3</b>: the "sweet-sour" slide from ♭3 to 3.</li></ul>
<p>Fret Science extends the rectangle and stack into blues and hexatonic scales,{c('fs_rect_v')} and your visualizer shows the blue note with an arrow when it falls just outside the form.</p>''',
 viz('<b>Forms</b> · Key A · Scale 17 · ✓ <b>Show blues note</b> (blue rings) · Forms 1–5.',
     'Scale <b>19. Minor blues</b> and <b>21. Minor hexatonic</b> · Form 1 · Labels Degrees.',
     '<b>Full neck</b> · Scale 17 · Overlay <b>21. Minor hexatonic</b>: every 2 (B) ringed.'),
 ['Blue note slides: in Form 1, slide D → E♭ → E on the A string and G string (frets 5 → 6 → 7 and 7 → 8 → 9).',
  'Major blues: in A, slide C to C♯ (♭3 → 3) and land on A.',
  'Hexatonic: add B (the 2) to Form 1. It sits on the low E string 7th fret, D string 9th fret, G string 4th fret and high e 7th fret. Play the form with them, up and down.'],
 'A minor blues backing (12-bar or vamp): minor blues scale, the ♭5 only as a passing note. Then a soul ballad in A minor: hexatonic.',
 ['You use the ♭5 as tension that resolves, not a resting note.', 'You can find the 2 in every form.'],
 review='Week 10: diagonal pathway.',
 figs=draw_form(A, MP, 0, 'deg', colour_scale='1 b3 4 b5 5 b7', caption='Form 1 plus the ♭5 (blue).'))

week(14, 'Target notes: land on the chord',
 'end phrases on chord tones (1, ♭3, 5) on purpose, inside every form.',
 f'''<p>Not all scale notes are equal. Fret Science ranks them in a <b>hierarchy</b>: the tonal centre (root) first, then the triad tones, then the other scale notes.{c('fs_hier')} The minor triad (1 ♭3 5) inside the pentatonic gives you <b>target notes</b>. Phrases that land on them sound "inside" the chord. The Improv 101 course teaches the same step: find the root, 3rd and 5th inside each rectangle and stack.{c('fs_improv')}</p>
<p>Method: (1) see the triad tones inside the form, (2) aim phrases at them, (3) land on strong beats.{c('aw_ct')}</p>''',
 viz('<b>Full neck</b> · Key A · Scale <b>17. Minor pentatonic</b> · Overlay <b>25. Minor triad</b> · Color by form ✓, show one form at a time. The rings are your targets.',
     '<b>Forms</b> · Key A · Scale <b>25. Minor triad</b> · View In position · Forms 1–5: the triad shapes alone.'),
 ['In each form: play only 1, ♭3, 5. Then add one passing note between targets.',
  '"Approach and land": play any 2–3 scale notes, then land on a target on beat 1.',
  'Say the degree of every note you land on, out loud, while improvising slowly.'],
 'Over an <i>Am</i> vamp: every phrase must end on 1, ♭3 or 5, and you say which one. Then over Am–Dm (switch to D, F, A for Dm).',
 ['You can show the Am triad notes in all 5 forms.', 'Over Am–Dm you can land on a chord tone of each chord.'],
 review='Week 11: one-string melody.',
 figs=draw_window(A, MP, 4, 9, 'deg', highlight={'1', 'b3', '5'}, caption='Form 1 region with the Am triad targets highlighted (1, ♭3, 5). Other notes are passing notes.'))

week(15, 'CAGED from triads',
 'see the chord shape (CAGED) that lives inside each pentatonic form.',
 f'''<p>Every pentatonic form contains one of the five open-chord shapes, C A G E D, moved up the neck. Fret Science teaches CAGED as triads first, then pentatonics around them, then modes.{c('fs_caged')} For A minor pentatonic: Form 1 = E shape, Form 2 = D shape, Form 3 = C shape, Form 4 = A shape, Form 5 = G shape. (v2 of your visualizer fixes the labels for Forms 2 and 3.)</p>
<p>This is the bridge between <b>chords</b> and <b>solos</b>: from a chord, you can play a lick in the form around it and come back. That’s the basis of the neo-soul "chord + fill" style in Part IV.</p>''',
 viz('<b>Forms</b> · Key A · Scale 17 · ✓ <b>Show CAGED chord (yellow rings)</b> · Forms 1–5. The title names the shape.',
     '<b>Chords</b> tab · View <b>Single chord</b> · Root A · Type <b>Minor</b>: the chord tones across the neck.'),
 ['In each form: strum the chord shape (yellow rings), then play a 4-note lick from the form, then strum again.',
  'Do the same in C major (major pentatonic, major CAGED shapes).'],
 'Over an Am groove: alternate one bar of chord (any CAGED shape) with one bar of lick from the form around it.',
 ['You can name the CAGED shape of each pentatonic form.', 'Chord–lick–chord in at least 3 forms without stopping the groove.'],
 review='Week 12: C major pentatonic.',
 figs=draw_form(A, MP, 0, 'deg', caged=[(0, 5), (1, 7), (2, 7), (3, 5), (4, 5), (5, 5)], caption='Form 1 with the Am chord, E shape (yellow rings).'))

week(16, 'Checkpoint: whole neck, two chords',
 'a 3-minute solo across all five forms over a two-chord progression, landing on chord tones.',
 f'''<p>Put Part II together over <b>Am – G – F – G</b> (a common minor-key loop, all chords from A natural minor). Use the minor pentatonic everywhere and land on chord tones when the chord changes: A/C/E for Am, G/B/D for G, F/A/C for F. (B and F aren’t in the pentatonic, so land on the notes the pentatonic does have, or bend to them: C to D over G, for example.)</p>''',
 viz('<b>Forms</b> · Scale <b>26. Major triad</b> · Key <b>G</b>, then Key <b>F</b> · View In position · Labels Note names · step through the forms: these are the targets for the G and F chords.', '<b>Full neck</b> · Key A · Scale 17 · Overlay <b>25. Minor triad</b>: the targets for Am.'),
 ['Map: for each chord, find one target note in each form.',
  'Play the progression slowly, landing on a target at each change. Then make phrases in between.'],
 'Record 3 minutes over an Am–G–F–G backing track (or Am–F–G). Use at least 4 forms.',
 ['Recorded. On playback, most changes land on a chord tone.', 'You moved across the neck naturally.'],
 review='Weeks 9–15.')

# ======================= PART III =======================
part('III', 'Chord tones, modes and harmony', '17–28', f'''<p>Now the theory starts paying off. You’ll learn intervals as shapes, how chords are built from a key, triads on small string sets (the core of neo-soul), seventh arpeggios, and the <b>modes</b> as "pentatonic + two colour notes" (the Fret Science view{c('fs_box')}). Then you’ll follow chord changes with chord tones and guide tones.</p>''')

week(17, 'Intervals: the decoder ring',
 'recognise and play every interval as a shape on two adjacent strings.',
 f'''<p>An <b>interval</b> is the distance between two notes. Every chord, scale and lick is built from intervals, and on guitar each interval is a fixed <b>shape</b> on a pair of strings. The shape moves one fret when it crosses the G–B boundary.{c('fs_geom')} Fret Science calls intervals "guitar’s secret decoder ring".</p>
<table class="plan"><tr><th>Interval</th><th>Semitones</th><th>Next string up (not G→B)</th><th>G → B</th></tr>
<tr><td>Minor 3rd (♭3)</td><td>3</td><td>2 frets back</td><td>1 fret back</td></tr>
<tr><td>Major 3rd (3)</td><td>4</td><td>1 fret back</td><td>same fret</td></tr>
<tr><td>Perfect 4th (4)</td><td>5</td><td>same fret</td><td>1 fret up</td></tr>
<tr><td>Tritone (♭5)</td><td>6</td><td>1 fret up</td><td>2 frets up</td></tr>
<tr><td>Perfect 5th (5)</td><td>7</td><td>2 frets up</td><td>3 frets up</td></tr>
<tr><td>Octave</td><td>12</td><td>2 strings up, 2 frets up (+1 if crossing G–B)</td><td></td></tr></table>''',
 viz('<b>Forms</b> · View <b>Two strings</b> · Strings 4 &amp; 3 (D G) · Scale <b>1. Ionian</b> · Labels Degrees. Find 3rds, 4ths and 5ths between the strings.',
     'Switch to Strings <b>3 &amp; 2 (G B)</b> and compare: every shape is one fret wider.'),
 ['From A (low E, 5th fret): play ♭3, 3, 4, 5 on the A string using the table. Then from D (A string, 5th fret) to the D string.',
  'Repeat from G (D string, 5th fret) to the B string: apply the shift.',
  'Ear: play two notes, sing them, name the interval.'],
 'Minor groove: solo with <b>wide intervals</b>, no two neighbouring scale notes in a row. You’ll hear melodies open up.',
 ['You can play any interval from the table on any string pair, including G–B.'],
 review='Week 14: target notes.')

week(18, 'The chords of a key',
 'build and play the seven chords of a major key, and use Roman numerals.',
 f'''<p>Stack every other note of the C major scale (C D E F G A B) and you get its chords. As 7th chords:</p>
<table class="plan"><tr><th>I</th><th>ii</th><th>iii</th><th>IV</th><th>V</th><th>vi</th><th>vii</th></tr>
<tr><td>Cmaj7</td><td>Dm7</td><td>Em7</td><td>Fmaj7</td><td>G7</td><td>Am7</td><td>Bm7♭5</td></tr></table>
<p>Roman numerals let you think in any key: ii–V–I in C is Dm7–G7–Cmaj7, in F it’s Gm7–C7–Fmaj7. Neo-soul and R&B rely on major 7, minor 7 and their extensions (9, 11, 13) on top of these same chords.</p>''',
 viz('<b>Chords</b> tab · View <b>This key · all chord types</b> · Root C. Then <b>Single chord</b> for Cmaj7, Dm7, Em7, Fmaj7, G7, Am7, and Bm7♭5 (new in v2).'),
 ['Strum I–ii–iii–IV–V–vi in C, one bar each, saying the numerals.',
  'Same in G and F (find the roots on the 6th/5th strings).'],
 'Over a I–vi–IV–V or IV–iii–ii–I backing in C: C major pentatonic; land on roots of each chord.',
 ['You can name the seven 7th chords of C, G and F.'],
 review='Week 17: interval shapes on G–B.',
 figs=chord_row([('Cmaj7', [None, 3, 5, 4, 5, 3], None, 0), ('Dm7', [None, 5, 7, 5, 6, 5], None, 2), ('Em7', [0, None, 0, 0, 0, None], None, 4), ('Fmaj7', [1, None, 2, 2, 1, None], None, 5), ('G7', [3, 2, 0, 0, 0, 1], None, 7), ('Am7', [5, None, 5, 5, 5, None], None, 9), ('Bm7♭5', [None, 2, 3, 2, 3, None], None, 11)]))

week(19, 'Triads on the top three strings',
 'play major and minor triads in all three inversions on G–B–e, anywhere on the neck.',
 f'''<p><b>Triads</b> on three adjacent strings are the essential neo-soul tool.{c('cp_triads')} They’re small, they fit over a band without getting muddy, and you can play them with embellishments. Each triad has three <b>inversions</b> (root, 3rd or 5th on the bottom). Fret Science teaches triad geometry the same way: three small shapes per string set.{c('fs_triad')}</p>''',
 viz('<b>Forms</b> · View <b>Three strings (triads)</b> (new in v2) · Strings <b>3 2 1 (G B e)</b> · Key C · Scale <b>26. Major triad</b> · Labels Degrees.',
     'Find the three shapes up the neck: 5-1-3, 1-3-5 and 3-5-1 (bottom to top). Then Scale <b>25. Minor triad</b>, Key A.'),
 ['C major triads on G B e: play the three inversions going up the neck, then down.',
  'Change a major triad to minor: lower the 3 by one fret.',
  'Through a progression: C – Am – F – G using the closest inversions (move as little as possible).'],
 'Over a slow C–Am–F–G track: play only triads on the top strings, one per chord, with rhythm. Then add one single note between them.',
 ['You can play C, F, G, Am and Dm triads in 3 inversions on G B e.'],
 review='Week 15: CAGED chord–lick–chord.',
 figs=draw_window('C', 'major triad', 0, 15, 'deg', strings=[3, 4, 5], caption='C major triad tones on G–B–e across the neck. Each group of three is one inversion.'))

week(20, 'Triads on D–G–B and moving through a key',
 'play the diatonic triads of C on D–G–B and connect them by step.',
 f'''<p>Same idea one string set lower. On D–G–B the G–B shift changes the shapes, so learn them separately. Then <b>harmonise the scale</b>: move a triad shape up through the key (C, Dm, Em, F, G, Am, B°). This "climbing triads" sound is all over soul and R&B fills.{c('pg_soul')}</p>''',
 viz('<b>Forms</b> · View <b>Three strings</b> · Strings <b>4 3 2 (D G B)</b> · Key C · Scale 26, then 25 with Key D, E, A.'),
 ['C major triads on D G B: three inversions.',
  'Harmonised C major on G B e: C, Dm, Em, F, G, Am, B°, all in one inversion, up and back.',
  'Pairs: alternate two neighbouring triads (C–Dm, F–G) with a groove.'],
 'Over a C major groove: phrases of single notes that end in a triad, or triads that slide into each other.',
 ['Harmonised C major in one inversion on two string sets.'],
 review='Week 13: blue-note slides.')

week(21, 'Seventh arpeggios',
 'play m7, maj7, 7 and m7♭5 arpeggios in one position and use them over their chords.',
 f'''<p>An <b>arpeggio</b> is a chord played one note at a time. You already know one: the <b>rectangle is an m7 arpeggio</b> (5 ♭7 1 ♭3). Fret Science builds arpeggios from the rectangle and stack,{c('fs_every')} and JustinGuitar ties the five arpeggio shapes to CAGED.{c('jg_arp')}</p>
<ul><li>m7 = 1 ♭3 5 ♭7 · maj7 = 1 3 5 7 · 7 = 1 3 5 ♭7 · m7♭5 = 1 ♭3 ♭5 ♭7.</li>
<li>Use arpeggios as <b>target maps</b>, not exercises: phrases built from them always fit the chord.</li></ul>''',
 viz('<b>Forms</b> · Key A · Scale <b>29. Minor seventh</b> · In position · Forms 1–4. Then Scale 28 (Major seventh), 27 (Dominant seventh), 33 (Half-diminished, new).',
     '<b>Full neck</b> · Scale 17 · Overlay <b>29. Minor seventh</b>: the arpeggio sits entirely inside the pentatonic.'),
 ['Am7, Cmaj7, G7, Bm7♭5 arpeggios around the 5th–8th frets: up and down, 60 bpm.',
  'Arpeggio + neighbour: play an arpeggio note, then the scale note above it, then back.'],
 'Over Am7–Dm7 (i–iv): Am7 arpeggio for Am7, Dm7 arpeggio for Dm7, then mix in the pentatonic.',
 ['Four arpeggio types in one position, from memory.'],
 review='Week 19: triad inversions on G B e.',
 figs=draw_form(A, 'm7', 0, 'deg', caption='Am7 arpeggio in the Form 1 area. Note the rectangle on the top strings.'))

week(22, 'Dorian: the neo-soul minor',
 'hear and use the Dorian ♮6 over a minor groove.',
 f'''<p>Fret Science’s key idea for modes: <b>a mode is a pentatonic plus two notes</b>. For minor modes, add the <b>2</b> and some kind of <b>6</b> to the minor pentatonic.{c('fs_box')}{c('fs_lessons')}</p>
<p><b>Dorian = minor pentatonic + 2 + ♮6</b> (1 2 ♭3 4 5 6 ♭7). The ♮6 (F♯ in A) is the bright, hopeful minor sound of a lot of soul, funk and neo-soul vamps, the one you hear over a minor 7, 9 or 11 chord. Play it over i–IV (Am7–D7 or Am9–D9) to hear the 6 match the D chord’s 3rd.</p>''',
 viz('<b>Full neck</b> · Key A · Scale <b>17. Minor pentatonic</b> · Overlay <b>2. Dorian</b>: the ringed dots that are not pentatonic dots are your 2 (B) and 6 (F♯).',
     '<b>Forms</b> · Key A · Scale <b>2. Dorian</b> · Form 1 · Labels Degrees · View <b>Notes per string</b> (3).'),
 ['In Form 1 of A minor pentatonic, add B and F♯ wherever they fall. Play up and down.',
  'Colour-note drill: phrase in pentatonic, end on the 6 (F♯) and let it ring. Hear the colour.',
  'Over Am7–D7: target F♯ on D7 (its 3rd).'],
 'Backing: <i>A Dorian groove</i> or <i>Am7 – D7 vamp</i>. Pentatonic base, and the 6 and 2 as colour on long notes.',
 ['You can point to every 2 and 6 in Forms 1–2.', 'Your solo makes the Dorian 6 audible.'],
 review='Week 18: chords of C major.',
 figs=draw_form(A, MP, 0, 'deg', colour_scale='dorian', caption='A minor pentatonic Form 1 + the two Dorian colour notes (blue): 2 (B) and 6 (F♯).'))

week(23, 'Aeolian and Phrygian: darker minors',
 'switch between Dorian, Aeolian and Phrygian by changing only the colour notes.',
 f'''<p>Same pentatonic, different colour notes:{c('fs_box')}</p>
<table class="plan"><tr><th>Mode</th><th>= minor pentatonic +</th><th>Sound</th></tr>
<tr><td>Dorian</td><td>2, ♮6</td><td>soulful, bright minor</td></tr>
<tr><td>Aeolian (natural minor)</td><td>2, ♭6</td><td>sad, ballad, rock</td></tr>
<tr><td>Phrygian</td><td>♭2, ♭6</td><td>dark, Spanish, metal</td></tr></table>''',
 viz('<b>Full neck</b> · Key A · Scale 17 · Overlay <b>6. Aeolian</b>, then <b>3. Phrygian</b>. Compare with Dorian (week 22).'),
 ['Play the same lick three times, changing only the 6 (F♯ → F) and then the 2 (B → B♭).',
  'Over an Am–F–G loop (Aeolian), land on F on the F chord.'],
 'Three short solos: Dorian vamp, Aeolian ballad (Am–F–G), Phrygian (A–B♭ vamp).',
 ['You can hear which mode a backing track is using.'],
 review='Week 20: harmonised triads.',
 figs=draw_form(A, MP, 0, 'deg', colour_scale='phrygian', caption='Form 1 + Phrygian colour notes (blue): ♭2 and ♭6.'))

week(24, 'Major modes: Ionian, Lydian, Mixolydian',
 'add 4/♯4 and 7/♭7 to the major pentatonic and hear the difference.',
 f'''<p>For major modes, add a <b>4</b> (or ♯4) and a <b>7</b> (or ♭7) to the major pentatonic:{c('fs_box')}</p>
<table class="plan"><tr><th>Mode</th><th>= major pentatonic +</th><th>Use over</th></tr>
<tr><td>Ionian (major)</td><td>4, 7</td><td>maj7 as I</td></tr>
<tr><td>Lydian</td><td>♯4, 7</td><td>maj7 as IV, dreamy maj7♯11</td></tr>
<tr><td>Mixolydian</td><td>4, ♭7</td><td>dominant 7, 9, 13: funk, blues, soul</td></tr></table>
<p>Lydian over Fmaj7 in C (the IV chord) is a lush neo-soul sound. Mixolydian is your dominant-chord home.</p>''',
 viz('<b>Full neck</b> · Key C · Scale <b>18. Major pentatonic</b> · Overlay <b>1. Ionian</b>, then <b>4. Lydian</b>, then <b>5. Mixolydian</b>.'),
 ['C major pentatonic in Form 1 area; add F and B (Ionian), then F♯ and B (Lydian), then F and B♭ (Mixolydian).',
  'Over Fmaj7, play F major pentatonic + B (♯4): Lydian.'],
 'Fmaj7 vamp (Lydian); then a G7 or <i>G Mixolydian funk</i> vamp.',
 ['You can build all three major modes from the major pentatonic in one form.'],
 review='Week 21: arpeggios.',
 figs=draw_form('C', 'major pentatonic', 1, 'deg', colour_scale='lydian', caption='C major pentatonic + the Lydian colour notes (blue): ♯4 and 7.'))

week(25, 'The hierarchy of notes and the 7 modes in the box',
 'choose notes by function: home, chord tones, colour, passing.',
 f'''<p>Fret Science’s hierarchy:{c('fs_hier')} <b>tonal centre</b>, then <b>triad tones</b>, then <b>characteristic notes</b> (the one or two notes that define the mode, like Dorian’s ♮6 or Lydian’s ♯4), then the rest. Land on the top of the hierarchy, and pass through or decorate with the rest.</p>
<p>The rectangle gives you a four-fret, two-string window onto all seven modes, plus the one note outside it: "break into the box".{c('fs_box')} Locrian (♭2, ♭5, ♭6), the darkest mode, completes the set and is used over m7♭5 chords.</p>''',
 viz('<b>Forms</b> · Key A · Scale 17 · View <b>Rectangles only</b> · Form 1. Then <b>Full neck</b> overlays: each of scales 1–7 with the same key, and spot which colour notes appear near the rectangle.'),
 ['For each mode of A (Dorian, Aeolian, Phrygian) and C (Ionian, Lydian, Mixolydian): one phrase that lands on the characteristic note.',
  'Write a "note hierarchy" card for Dorian: 1 · ♭3 5 · 6 · 2 4 ♭7.'],
 'Static one-chord vamps in three modes. Each solo must make its characteristic note obvious.',
 ['You can name the characteristic note of each mode.'],
 review='Week 16: Am–G–F–G solo.')

week(26, 'Changes I: ii–V–I and guide tones',
 'follow a ii–V–I by voice-leading 3rds and 7ths.',
 f'''<p>Over moving chords, the most important notes are the <b>3rd and 7th</b> of each chord: the <b>guide tones</b>. Teachers often start chord-change improvisation from them.{c('andersen')} In C: Dm7 (F, C) → G7 (B, F) → Cmaj7 (E, B). Each guide tone moves by a half step or stays put. That smooth movement is what makes a line "outline the changes".</p>
<p>Method: land on a chord tone on beat 1, and move toward the next chord’s tone a beat early.{c('aw_ct')}{c('jgb_arp')}</p>''',
 viz('<b>Chords</b> tab · Single chord · Dm7, G7, Cmaj7: look at the chord tones across the neck and find 3rds and 7ths near the 5th–8th frets.',
     '<b>Full neck</b> · Key C · Scale <b>1. Ionian</b> · Overlay <b>29. Minor seventh</b> with Key D (switch key per chord).'),
 ['Guide-tone line, whole notes: C → B → B, then F → F → E. Play both lines over the progression.',
  'Add one approach note before each guide tone (from a scale step above or a half step below).'],
 'ii–V–I in C backing track: half-note guide tones, then add pentatonic phrases (C major pentatonic) between landings.',
 ['You can play two guide-tone lines through ii–V–I in two positions.'],
 review='Week 22: Dorian 6.')

week(27, 'Changes II: the neo-soul loop',
 'solo over IV–iii–ii–I (Fmaj7–Em7–Dm7–Cmaj7), hitting a chord tone on each change.',
 f'''<p>Descending loops like <b>IVmaj7–iii7–ii7–Imaj7</b> (Fmaj7–Em7–Dm7–Cmaj7 in C) are typical neo-soul and R&B sounds. Every chord is in C major, so one scale (C major / A minor pentatonic + colour notes) covers it. Chord tones make it <i>sound</i> like you’re following:{c('gw_ct')}</p>
<ul><li>Fmaj7: A, E (3, 7) · Em7: G, D (♭3, ♭7) · Dm7: F, C · Cmaj7: E, B.</li></ul>''',
 viz('<b>Chords</b> tab · Single chord · Fmaj7, Em7, Dm7, Cmaj7. <b>Forms</b> · View Three strings · G B e: find each chord as a triad on top.'),
 ['Triads only: F – Em – Dm – C on G B e, nearest inversions.',
  'Arpeggio pass: Fmaj7, Em7, Dm7, Cmaj7 arpeggios in one position, one bar each.'],
 'IV–iii–ii–I loop backing: mix triads, arpeggio landings and A minor pentatonic phrases.',
 ['A chord tone lands on beat 1 of each bar, most of the time.'],
 review='Week 24: Lydian over Fmaj7.')

week(28, 'Checkpoint: inside the changes',
 'two recorded solos, one over a Dorian vamp and one over ii–V–I or IV–iii–ii–I, with clear chord-tone landings.',
 f'''<p>Part III is the theory backbone. Before moving on, prove you can (1) make a mode’s colour heard, and (2) follow changes. Compare with your week 8 and week 16 recordings. This is where improvising starts to sound like music.</p>''',
 viz('Self-test from memory: Forms 1–5, Dorian colour notes, triads on G B e, four arpeggio types.'),
 ['Write a one-page "map" of A minor/C major on the neck: forms, roots, triads, colour notes.'],
 'Record both solos. Post one for feedback.',
 ['Both recorded.', 'You can explain what you were targeting at three points in each solo.'],
 review='Weeks 17–27.')
