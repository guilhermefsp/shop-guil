"""v2 additions: a per-week Skills box and a parallel Blues track, plus the blues chapter and appendix pages."""
from engine import *
from content_front import cite as c, SRC

SRC.update({
    'jg_12bar': ('JustinGuitar: 12 bar blues progressions', 'https://justinguitar.com/guitar-lessons/12-bar-blues-progressions-bg-1303'),
    'jg_turn': ('JustinGuitar: Blues turnarounds (last 2 bars)', 'https://justinguitar.com/guitar-lessons/blues-turnarounds-last-2-bars-bl-209'),
    'gp_blues': ('Guitar Player: How to play the blues: chords, patterns and fills for major and minor blues', 'https://www.guitarplayer.com/lessons/how-to-play-the-blues-chords-patterns-and-fills-for-major-and-minor-blues'),
    'tf_turn': ('TrueFire (Andy Ellis): 12 essential blues turnarounds', 'https://blog.truefire.com/guitar-lessons/12-essential-blues-turnarounds'),
    'bgi_12': ('Blues Guitar Institute: Twelve-bar blues quick guide', 'https://www.bluesguitarinstitute.com/twelve-bar-blues-quick-guide'),
    'gw_bbbox': ('Guitar World: The B.B. box, B.B. King’s trademark solo shape', 'https://www.guitarworld.com/lessons/bb-king-lesson-soloing-movable-bb-box'),
    'pg_bbbox': ('Premier Guitar: Deep Blues, the B.B. King box', 'https://www.premierguitar.com/deep-blues-the-b-b-king-box'),
    'hb_bbbox': ('Happy Bluesman: B.B. King box introduction', 'https://happybluesman.com/lessons/bbboxintro/'),
    'pmt_bb': ('PMT: B.B. King guitar lesson, 7 techniques', 'https://www.pmtonline.co.uk/blog/bb-king-guitar-lesson-7-bb-king-techniques-playing-habits/'),
    'pg_res': ('Premier Guitar: Beyond Blues, "You say you want a resolution"', 'https://www.premierguitar.com/articles/21073-beyond-blues-you-say-you-want-a-resolution'),
    'pg_changes': ('Premier Guitar: Blues guitar, playing the changes', 'https://www.premierguitar.com/lessons/blues/blues-guitar-playing-the-changes'),
    'fj_mixo': ('Fretjam: Mixolydian blues', 'https://www.fretjam.com/mixolydian-blues.html'),
    'pg_modal': ('Premier Guitar: Deep Blues, modal blues', 'https://www.premierguitar.com/lessons/deep-blues-modal-blues'),
    'pg_lyddom': ('Premier Guitar: Beyond Blues, Lydian dominant domination', 'https://www.premierguitar.com/articles/Beyond_Blues_Lydian_Dominant_Domination'),
    'gp_licks': ('Guitar Player: 12 killer blues licks you must know', 'https://www.guitarplayer.com/technique/12-killer-blues-licks-you-must-know'),
})

# ---------------------------------------------------------------- skills
SKILLS = {
 1: ['<b>Steady pulse</b>: tap your foot on every beat while you play; if the foot stops, you stopped listening.', '<b>Fretting</b>: fingertips just behind the fret wire, light pressure, thumb relaxed behind the neck.', '<b>Ear</b>: sing each phrase before or after you play it.'],
 2: ['<b>Alternate picking</b> (down-up-down-up), even volume on both directions.', '<b>Whole-step bend</b> with 2–3 fingers pushing together, wrist rotating like turning a key.', '<b>Pitch matching</b>: hear the target, then bend until the bend and the target sound like one note.'],
 3: ['<b>One finger per fret</b> in the position (index = 5th fret, ring = 7th, pinky = 8th).', '<b>Muting</b>: the fretting hand’s spare fingers lightly touch strings you’re not playing.', '<b>String crossing</b> without looking at the picking hand.'],
 4: ['<b>Subdivisions</b> with a metronome: quarters, 8ths, triplets, 16ths.', '<b>Counting aloud</b> ("1 & 2 &") while playing simple rhythms.', '<b>Recording yourself</b> with your phone and listening back critically.'],
 5: ['<b>Bend types</b>: half, whole, pre-bend and release.', '<b>Vibrato</b>: even width and speed, from the wrist, not the fingers alone.', '<b>Slides</b>: keep pressure the whole way; arrive exactly in time.', '<b>Palm muting</b> with the picking hand (for chunky rhythm and quiet strings).'],
 6: ['<b>Note memory</b>: natural notes on strings 6 and 5 in under 3 s.', '<b>Reading</b>: the Play tab trains staff reading as a bonus.', '<b>Octave shapes</b> as a navigation tool.'],
 7: ['<b>Position shifting</b>: move the whole hand, using slides as the "vehicle".', '<b>Visual memory</b>: play a form, close your eyes, play it again.'],
 8: ['<b>Performing under the red light</b>: keep playing through mistakes.', '<b>Self-critique</b>: two strengths and one fix per recording.'],
 9: ['<b>Four-fret span</b> stretches (gently) as a warm-up.', '<b>Root finding</b>: in any form, find all roots first.'],
 10: ['<b>Economy of motion</b>: fingers hover close to the strings when shifting.', '<b>Smooth shifts</b> on the 3-fret (rectangle) gaps.'],
 11: ['<b>Playing by ear</b>: simple melodies on one string.', '<b>Sing-and-play</b> (unison) improvisation for 2 minutes.'],
 12: ['<b>Ear</b>: tell major from minor sound in under a second.', '<b>Transposition</b>: any idea, any key.'],
 13: ['<b>Chromatic passing notes</b> in time.', '<b>Quarter-tone "curl"</b>: a tiny bend on the ♭3 toward the 3 (blues inflection).'],
 14: ['<b>Ear</b>: recognise 1, 3 and 5 against a drone.', '<b>Landing on the downbeat</b>: phrases that resolve on beat 1.'],
 15: ['<b>Barre chords</b> (E and A shapes) with clean strings.', '<b>Chord changes</b> on beat 1 without gaps.'],
 16: ['<b>Form awareness</b>: always know which bar you are in (count the 12 bars).', '<b>Listening to the band</b>: follow the bass line.'],
 17: ['<b>Interval ear training</b>: sing m3, M3, 4, 5, octave.', '<b>Interval shapes</b> on every string pair.'],
 18: ['<b>Comping rhythm</b>: strum patterns in straight and swing feel.', '<b>Roman-numeral thinking</b>: transpose a progression instantly.'],
 19: ['<b>Small chord grips</b>: triads fingered with minimum effort.', '<b>Rolled vs struck</b> chords; muting the unused strings.'],
 20: ['<b>Voice leading</b>: move between chords with the smallest finger motion.'],
 21: ['<b>Finger rolling</b> for same-fret notes on adjacent strings.', '<b>Economy picking</b> (slowly) for arpeggios.'],
 22: ['<b>Ear</b>: hear the Dorian 6 over a minor chord.', '<b>Sustain</b>: let colour notes ring with vibrato.'],
 23: ['<b>Mode recognition</b> by ear: Dorian, Aeolian, Phrygian.'],
 24: ['<b>Ear</b>: hear Mixolydian ♭7 and Lydian ♯4.'],
 25: ['<b>Intentional phrasing</b>: decide the landing note before you start the phrase.'],
 26: ['<b>Anticipation</b>: arrive at the next chord’s tone a beat early.', '<b>Guide-tone lines</b> in half notes.'],
 27: ['<b>Chord tracking</b>: always know the current chord without looking.'],
 28: ['<b>Recording analysis</b>: mark every chord change you hit or missed.'],
 29: ['<b>Extended chord grips</b>; finger independence; muting inside chords.'],
 30: ['<b>Hammer-on/pull-off strength</b> and timing while holding a chord.'],
 31: ['<b>Double-stop fingering</b> (one-finger barre vs two fingers) and sliding pairs in tune.'],
 32: ['<b>Skipped-string muting</b>; pick + middle finger together.'],
 33: ['<b>Rhythmic double-stops</b> (Chuck Berry style); accurate double-stop slides.'],
 34: ['<b>Hybrid picking</b>: pick + middle + ring; finger "snaps".'],
 35: ['<b>16th-note strumming motion</b> that never stops; muting with the fretting hand.'],
 36: ['<b>Rhythm↔lead switching</b> without losing time.'],
 37: ['<b>String skipping</b>; <b>octaves</b> with the in-between string muted.'],
 38: ['<b>Superimposition thinking</b>: name the arpeggio to play over any chord in 2 s.'],
 39: ['<b>Transcription</b> by ear with slow-down tools; copying the feel, not just the notes.'],
 40: ['<b>Performance</b> and sharing for feedback.'],
 41: ['<b>Ear</b>: hear the leading tone (7) pulling to the root.'],
 42: ['<b>Ear</b>: ♮7 vs ♭7 in a minor key.'],
 43: ['<b>Tension timing</b>: resolve on the downbeat of the next chord.'],
 44: ['<b>Symmetrical shifting</b>: move a shape by 3 frets and keep playing.'],
 45: ['<b>Ear</b>: the ♯11 colour on a dominant chord.'],
 46: ['<b>Legato</b>: strong hammer-ons and pull-offs; 3-notes-per-string stretches.', '<b>Speed building</b>: +5 bpm only when clean.'],
 47: ['<b>Sequencing</b> patterns; picking/legato coordination.'],
 48: ['<b>Dynamics</b> and <b>pacing</b> across a whole solo.'],
 49: ['<b>Chart reading</b> and song-form memory.'],
 50: ['<b>Tone shaping</b>: picking position, attack, volume knob; <b>harmonics</b>.'],
 51: ['<b>Recording quality</b>: levels, tone, clean takes.'],
 52: ['<b>Self-assessment</b> and planning.'],
}

# ---------------------------------------------------------------- blues track (one per week)
BB_BOX = lambda: draw_dots([(3, 11, '6', 'tone'), (4, 10, '1', 'root'), (4, 12, '2', 'tone'), (4, 13, '♭3', 'tone'), (5, 10, '4', 'tone'), (5, 12, '5', 'tone')], 9, 14,
                           caption='The B.B. King box in A (frets 10–13, top three strings), mixing major (2, 6) and minor (♭3) notes.')

BLUES = {
 1: lambda: f'Put on a <i>slow blues shuffle in A</i>. Same three notes (A C D), same call-and-response idea. Start counting the <b>12 bars</b> of the form under your breath (see the blues chapter).',
 2: lambda: 'Over a 12-bar in A: bend <b>♭7→1</b> (B string, fret 8) over the A7 chord and <b>♭3→4</b> (high e, fret 8) over the D7 chord. Hold every bend with vibrato.',
 3: lambda: 'Learn the <b>boogie shuffle riff</b> (blues chapter) for A7, D7 and E7 and play the whole 12-bar form as rhythm guitar. Then solo in Form 1 over a backing track.',
 4: lambda: f'Play everything this week with a <b>shuffle feel</b> (long-short 8ths).{c("gp_blues")} Alternate one chorus of straight 8ths with one of shuffle 8ths and feel the difference.',
 5: lambda: 'Blues inflection: <b>curl</b> the ♭3 (C) a quarter-tone sharp on every long C. Practise a slow bend to the root with wide vibrato, then the same bend held for a whole bar.',
 6: lambda: 'Find the I, IV and V roots for blues in <b>A, E, G and C</b>. Shortcut: with the I root on string 6, the IV is the same fret on string 5 and the V is two frets higher on string 5.',
 7: lambda: f'Learn the <b>quick change</b> (IV7 in bar 2).{c("bgi_12")} Solo over a quick-change 12-bar using Forms 1 and 2.',
 8: lambda: 'Add a second recording: <b>3 choruses of a 12-bar blues in A</b>, with the motif, space and bends from Part I.',
 9: lambda: 'Blues in <b>E</b>: Form 1 of E minor pentatonic is the open position (frets 0–3), the classic blues key. Repeat this week’s forms in E.',
 10: lambda: f'Learn a <b>turnaround</b> (bars 11–12):{c("jg_turn")}{c("tf_turn")} keep the high A ringing (high e, fret 5) while the G string walks down 8-7-6-5, then hit E7. Use it to end every chorus.',
 11: lambda: 'Play "vocal" blues lines on the G and B strings only: slides, bends and vibrato, as if you were singing the blues.',
 12: lambda: f'<b>Major over the I, minor over the IV</b>: play A major pentatonic over A7 and A minor pentatonic over D7.{c("pg_changes")} This one switch makes a 12-bar sound "pro".',
 13: lambda: f'Learn the <b>B.B. King box</b> (below), played mainly on the top three strings. It mixes major and minor pentatonic notes.{c("gw_bbbox")}{c("hb_bbbox")}{c("pmt_bb")} Use it for "sweet" call-and-response phrases over the I chord.' + BB_BOX(),
 14: lambda: 'Land on the <b>3rd of each chord</b>: C♯ over A7, F♯ over D7, G♯ over E7. These are the notes the minor pentatonic doesn’t have, which is exactly why they sound like you’re following the changes.',
 15: lambda: 'Learn the dominant 7th CAGED shapes for A7, D7 and E7 (Chords tab, type 7). Play licks around each one, then a 12-bar comping in one area of the neck.',
 16: lambda: 'Checkpoint: <b>5 choruses of a 12-bar in A</b>: major over I, minor over IV, 3rds on the changes, a turnaround at the end of each chorus.',
 17: lambda: f'The blues resolution <b>♭7 → 3</b>: over E7 → A7, play D (♭7 of E7) and resolve it down a half step to C♯ (3 of A7).{c("pg_res")}',
 18: lambda: 'Blues breaks the key rules: <b>I7, IV7 and V7 are all dominant 7th chords</b>. Learn the 9th voicings (A9, D9, E9) from the blues chapter and comp a funky 12-bar.',
 19: lambda: 'Shuffle comping with <b>triads on the top strings</b>: A and D triads (G B e) alternating in the I-chord bars, the "IV-over-I" sound.',
 20: lambda: 'Climbing triads in blues: A – Bm – C♯m – D (G B e) as a fill at the end of a 12-bar.',
 21: lambda: f'Play <b>A7, D7 and E7 arpeggios</b> in the 5th-fret area, then land on chord tones on each change.{c("fj_mixo")}',
 22: lambda: '<b>Minor blues</b> (Am7 – Dm7 – E7; blues chapter): Dorian over the i and iv chords, minor pentatonic as the backbone.',
 23: lambda: 'Minor blues with the <b>♭VI7–V7</b> ending (F7 – E7 in bars 9–10): target A (3 of F7) and G♯ (3 of E7).',
 24: lambda: f'<b>Mixolydian per chord</b>: A Mixolydian over A7, D Mixolydian over D7, E Mixolydian over E7. Each mode contains its dominant 7th chord.{c("fj_mixo")}{c("pg_changes")}',
 25: lambda: f'<b>Modal blues</b>: a one-chord (A7) blues vamp. Make Mixolydian’s ♭7 and the blues ♭3 both heard.{c("pg_modal")}',
 26: lambda: '<b>Jazz blues</b> (blues chapter): the ii–V in bars 9–10 (Bm7–E7) and 12 (Bm7–E7). Use this week’s guide tones there.',
 27: lambda: '<b>Slow blues in 12/8</b>: fewer notes, bigger bends, more space. Let one note last a whole bar.',
 28: lambda: 'Third recording: a <b>jazz blues</b> or <b>slow blues</b>, with chord-tone landings on every change.',
 29: lambda: 'Extended blues chords: <b>A9, D9, E9</b> and the <b>7♯9</b> (Hendrix chord) on the V. Comp a 12-bar using only 9th chords.',
 30: lambda: 'Texas-style shuffle comping: A7 triad shapes with hammer-ons (sus4→3, 5→6→5) in the I bars.',
 31: lambda: 'Mixolydian <b>3rds over A7</b> on G and B strings (A Mixolydian = D major notes): slide pairs into the chord tones.',
 32: lambda: 'Soul-blues <b>6ths</b>: 6ths moving between A7 and D7 bars (G and e strings).',
 33: lambda: '<b>Chuck Berry-style double-stops</b>: B and e strings at the same fret (frets 5 and 8 in A), rhythmic, repeated, with a slide in.',
 34: lambda: '<b>Fingerstyle blues</b> in E: thumb on a steady low E bass, fingers playing minor pentatonic melody on the top strings.',
 35: lambda: 'Funky blues: muted 16ths with <b>9th chord</b> stabs (A9, D9, E9).',
 36: lambda: '<b>Vocal call-and-response</b>: in a 12-bar, chord in bar 1, lick in bar 2 (the "answer"), like singer and guitar.',
 37: lambda: '<b>Octaves</b> in a blues: play a melody in octaves (string-skipped) over a shuffle.',
 38: lambda: '<b>Minor pentatonic from the 5th</b> over a dominant: E minor pentatonic over A7 gives 5, ♭7, 1, 9, 11, a smooth 9th sound.',
 39: lambda: 'Transcribe <b>one blues phrase</b> from a B.B. King, Albert King or Stevie Ray Vaughan solo (any one you love), plus your neo-soul phrase.',
 40: lambda: 'Blues version of the checkpoint: a slow blues mixing double-stops, B.B. box, 9th chords and fills.',
 41: lambda: 'Minor blues with <b>E7</b>: harmonic minor’s G♯ over the V chord, resolving to A.',
 42: lambda: 'Minor blues with an <b>Am6</b> i chord: melodic minor colour.',
 43: lambda: 'Jazz blues: <b>E7alt</b> in bar 12 resolving to A7.',
 44: lambda: 'Jazz blues bar 6: <b>D♯dim7</b> (diminished arpeggio) between D7 and A7.',
 45: lambda: f'<b>Lydian dominant over the IV7</b> (D7♯11 sound) in a blues.{c("pg_lyddom")}',
 46: lambda: '<b>Pentatonic legato</b> runs in a blues: fast burst, then a big bend.',
 47: lambda: f'<b>Repeating licks</b> (a blues device): repeat a short pentatonic sequence across a bar line.{c("gp_licks")}',
 48: lambda: 'Plan a <b>3-chorus blues solo</b>: chorus 1 low and sparse, 2 mid-neck and developing, 3 high with the climax.',
 49: lambda: 'Learn a <b>blues standard</b> (any 12-bar you like) with intro, chorus, solo choruses and ending.',
 50: lambda: '<b>Blues tone</b>: light overdrive and volume-knob control (clean when soft, crunchy when you dig in).',
 51: lambda: 'Add a <b>fourth recording</b>: a 12-bar blues (3+ choruses).',
 52: lambda: 'Plan next year’s blues: more standards, slide, deeper B.B./Albert/Freddie King study.',
}


def blues_chapter():
    form = ''.join(f'<td><b>{x}</b></td>' for x in ['A7', 'A7 (or D7)', 'A7', 'A7', 'D7', 'D7', 'A7', 'A7', 'E7', 'D7', 'A7', 'E7'])
    return f'''
<section class="chapter" id="blues">
<h1>The blues track</h1>
<p class="lead">Blues and neo-soul are related: the minor pentatonic, the bends, the vibrato and the double-stops all come from the blues, through players like Hendrix and John Mayer (one of Mateus Asato’s main influences{c('wiki_asato')}). This book runs a <b>blues track</b> alongside the main lessons. Each week ends with a <b>Blues track</b> box that applies that week’s idea to the blues.</p>
<p><b>How to fit it in:</b> alternate days. On odd days, do the Improvise task with the neo-soul/fusion backing track. On even days, do it with the blues task. Theory, Visualizer lab, Skills and Exercises stay the same.</p>

<h2>The 12-bar blues</h2>
<p>The 12-bar blues uses three dominant 7th chords: <b>I7, IV7, V7</b> (in A: A7, D7, E7). Bar 2 can use the IV chord (the <b>quick change</b>), and the last two bars are the <b>turnaround</b> that leads back to bar 1.{c('jg_12bar')}{c('bgi_12')}{c('jg_turn')}</p>
<table class="plan bar12"><tr><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th><th>7</th><th>8</th><th>9</th><th>10</th><th>11</th><th>12</th></tr><tr>{form}</tr></table>
<p><b>Shuffle feel:</b> blues 8th notes are usually "swung": long-short, like the first and last notes of a triplet.{c('gp_blues')} Shuffle any exercise in this book and it sounds bluesier.</p>

<h3>Boogie shuffle riff (A7, rhythm guitar)</h3>''' + tab('''D|-2-2-4-4-2-2-4-4-|      for D7: same on G (2/4) over open D
A|-0-0-0-0-0-0-0-0-|      for E7: same on A (2/4) over open E''', 'Play as shuffle 8ths. Each chord moves the same two-string shape to its own root string.') + '''
<h3>Blues chords</h3>''' + chord_row([('A7', [None, 0, 2, 0, 2, 0], None, 9), ('D7', [None, None, 0, 2, 1, 2], None, 2), ('E7', [0, 2, 0, 1, 0, 0], None, 4), ('A7 barre', [5, 7, 5, 6, 5, 5], None, 9),
                                     ('A9', [5, 7, 5, 6, 5, 7], None, 9), ('D9', [None, 5, 4, 5, 5, 5], None, 2), ('E9', [None, 7, 6, 7, 7, 7], None, 4), ('E7♯9', [None, 7, 6, 7, 8, None], None, 4)]) + f'''
<h2>Three blues forms to learn</h2>
<table class="plan"><tr><th>Form</th><th>Bars 1–12 (in A)</th><th>Weeks</th></tr>
<tr><td>Major 12-bar (quick change)</td><td>A7 | D7 | A7 | A7 | D7 | D7 | A7 | A7 | E7 | D7 | A7 | E7</td><td>1–21</td></tr>
<tr><td>Minor blues</td><td>Am7 | Dm7 | Am7 | Am7 | Dm7 | Dm7 | Am7 | Am7 | F7 | E7 | Am7 | E7</td><td>22–23, 41–42</td></tr>
<tr><td>Jazz blues</td><td>A7 | D7 | A7 | Em7 A7 | D7 | D♯dim7 | A7 | F♯7 | Bm7 | E7 | A7 F♯7 | Bm7 E7</td><td>26, 43–44</td></tr></table>

<h2>What to play over a blues</h2>
<ul>
<li><b>Minor pentatonic / blues scale</b> over everything: the classic raw sound (Part I).</li>
<li><b>Major pentatonic over the I7, minor over the IV7</b> (weeks 12–13), and the <b>B.B. King box</b>, which mixes both.{c('gw_bbbox')}{c('pmt_bb')}</li>
<li><b>Chord tones</b>: the 3rd of each chord (C♯, F♯, G♯ in A), then guide tones and the ♭7→3 resolution (weeks 14, 17, 26).{c('pg_res')}</li>
<li><b>Mixolydian per chord</b> (week 24), then jazz-blues colours: altered, diminished, Lydian dominant (Part V).{c('fj_mixo')}{c('pg_lyddom')}</li>
</ul>
</section>'''


def skills_chart():
    rows = [('Timing and groove', '1, 4, 16, 35', 'pulse, subdivisions, shuffle, 16th strumming'),
            ('Picking hand', '2, 21, 32, 34, 47', 'alternate, economy, hybrid, sequences'),
            ('Fretting hand', '3, 9, 30, 46', 'one finger per fret, stretches, hammer/pull, legato'),
            ('Expression', '5, 13, 27, 50', 'bends, vibrato, slides, curls, dynamics, harmonics'),
            ('Muting and cleanliness', '3, 5, 32, 37', 'fretting-hand and palm muting, skipped strings'),
            ('Fretboard knowledge', '6, 7, 9, 15', 'notes, octaves, forms, CAGED'),
            ('Ear training', '1, 11, 14, 17, 22–24, 41–45', 'sing-and-play, intervals, chord tones, modes, colours'),
            ('Chords and comping', '15, 18–20, 29–31', 'barre, triads, extended chords, embellishments'),
            ('Rhythm + lead', '35, 36', 'ghost notes, chord–fill switching'),
            ('Repertoire and transcription', '39, 49', 'learning by ear, whole songs'),
            ('Performance', '8, 16, 28, 40, 51', 'recording, self-critique, sharing')]
    tr = ''.join(f'<tr><td><b>{a}</b></td><td>{b}</td><td>{d}</td></tr>' for a, b, d in rows)
    return f'''<section class="chapter appendix" id="skillsapp"><h1>Appendix D · Skills map</h1>
<p class="lead">Each week’s <b>Skills</b> box adds technique and musicianship to the scales and theory. This chart shows where each skill family is introduced; keep practising them in the warm-up block long after their week.</p>
<table class="plan"><tr><th>Skill family</th><th>Weeks</th><th>Contents</th></tr>{tr}</table></section>'''
