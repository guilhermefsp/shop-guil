from engine import *
from content_front import cite as c, viz, SRC
from content_weeks1 import week, part, A, MP

SRC['gt_asato'] = ('Guitar Techniques: Mateus Asato style lesson (Jan 2024)', 'https://www.pressreader.com/australia/guitar-techniques/20240110/282394109277384')

# ======================= PART IV =======================
part('IV', 'The neo-soul language', '29–40', f'''<p>This is the sound you came for. Neo-soul guitar mixes rhythm and lead: chords that turn into fills, fills that turn into chords. Guitar World describes Asato as a modern master of <b>combined rhythm and lead playing</b>, and his lessons start from double-stops, four-note flourishes, flowing slides and rippling wide intervals.{c('gw_asato')} His playing also leans on jazz influences, double-stops, single-string and chord slides, and a hybrid-picking fingerstyle approach.{c('wiki_asato')} Every week in this part adds one of those tools on top of what you already know: triads, CAGED, pentatonic forms and chord tones.</p>''')

week(29, 'Neo-soul chords',
 'play eight extended voicings and hear what each extension adds.',
 f'''<p>Neo-soul harmony mostly uses the diatonic chords from week 18 with <b>extensions</b>: 9ths, 11ths and 13ths stacked on 7th chords. They sound lush, not tense. Learn these movable shapes (the root is the orange dot):</p>
<ul class="tight"><li><b>m9</b> = 1 ♭3 ♭7 9 · <b>maj9</b> = 1 3 7 9 · <b>6/9</b> = 1 3 6 9 (5) · <b>m11</b> = 1 4 ♭7 ♭3 5</li>
<li><b>13</b> = 1 ♭7 3 13 · <b>7♯9</b> = 1 3 ♭7 ♯9 (the "Hendrix chord") · <b>m7♭5</b> · <b>dim7</b></li></ul>''',
 viz('<b>Chords</b> tab (v2) · View Single chord · Types <b>m9, maj9, 6/9, m11, 13, 7♯9, m7♭5, dim7</b> · try several roots. Press ▶ Play chord to hear each one.',
     'View <b>This chord type · all keys</b> with m9: the same shape, moved.'),
 ['Play each shape below and say its formula.',
  'Neo-soul ii–V–I in C: Dm9 – G13 – Cmaj9 (x5355x – 3x345x – x3243x).',
  'i–iv minor loop: Dm9 – Gm9 (Gm9 = Dm9 shape at fret 10).'],
 'Comp (play chords) over a slow drum loop for 5 minutes using only these voicings. Then improvise a phrase in the gap after each chord.',
 ['All 8 voicings from memory in two keys.'],
 review='Week 26: guide tones.',
 figs=chord_row([('Dm9', [None, 5, 3, 5, 5, None], None, 2), ('Cmaj9', [None, 3, 2, 4, 3, None], None, 0), ('C6/9', [None, 3, 2, 2, 3, 3], None, 0), ('Dm11', [None, 5, 5, 5, 6, 5], None, 2),
                 ('G13', [3, None, 3, 4, 5, None], None, 7), ('E7♯9', [None, 7, 6, 7, 8, None], None, 4), ('Bm7♭5', [None, 2, 3, 2, 3, None], None, 11), ('Cdim7', [None, 3, 4, 2, 4, None], None, 0)]))

week(30, 'Hendrix-style embellishments',
 'decorate triads on the top strings with hammer-ons and pull-offs, in time.',
 f'''<p>The classic soul and neo-soul rhythm sound: hold a triad shape and decorate it with hammer-ons and pull-offs from neighbouring scale notes. The hammer-on is a key neo-soul sound.{c('fc_neo')} It comes from Curtis Mayfield and Jimi Hendrix and runs through John Mayer, a major influence on Asato.{c('wiki_asato')}</p>
<p>The common moves: sus2→3 (hammer a whole step onto the 3rd), sus4→3 (pull off from the 4th), and 5→6→5 on the top string.</p>''',
 viz('<b>Forms</b> · View <b>Three strings</b> · G B e · Key C · Scale <b>1. Ionian</b> with ✓ Show other scale notes, then Scale <b>26. Major triad</b>: the neighbours around each triad are your embellishments.'),
 ['C triad (G5 B5 e3): hammer B3→5 (sus2→3), then e3→5→3 (5–6–5).',
  'F triad (G5 B6 e5): hammer B5→6 (a "7 to 1" approach).',
  'Do the same embellishments on Am (G5 B5 e5) and G (G4 B3 e3).'],
 'Over a slow C–Am–F–G soul groove: only embellished triads, no single-note solo. Aim for "rhythm guitar that sings".',
 ['Embellishments are in time and every note rings clearly.'],
 review='Week 19: triad inversions.',
 figs=tab('''e|-----3------3h5p3-----|-----5------------|
B|-3h5------------------|-5h6--------------|
G|-5--------------------|-5----------------|
    C triad, sus2→3, 5–6–5       F triad, 7→1''', 'Embellishments around C and F triads on the top strings.'))

week(31, 'Double-stops in 3rds',
 'play C major in diatonic 3rds on the G and B strings and slide between them.',
 f'''<p>A <b>double-stop</b> is two notes at once. Thirds and sixths are the sweetest and most common.{c('yam_ds')}{c('gw_ds')} Fret Science’s "Instant harmony: just add thirds" shows how to harmonise any scale in 3rds and 6ths.{c('fs_thirds')} Asato’s style uses double-stops all the time.{c('wiki_asato')}{c('gw_asato')}</p>
<p>On G and B, a <b>major 3rd is the same fret</b> and a minor 3rd is one fret lower on B (the G–B shift makes 3rds easy on this pair). Use the scale to decide which one you need.</p>''',
 viz('<b>Forms</b> · View <b>Two strings</b> · Strings <b>3 &amp; 2 (G B)</b> · Key C · Scale <b>1. Ionian</b> · Labels Degrees. Pair each G-string note with the scale note a 3rd above on B.'),
 ['Play the tab below up and down (C major in 3rds). Then add slides into each pair from one fret below.',
  'Same in A minor (Aeolian), then A Dorian (F♯ instead of F).',
  'Over an Am7 groove: Dorian 3rds on G–B in rhythm, sliding.'],
 'Over a C major or A minor soul groove: answer each single-note phrase with a double-stop phrase.',
 ['C major 3rds on G–B from memory, both directions.'],
 review='Week 22: Dorian colour notes.',
 figs=tab('''B|-5-6-8-10-12-13-15-17-|
G|-5-7-9-10-12-14-16-17-|
   C Dm Em F  G  Am B° C''', 'C major harmonised in diatonic 3rds on the G and B strings.'))

week(32, 'Double-stops in 6ths',
 'play 6ths on G and e (skipping B) and slide them, the classic soul move.',
 f'''<p>A 6th is a 3rd turned upside down. On <b>G and e</b> (skipping the B string) a <b>major 6th is the same fret</b> and a minor 6th is one fret lower on e. The same is true on <b>D and B</b>. Sliding 6ths are everywhere in soul and R&B,{c('pg_soul')}{c('pg_stops')} and they sound bigger than 3rds.</p>
<p>Pick the lower note and pluck the upper with your middle finger (preparation for hybrid picking, week 34), muting the B string with the underside of your fretting finger.</p>''',
 viz('<b>Full neck</b> · Key C · Scale <b>1. Ionian</b> · Labels Note names. For each note on the G string, find the note a 6th above on the high e string (same fret or one lower).'),
 ['Play the tab below (C major in 6ths on G and e).',
  'Same shapes on D and B strings.',
  'Slide into each 6th from one fret below (a chromatic slide), e.g. both strings at fret 4 sliding up to fret 5 (C and A).'],
 'Groove in C: 6ths only for a chorus, then mix 6ths, 3rds and single notes.',
 ['C major 6ths on G–e and D–B.'],
 review='Week 30: embellishments.',
 figs=tab('''e|-5-7-8-10-12-13-15-17-|
B|-x-x-x--x--x--x--x--x-|
G|-5-7-9-10-12-14-16-17-|''', 'C major in diatonic 6ths on the G and high e strings (B string muted).'))

week(33, 'Pentatonic double-stops and slides',
 'slide pentatonic 4ths on the B and e strings through A minor, Asato-style.',
 f'''<p>In the rectangle, the B and e strings at the <b>same fret</b> are a perfect 4th apart. In A minor pentatonic, the pairs at frets 3, 5, 8, 10 and 15 are all scale notes, so you can slide a two-note shape up and down the neck and stay in key. Flowing slides and double-stops are central to Asato’s soloing.{c('gw_asato')}{c('wiki_asato')}</p>''',
 viz('<b>Forms</b> · View <b>Two strings</b> · Strings <b>2 &amp; 1 (B e)</b> · Key A · Scale 17 · Labels Degrees: find the frets where both strings have a scale note.'),
 ['Play the tab below; then reverse it.',
  'Combine: single-note phrase in Form 1 → 4ths slide → resolve to A.',
  'Mix 3rds (G–B), 4ths (B–e) and 6ths (G–e) inside one phrase.'],
 'A minor or Am9 groove: double-stop-led solo. Single notes are the "seasoning".',
 ['Slides land in tune and in time.'],
 review='Week 31: 3rds.',
 figs=tab('''e|-3/5--8/10--8--5~--|
B|-3/5--8/10--8--5~--|''', 'Sliding 4ths on B and e: every pair is in A minor pentatonic.'))

week(34, 'Hybrid picking and fingerstyle',
 'play triads and double-stops with pick plus middle and ring fingers.',
 f'''<p><b>Hybrid picking</b> means holding the pick between thumb and index finger and plucking higher strings with the middle (and ring) fingers. It lets you play non-adjacent strings together (6ths, 10ths), pluck chords cleanly, and snap notes for a percussive attack. Asato developed his own fingerstyle method that relies heavily on hybrid picking.{c('wiki_asato')}</p>''',
 viz('<b>Forms</b> · View <b>Three strings</b> · G B e · Key C · Scale 26: the triads you will pluck.'),
 ['Triad pluck: pick on G, middle on B, ring on e. All together, then rolled (bottom to top).',
  '6ths (week 32): pick the G string and pluck the e string with your middle finger, together.',
  '"Snap": pluck the B string with the middle finger, pulling slightly away from the guitar for a funky attack.'],
 'Re-do week 30 and week 32 grooves with hybrid picking.',
 ['Triads and 6ths sound together, with no stray strings.'],
 review='Week 29: neo-soul voicings.')

week(35, 'Ghost notes and blending rhythm with lead',
 'keep the groove going between fills with muted, percussive strums.',
 f'''<p><b>Ghost notes</b> are muted strums or plucks: rhythm without pitch. They glue chords and fills together so the guitar never "stops" between ideas. Asato is described as a modern master of combined rhythm and lead playing.{c('gw_asato')}{c('gw_asato2')}</p>
<p>The fretting hand relaxes on the strings (no notes), and the picking hand keeps 16th-note motion, hitting only the accents.</p>''',
 viz('<b>Chords</b> tab: pick two chords for a loop (e.g. Dm9 → G13). <b>Forms</b> · Key D · Scale <b>2. Dorian</b>: the fill notes around Dm9.'),
 ['16th-note muted strumming at 70 bpm, accent beats 2 and 4.',
  'Chord, ghost notes, chord: Dm9 on beat 1, ghost notes, re-strike on the "and" of 2.',
  'Chord + fill: Dm9 for 2 beats, then a 2-beat Dorian fill, without losing the 16th-note motion.'],
 'Dm9–G13 loop (or any neo-soul loop): rhythm guitar with fills, no "solo" section. Record it.',
 ['A full minute where the groove never stops, with chords and fills mixed.'],
 review='Week 33: sliding 4ths.')

week(36, 'Chord-melody fills from CAGED',
 'play a chord, a lick from the shape around it, and land back on a chord tone.',
 f'''<p>This joins everything: the CAGED shape (week 15) shows you which pentatonic form surrounds a chord, so a fill can start and end <i>inside</i> the chord grip. Play the chord, lift one or two fingers, play 3–6 notes from the form, and land back on a chord tone.</p>''',
 viz('<b>Forms</b> · Key A · Scale 17 · ✓ Show CAGED chord · all five forms. Then Key C, Scale 18 (major pentatonic) · ✓ Show CAGED chord.'),
 ['For Am in each CAGED shape: chord → 4-note fill → chord.',
  'For Cmaj7 (A shape, 3rd fret): fill with C major pentatonic, Form 2 region.'],
 'Over a IV–iii–ii–I loop: chord on beat 1, fill on beats 3–4, every bar.',
 ['Fills come back to the chord in time.'],
 review='Week 27: chord tones over IV–iii–ii–I.')

week(37, 'Wide intervals and 10ths',
 'use string-skipping and 10ths to make lines that leap.',
 f'''<p>Guitar World’s lesson on Asato’s soloing includes <b>rippling wide intervals</b>.{c('gw_asato')} Wide intervals make lines sound modern and pianistic. A <b>10th</b> is an octave plus a 3rd. With hybrid picking, play the root on the A string and the 10th on the B string: a major 10th is 2 frets higher on B, a minor 10th 1 fret higher.</p>''',
 viz('<b>Forms</b> · Key A · Scale <b>38. Minor ninth</b> (new) · In position: wide-interval arpeggio shapes. Then Scale <b>37. Major ninth</b>, Key C.'),
 ['C major in 10ths (tab below), with pick + middle finger.',
  'String-skipping Am9 arpeggio (skip one string each time): A (low E 5) → G (D 5) → E (B 5) → B (high e 7).',
  'Octave displacement: take a phrase and move every other note up an octave.'],
 'Slow C major soul ballad: melody in 10ths, then single notes that leap.',
 ['10ths in time with clean muting of the D and G strings.'],
 review='Week 34: hybrid picking.',
 figs=tab('''B|-5--6--8--10--12--13-|
G|-x--x--x--x---x---x--|
D|-x--x--x--x---x---x--|
A|-3--5--7--8---10--12-|
   C  Dm Em F   G   Am''', 'Diatonic 10ths in C (A and B strings).'))

week(38, 'Arpeggio superimposition: the 9th sound',
 'create maj9 and m9 sounds by playing a different 7th arpeggio on top.',
 f'''<p>A great neo-soul trick: play a <b>7th arpeggio that starts on the 3rd of the chord</b>. The arpeggio adds the 9th without you having to think about it.</p>
<ul><li><b>Em7 over Cmaj7</b> (E G B D = 3 5 7 9) → Cmaj9 sound.</li>
<li><b>Cmaj7 over Am7</b> (C E G B = ♭3 5 ♭7 9) → Am9 sound.</li>
<li><b>Fmaj7 over Dm7</b> → Dm9.</li></ul>
<p>Rule: over a minor chord, play the maj7 arpeggio from its ♭3. Over a major chord, play the m7 arpeggio from its 3.</p>''',
 viz('<b>Full neck</b> · Key A · Scale <b>29. Minor seventh</b> · Overlay <b>38. Minor ninth</b>: the 9th is the one extra note.',
     '<b>Forms</b> · Key C · Scale <b>28. Major seventh</b> · In position: the Cmaj7 arpeggio that you will play over Am.'),
 ['Over an Am7 drone: Cmaj7 arpeggio, starting and ending on different notes each time.',
  'Over Cmaj7: Em7 arpeggio. Over Dm7: Fmaj7.'],
 'Over an Am9 or Dm9 vamp: build phrases from the superimposed arpeggio and resolve to chord tones.',
 ['You can name the superimposed arpeggio for any m7 or maj7 chord.'],
 review='Week 21: four arpeggios.')

week(39, 'Learning by ear: transcribe four bars',
 'learn one short phrase by ear from a neo-soul or Asato video.',
 f'''<p>Transcribing (learning phrases by ear) is how improvisers absorb a style. Pick one 2–4 bar phrase from a Mateus Asato video or any neo-soul guitarist you like. Slow it down (YouTube playback speed 0.5×), find the first note, then the next, then the rhythm. Then <b>analyse it</b> with the tools from this book: which form? which chord tones? double-stops? slides?</p>''',
 viz('Once you have the notes: <b>Forms</b> · find the scale and form they sit in · Labels Degrees. Write the degrees above your tab.'),
 ['Transcribe 4 bars (any notation: tab is fine).',
  'Play it along with the recording until the feel matches, including slides and vibrato.',
  'Move it to two other keys.'],
 'Improvise over a similar groove and quote the phrase once, varied.',
 ['You can play the phrase with the recording.', 'You know its degrees over the chord.'],
 review='Week 37: 10ths.')

week(40, 'Checkpoint: the neo-soul solo',
 'a 3-minute recording that mixes chords, double-stops, slides and single-note lines.',
 f'''<p>Put Part IV together. Over a IV–iii–ii–I or i–iv neo-soul loop, plan four "colours": (1) embellished triads, (2) 3rds/6ths/4ths double-stops, (3) single-note pentatonic plus chord-tone lines, (4) a climax with a bend or a wide interval. Keep the rhythm going with ghost notes.</p>''',
 viz('Self-test: Chords tab neo-soul types from memory; Three strings triads; Two strings double-stops.'),
 ['Plan the arc on paper, then improvise it (don’t write the notes).'],
 'Record and share in a community. Compare with weeks 8, 16 and 28.',
 ['Recorded and shared.', 'At least three of the four colours are clearly present.'],
 review='Weeks 29–39.')

# ======================= PART V =======================
part('V', 'Fusion colours', '41–52', f'''<p>Fusion players take tension from outside the key and resolve it. You’ll add harmonic and melodic minor, the altered and diminished sounds over dominant chords, then build technique (legato, sequences) for the fast bursts that sit inside Asato’s melodic playing ("lightning fast runs and tasty vibrato"{c('gw_asato3')}). The final weeks are about you: arranging whole solos, your tone, and recording. The Fret Science Improv 101 course also covers harmonic minor, melodic minor and Phrygian dominant at this stage.{c('fs_improv')}</p>''')

week(41, 'Harmonic minor and Phrygian dominant',
 'make the V7 chord in a minor key sound strong: E7 → Am.',
 f'''<p>In A minor the V chord is usually <b>E7</b>, borrowed from <b>A harmonic minor</b> (A B C D E F G♯). Over E7, the key change is <b>G → G♯</b> (G♯ is the 3rd of E7). Thought of from E, these notes are <b>E Phrygian dominant</b> (1 ♭2 3 4 5 ♭6 ♭7), the exotic sound of Spanish and Middle Eastern music, and of fusion.</p>
<p>Simple rule: <b>A minor pentatonic, but play G♯ instead of G over E7</b>, and resolve G♯ → A when Am returns.</p>''',
 viz('<b>Forms</b> · Key A · Scale <b>8. Harmonic minor</b> · Form 1 · Labels Degrees.',
     '<b>Full neck</b> · Key E · Scale <b>10. Phrygian dominant</b> · Overlay <b>27. Dominant seventh</b>: the E7 chord tones inside it.'),
 ['Over E7–Am: play E7 arpeggio (E G♯ B D) → land on A or C.',
  'Harmonic minor in Form 1 area, up and down: hear the gap F → G♯.'],
 'Backing: <i>Am – E7</i> or <i>Dm – E7 – Am</i>. Pentatonic over Am and Dm, G♯ and harmonic minor over E7.',
 ['Every E7 bar includes a G♯ that resolves.'],
 review='Week 23: Aeolian vs Phrygian.',
 figs=chord_row([('E7', [0, 2, 0, 1, 0, 0], None, 4), ('Am', [None, 0, 2, 2, 1, 0], None, 9)]) +
      draw_form(A, 'harmonic minor', 0, 'deg', caption='A harmonic minor, Form 1 (3 notes per string): the 7 (G♯) is the leading tone back to A.'))

week(42, 'Melodic minor',
 'use melodic minor and the minor-major pentatonic over minor 6 and minor(maj7) chords.',
 f'''<p><b>Melodic minor</b> (1 2 ♭3 4 5 6 7) is Dorian with a ♮7, or a major scale with a ♭3. It sounds sophisticated and "film noir" over Am6 or Am(maj7). Its modes give the main fusion dominant sounds (next weeks): <b>Lydian dominant</b> (4th mode) and <b>Altered</b> (7th mode).</p>
<p>The <b>minor-major pentatonic</b> (1 2 ♭3 5 6) in your visualizer is a five-note shortcut into the melodic minor sound.</p>''',
 viz('<b>Forms</b> · Key A · Scale <b>9. Melodic minor</b> · Form 1.',
     '<b>Full neck</b> · Key A · Scale <b>24. Minor-major pentatonic</b> · Overlay <b>9. Melodic minor</b>.',
     '<b>Chords</b> tab · Root A · Type <b>m6</b>.'),
 ['A melodic minor in one position, up and down.',
  'Minor-major pentatonic phrases over Am6.'],
 'Am6 or Am(maj7) vamp: melodic minor. Then switch to Am7 (Dorian) and back: hear the 7 vs ♭7.',
 ['You can hear and play the difference between Dorian and melodic minor.'],
 review='Week 38: superimposition.')

week(43, 'The altered dominant',
 'create maximum tension on V7 (E7alt) and resolve it to Am.',
 f'''<p>The <b>altered scale</b> (1 ♭9 ♯9 3 ♭5 ♭13 ♭7) keeps the 3rd and ♭7 of the dominant chord and alters everything else. It’s the most tense sound in tonal music, and the resolution feels great. Shortcut: <b>E altered = F melodic minor</b> (play melodic minor a half step above the dominant’s root).</p>
<p>v2 of your visualizer spells it 1 ♭2 ♭3 3 ♭5 ♭6 ♭7 so you can see the 3rd.</p>''',
 viz('<b>Forms</b> · Key E · Scale <b>13. Altered</b> · Labels Note names (E F G G♯ B♭ C D).',
     'Key F · Scale <b>9. Melodic minor</b>: the same notes.', '<b>Chords</b> tab · Root E · Type <b>7♯9</b>.'),
 ['Over E7♯9 → Am: play 4 notes of E altered, then resolve by a half step (F → E, B♭ → A, C → B or C, G♯ → A).',
  'One-bar licks: F melodic minor over E7alt, A minor pentatonic over Am.'],
 'Backing: <i>Dm7 – E7alt – Am</i> (or any minor ii–V–i). Altered only on the V chord.',
 ['Your tensions resolve by step on the next downbeat.'],
 review='Week 41: G♯ over E7.')

week(44, 'Diminished',
 'use the half-whole diminished scale and dim7 arpeggios over 7♭9 chords.',
 f'''<p>The <b>half-whole diminished</b> scale (1 ♭2 ♯2 3 ♯4 5 6 ♭7) fits 7♭9 chords. It’s symmetrical, so its shapes repeat every <b>3 frets</b>. Easiest way in: a <b>dim7 arpeggio from the ♭9</b>. Over E7, play F dim7 (F A♭ B D). That gives ♭9, 3, 5, ♭7, an E7♭9 sound.</p>''',
 viz('<b>Forms</b> · Key E · Scale <b>15. Diminished (half-whole)</b> · Form 1, then Form 3 (same shape, 3 frets up).',
     'Scale <b>34. Diminished seventh</b> (new) · Key F: the arpeggio.'),
 ['F dim7 arpeggio in four places on the neck, 3 frets apart.',
  'Over E7 → Am: F dim7 arpeggio down into A or C.'],
 'Minor ii–V–i (Bm7♭5 – E7♭9 – Am): diminished over the V.',
 ['You can play a dim7 arpeggio anywhere and move it by 3 frets.'],
 review='Week 35: ghost notes.')

week(45, 'Whole tone and Lydian dominant',
 'colour dominant chords with ♯11 and ♯5.',
 f'''<p>Two more dominant colours. <b>Lydian dominant</b> (1 2 3 ♯4 5 6 ♭7, the 4th mode of melodic minor) suits 7♯11 chords: bright, "floating" funk and fusion. <b>Whole tone</b> (only whole steps: 1 2 3 ♯4 ♯5 ♭7) suits 7♯5 and augmented chords: dreamy and unresolved. Like diminished, whole tone is symmetrical: its shape repeats every 2 frets.</p>''',
 viz('<b>Forms</b> · Key D · Scale <b>12. Lydian dominant</b>, then Key A · Scale 9 (same notes).', 'Key E · Scale <b>14. Whole tone</b>.'),
 ['D7 vamp: Mixolydian (week 24), then Lydian dominant (raise G to G♯).',
  'Whole tone over E7♯5 → Am.'],
 'D7 funk vamp: alternate Mixolydian and Lydian dominant phrases.',
 ['You can hear ♯11 vs 4 on a dominant chord.'],
 review='Week 42: melodic minor.')

week(46, 'Legato and three notes per string',
 'play fast, smooth runs with hammer-ons, pull-offs and slides.',
 f'''<p>Asato’s melodic playing is cut through with fast runs.{c('gw_asato3')} The smoothest way to play them is <b>legato</b>: pick once, then sound the other notes with hammer-ons, pull-offs and slides. <b>Three notes per string</b> patterns suit legato, so your visualizer’s <i>Notes per string</i> view is useful here.</p>
<p>Speed rule: clean at a slow tempo first, then add 5 bpm per day. A fast run only works inside a melodic phrase that has space either side.</p>''',
 viz('<b>Forms</b> · Key A · Scale <b>2. Dorian</b> · View <b>Notes per string</b> · Notes per string <b>3</b>. Then Scale 17 with Notes per string <b>3</b> (pentatonic, 3 per string = diagonal shapes).'),
 ['One string: pick, hammer, hammer (3 notes), then pick, pull, pull, descending.',
  'A Dorian 3nps run up 3 strings, legato. Metronome 60 → 100 over the week.',
  'Pentatonic 3nps legato run from Form 1 into Form 2.'],
 'In a slow groove: one fast legato burst per chorus, inside a melodic phrase, ending with vibrato.',
 ['Legato run clean at 90 bpm in 16ths.'],
 review='Week 43: altered resolutions.')

week(47, 'Sequences and pentatonic patterns',
 'play pentatonic sequences (groups of 3, 4 and 6) to build vocabulary and speed.',
 f'''<p>A <b>sequence</b> repeats a small pattern up the scale: e.g. groups of 3 (1-2-3, 2-3-4, 3-4-5…). Sequences build finger independence and give you ready-made fast phrases that still sound like the scale. Use them in short bursts.</p>''',
 viz('<b>Forms</b> · Key A · Scale 17 · Form 1 · Labels <b>None</b>. Play sequences without looking at labels.'),
 ['Groups of 3 ascending and descending in Form 1.', 'Groups of 4, then 6 (two beats of triplets).', 'Move each sequence across Forms 1–2.'],
 'Groove: one sequence burst per chorus, then a long held note with vibrato.',
 ['Groups of 3 and 4 at 80 bpm in 16ths, clean.'],
 review='Week 46: legato.')

week(48, 'Building a solo: the arc',
 'plan and perform a 2-chorus solo with a beginning, development and climax.',
 f'''<p>Great solos are built like stories. A common arc: <b>low and sparse</b> → <b>develop a motif</b> → <b>rise in register, density and dynamics</b> → <b>climax</b> (a high bend, a fast burst, a wide interval) → <b>resolve</b>. Leave space, and repeat ideas so the listener can follow.{c('pg_less')}</p>''',
 viz('Pick the scale(s) for your chosen track and look at the Full neck view: plan where on the neck each section of your solo will sit.'),
 ['Write the arc as 5 boxes on paper: register, density, technique for each.',
  'Improvise it 3 times; don’t repeat notes on purpose, repeat the <i>plan</i>.'],
 'Two choruses over any track from this book. Record.',
 ['A listener could hear where the climax is.'],
 review='Week 39: transcribed phrase.')

week(49, 'A whole song',
 'solo over a real song form with verse, chorus and possibly a key change.',
 f'''<p>Choose a neo-soul or R&B song you love that has a backing track. Map its <b>form</b> (verse, chorus, bridge), each section’s chords, and their key. Write a one-page chart with Roman numerals and target notes. Then practise each section’s colour separately before playing the whole song.</p>''',
 viz('For each section: <b>Chords</b> tab to check voicings, <b>Full neck</b> with the section’s key scale and an overlay of its main chord’s arpeggio.'),
 ['Make the chart.', 'Comp (chords + embellishments) through the whole song.', 'Solo one section at a time, then all.'],
 'The full song, chords and solo, recorded.',
 ['You don’t get lost in the form.'],
 review='Week 29: neo-soul voicings.')

week(50, 'Tone, touch and expression',
 'shape your sound: dynamics, picking position, harmonics, vibrato.',
 f'''<p>The neo-soul sound is mostly in the hands: a <b>clean tone</b>, dynamics, and expressive details. A Guitar Techniques lesson on Asato’s style points to clean tone, double-stops and <b>harmonics</b>.{c('gt_asato')} This week, explore:</p>
<ul class="tight"><li>Picking near the neck (warm) vs near the bridge (bright).</li><li>Pick vs fingers vs hybrid on the same phrase.</li><li>Natural harmonics at frets 12, 7, 5.</li><li>Vibrato width and speed as expression (slow and wide vs fast and narrow).</li><li>Volume: whisper and shout within one phrase.</li></ul>''',
 viz('<b>Forms</b> · Key A · Scale 17 · View One string: pick one melody and play it five ways (see list).'),
 ['Same 4-bar phrase, 5 ways: neck/bridge, pick/fingers, loud/soft, vibrato styles.',
  'Natural harmonics at fret 12 across all strings, then 7 and 5. Use one as a phrase ending.'],
 'A ballad-tempo solo where dynamics are the main event.',
 ['Your recording has clear loud and soft moments.'],
 review='Week 47: sequences.')

week(51, 'Performance week',
 'record three complete improvisations in different styles and assess them honestly.',
 f'''<p>Record: (1) a <b>minor groove</b> (pentatonic, Dorian), (2) a <b>neo-soul loop</b> (chords, double-stops, fills), (3) a <b>minor ii–V–i or song</b> (harmonic minor, altered). Use the rubric in the appendix. Then share at least one in a community.{c('jgc')}{c('rgl')}</p>''',
 viz('No lab. Play from memory.'),
 ['Warm up with your weakest week.', 'Record each track three times and keep the best.'],
 'All three recordings.',
 ['Rubric filled in for each.', 'Shared at least one.'],
 review='Week 8: your first solo. Listen to how far you’ve come.')

week(52, 'Review and your next year',
 'diagnose your strengths and gaps and plan the next 12 months.',
 f'''<p>Look back at your practice log and recordings from weeks 8, 16, 28, 40 and 51. Which skills come out naturally when you improvise, and which only when you think? The ones you have to think about are next year’s focus. Suggested directions: deeper Asato transcription, jazz standards (ii–V–I in all keys), composition, or the Fret Science <i>Complete Scale Fluency</i> material for every scale everywhere.{c('fs_every')}</p>''',
 viz('Make a "visualizer exam": 20 random settings (key, scale, form, view). Can you play each one before looking?'),
 ['Rate yourself 1–5 on each Part I–V skill.', 'Pick 3 goals for next year, each with a weekly practice item.'],
 'Improvise freely for 20 minutes over anything. Enjoy it, because that’s the point.',
 ['Next year’s plan is written.'],
 review='Everything.')
