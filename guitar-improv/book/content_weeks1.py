from engine import *
from content_front import cite as c, viz
from content_extra import SKILLS, BLUES

WEEKS = []


def week(n, title, goal, theory, lab, exercises, improv, check, review='', figs=''):
    ex = ''.join(f'<li>{e}</li>' for e in exercises)
    ck = ''.join(f'<li>☐ {x}</li>' for x in check)
    rv = f'<p class="review"><b>Spaced review:</b> {review}</p>' if review else ''
    WEEKS.append(f'''
<section class="week" id="week-{n}">
<div class="wk-head"><span class="wk-num">Week {n}</span><h2>{title}</h2></div>
<p class="goal"><b>This week’s win:</b> {goal}</p>
<h3>Theory</h3>
{theory}
{figs}
{lab}
<div class="skills"><b>Skills to practise</b><ul>{''.join(f'<li>{x}</li>' for x in SKILLS.get(n, []))}</ul></div>
<h3>Exercises</h3>
<ol class="ex">{ex}</ol>
<h3>Improvise</h3>
<p>{improv}</p>
<div class="blues"><b>Blues track</b><div>{BLUES[n]()}</div></div>
<div class="check"><b>Checkpoint: move on when…</b><ul>{ck}</ul></div>
{rv}
</section>''')


def part(roman, title, weeks, intro):
    WEEKS.append(f'<section class="part"><div class="part-num">Part {roman}</div><h1>{title}</h1><p class="part-weeks">Weeks {weeks}</p><div class="part-intro">{intro}</div></section>')


A = 'A'
MP = 'minor pentatonic'

# ======================= PART I =======================
part('I', 'Foundations', '1–8', f'''<p>You’ll learn <b>one position</b> of <b>one scale</b>, the A minor pentatonic at the 5th fret, and get musical with it: rhythm, phrasing, call and response, bends, slides and vibrato. Fret Science splits this position into two small shapes, the <b>rectangle</b> and the <b>stack</b>.{c('fs_rect')} Learn those and you’ve learnt every pentatonic shape on the neck, because they simply repeat.</p>
<p>Why the minor pentatonic first? It has no "wrong" notes over a minor groove, it fits the hand, and teachers recommend getting confident improvising with it before adding other scales.{c('jg_why')}</p>''')

week(1, 'Three notes, one groove',
 'answer a musical phrase with one of your own, in time, ending on a note that sounds like home.',
 f'''<p>The A minor pentatonic has five notes: <b>A C D E G</b>, or as degrees <b>1 ♭3 4 5 ♭7</b>. This week you only use three of them, A, C and D, on the D and G strings. With so few notes you have to make the decisions that matter: <i>when</i> to play, <i>how long</i> to hold, and <i>where</i> to stop.{c('mr_less')}</p>
<p><b>Call and response</b> is the oldest improvising game. One phrase asks, the next answers.{c('tf_cr')} Phrases that end on <b>A</b> (the <b>root</b>) sound finished. Phrases that end on C or D sound like a question.</p>''',
 viz('<b>Forms</b> tab · Key <b>A</b> · Scale <b>17. Minor pentatonic</b> · Form 1 · View <b>In position</b> · Labels <b>Note names</b>.',
     'Find A (D string, fret 7), C (G string, fret 5) and D (G string, fret 7). Switch Labels to <b>Degrees</b>: A = 1, C = ♭3, D = 4.',
     '<b>Note drill</b> tab · Generate a line · find only the A, C and D in it, on the D and G strings.'),
 ['Play A–C–D–C–A slowly, saying the names out loud. Then look away and play it again.',
  'Open <code>lessons/0001-three-notes-one-groove.html</code>. Do the quiz and both jam panels (call and response, then free solo).',
  'Rhythm game: play only A, but in 4 different rhythms: long notes, short pairs, off-beats, one note per bar.'],
 'Over an <i>A minor groove</i> backing track (60–70 bpm): one bar playing, one bar resting. Use only A, C and D. End most phrases on A.',
 ['8 out of 10 call-and-response answers end on A.', 'You can find the 3 notes without looking.', 'Two minutes of solo with rests between phrases.'],
 figs=draw_window(A, '1 b3 4', 4, 8, 'note', strings=[2, 3], caption='The three-note cell: A (root) on the D string, C and D on the G string.'))

week(2, 'The rectangle',
 'solo using only the rectangle: four notes on the B and high e strings, frets 5 and 8.',
 f'''<p>Look at Form 1 on the top two strings: two notes on each string, <b>3 frets apart</b>. That’s the <b>rectangle</b>.{c('fs_rect')} In A minor it holds E G (B string) and A C (high e), which is <b>5 ♭7 1 ♭3</b>. Those four notes are an <b>Am7 arpeggio</b>, so the rectangle is the chord itself, and everything you play in it sounds "right" over Am7.</p>
<p><b>Bends:</b> the two notes on the bridge side of the rectangle (the 8th-fret notes) can always be bent up a whole step:{c('fs_rect_v')} G (♭7) bends up to A (1), and C (♭3) bends up to D (4). These two bends are central to blues, rock and soul phrasing.</p>''',
 viz('<b>Forms</b> · Key A · Scale 17 · Form 1 · View <b>Rectangles only</b> · Labels Degrees.',
     'Note that the low E string is also a rectangle. The pattern repeats every five strings, so it is the same shape continuing an octave lower.',
     'Switch Scale to <b>18. Major pentatonic</b>, Key <b>C</b>, Form 2: the same rectangle on the same frets. (More on this in week 12.)'),
 ['Play the rectangle up and down: E G A C, C A G E. Alternate picking, 60 bpm, quarter notes, then 8th notes.',
  'Bend G (B string, 8th fret) up to the pitch of A (high e, 5th fret). Play the A first to hear the target, then bend until it matches.',
  'Make 5 phrases of 3–4 notes inside the rectangle, each ending on A (high e, fret 5).'],
 'Over an <i>A minor</i> or <i>Am7 vamp</i>: use only the rectangle and the bends. Copy a phrase, change its ending.',
 ['Your whole-step bends are in tune (check against the target note).', 'You can play the rectangle without looking, in both directions.', 'One recorded minute using only the rectangle.'],
 review='Week 1 three-note call and response for 3 minutes.',
 figs=draw_form(A, MP, 0, 'deg', only='rect', caption='Form 1 rectangles: the top two strings (and the low E string, the same shape an octave lower). Red bars = 3-fret gaps.') +
 tab('''e|---------------5-----5~~~--|
B|--8b10--8r---------8-------|''', 'A rectangle phrase: bend G up to A, release, then land on the root A with vibrato (~).'))

week(3, 'The stack, and the full Form 1',
 'play all of Form 1 by joining the rectangle to the stack.',
 f'''<p>The other three strings of the position (A, D and G) each have two notes <b>2 frets apart</b>. That is the <b>stack</b>.{c('fs_rect')} In A minor at the 5th fret it holds D E / G A / C D: <b>4 5 / ♭7 1 / ♭3 4</b>.</p>
<p>Together the rectangle (2 strings) and the stack (3 strings) make the five-string pattern of the pentatonic. The pattern then repeats, which is why the low E string looks like the rectangle again.{c('fs_rect_v')} Fret Science also notes that the highest bridge-side note of the stack bends a whole step: D (G string, 7th fret) up to E.{c('fs_rect_v')}</p>''',
 viz('<b>Forms</b> · Key A · Scale 17 · Form 1 · View <b>Stacks only</b>, then <b>In position</b>.',
     'In <b>In position</b>, count: rectangle on low E, stack on A D G, rectangle on B e. Say "R – S S S – R R" as you play up the form.'),
 ['Play Form 1 from low A (6th string, 5th fret) up to high C and back. 60 bpm, 8th notes.',
  'Play the stack alone (A D G strings): make 5 phrases that end on A (D string, 7th fret).',
  'Bend D (G string, 7th fret) up a whole step to E. Check the pitch against E on the B string, 5th fret.',
  'Join the shapes: start a phrase in the stack and end it in the rectangle, then the reverse.'],
 'A minor groove: free solo in Form 1. Rule: every phrase ends on an A (there are three of them in the form).',
 ['You can play Form 1 up and down from memory at 70 bpm, 8th notes.', 'You can name all three A notes (roots) in the form.', 'Your solo has rests, not just a stream of notes.'],
 review='Week 2: rectangle bends in tune.',
 figs=draw_form(A, MP, 0, 'deg', caption='Form 1 of A minor pentatonic: rectangle (red) and stack (blue). The dashed line is the G–B string boundary.') +
 tab('''G|--5---7b9---7---5-------|
D|----------------------7-|''', 'A stack phrase: C, bend D up to E, release, C, land on A.'))

week(4, 'Rhythm and phrasing toolkit',
 'play the same three notes in five different rhythms, and build a phrase out of a motif.',
 f'''<p>Rhythm is what makes a solo sound like speech. Practise the four basic <b>subdivisions</b> against a metronome: quarter notes (1 per click), 8ths (2), triplets (3) and 16ths (4). Then learn to <b>start phrases off the beat</b> (on "and"), which is where much of soul and R&B phrasing lives.</p>
<p>A <b>motif</b> is a short idea (2–5 notes) with a recognisable rhythm. Good improvisers develop a motif: repeat it, then change one thing (the last note, the rhythm, or move it up an octave).{c('tf_cr')} That’s how a solo tells a story instead of listing notes.</p>''',
 viz('<b>Forms</b> · Key A · Scale 17 · Form 1 · View In position · Labels <b>None</b>.',
     'With no labels, play a phrase, then find each note again by sight. Then switch Labels to Degrees and check.'),
 ['Metronome at 60: play A (D string, 7th fret) as quarters, 8ths, triplets, 16ths. 4 bars each, without stopping.',
  'Same, but only on the off-beats ("and"): rest on the click, play between clicks.',
  'Motif drill: invent a 3-note motif. Play it 4 times: as is, last note changed, rhythm changed, an octave higher.',
  'Record 1 minute. Listen back: mark every place you rushed or stopped.'],
 'Groove in A minor: build a whole solo from <b>one motif</b>, developed. At least one phrase starts off the beat.',
 ['You can switch subdivisions in time without stopping.', 'Your recorded solo has a recognisable motif that comes back.'],
 review='Week 3: Form 1 up and down at 70 bpm.')

week(5, 'Expression I: bends, vibrato, slides',
 'make a single note sing: in-tune bends, even vibrato, smooth slides.',
 f'''<p>Asato’s playing is known for <i>tasty vibrato</i> and slides, single-string and chordal.{c('gw_asato3')}{c('wiki_asato')} These expressive techniques do more for "feel" than any scale.</p>
<ul><li><b>Bend</b>: push the string with 2–3 fingers together, aiming at a target pitch (half step = 1 fret, whole step = 2 frets).</li>
<li><b>Vibrato</b>: small, even, repeated bends. Aim for a steady pulse, e.g. 8th-note triplets at 70 bpm.</li>
<li><b>Slide</b>: glide into a note from 1–3 frets below or above. Keep the pressure and let the string sound the whole way.</li></ul>
<p>The bendable notes in Form 1, all from the rectangle and stack corners:{c('fs_rect_v')} ♭7→1 and ♭3→4 (rectangle), 4→5 (stack, G string).</p>''',
 viz('<b>Forms</b> · Key A · Scale 17 · Form 1 · View In position · Labels Degrees.',
     'Find every ♭3, 4 and ♭7 on the bridge side of a shape. Those are your bend candidates.'),
 ['Bend drill: play the target, then bend to it from a whole step below. 5 times for each bendable note.',
  'Vibrato drill: hold A (high e, 5th fret), then A (B string, 10th fret) for 4 beats each, with a steady vibrato.',
  'Slide drill: slide into every note of the rectangle from 2 frets below. Then slide between C (G string, 5th fret) and D (7th fret).'],
 'Slow minor groove (≤ 70 bpm): fewer notes, more expression. Every long note gets vibrato, and at least one bend per phrase.',
 ['Your whole-step bends match their target (record and compare).', 'Your vibrato is even, not shaky.'],
 review='Week 4: motif development.')

week(6, 'Fretboard notes',
 'name any natural note on the low E and A strings in under 3 seconds.',
 f'''<p>To move ideas into any key you need to find roots fast. Learn the <b>natural notes</b> (A B C D E F G) on the 6th and 5th strings first. Half steps are only between <b>B–C</b> and <b>E–F</b>, and every other pair is a whole step (2 frets). Landmarks: frets 3, 5, 7, 9, 12. Fret 12 is the open string again.</p>
<p><b>Octave shapes</b> give you every other copy of a note: from the 6th string, 2 strings up and 2 frets up. From the 5th string, the same. When the shape crosses the G–B boundary it moves one fret further (the shift again).{c('fs_geom')}</p>''',
 viz('<b>Note drill</b> tab · Generate a line · tap each note to see every place it lives.',
     '<b>Play</b> tab · Frets 0–12 · Strings <b>6 (E)</b>, then <b>5 (A)</b> · Notes on staff 6 · Start listening. Aim for under 3 s average.',
     '<b>Forms</b> · View <b>One string</b> · String 6 (E) · Scale <b>1. Ionian</b>, Key C · Labels Note names: the natural notes.'),
 ['Say and play: E string frets 0, 1, 3, 5, 7, 8, 10, 12 (E F G A B C D E). Same on the A string.',
  'Random note game: Note drill line, find each note on the E string, then on the A string.',
  'Octave shapes: play A on the 6th string, then its octave on the D string (2 strings up, 2 frets up).'],
 'Move your Form 1 ideas to <b>D minor</b> (root on the 5th string, 5th fret, or 6th string, 10th fret) and <b>E minor</b>. Same shapes, new place.',
 ['Play tab: average under 3 seconds on strings 6 and 5.', 'You can start Form 1 in any minor key from its root on the 6th string.'],
 review='Week 5: bends and vibrato on the rectangle.')

week(7, 'The G–B shift and Form 2',
 'play Form 2 and move between Forms 1 and 2 in the middle of a phrase.',
 f'''<p>Standard tuning puts each string a 4th (5 frets) above the one below, <b>except G to B, which is a major 3rd (4 frets)</b>. Any shape that crosses that line moves <b>one fret toward the bridge</b>.{c('fs_geom')} Your visualizer draws this as the dashed red line.</p>
<p>Form 2 starts on the ♭3 (C). Its rectangle and stack are in different places from Form 1's, but they’re the <b>same two shapes</b>. Stacks connect diagonally to stacks, and you can slide along a string from one form into the next.{c('fs_rect')}</p>''',
 viz('<b>Forms</b> · Key A · Scale 17 · <b>Form 2</b> · View In position, then Rectangles only and Stacks only.',
     '<b>Full neck</b> tab · Key A · Scale 17 · Color by form ✓ · click the chips to show <b>Form 1 and Form 2 only</b>. The half-coloured dots are notes the two forms share.'),
 ['Play Form 2 up and down at 60 bpm, saying "S – R R – S S S" for the shapes (low E string first).',
  'Connect: go up Form 1 on the G string, slide from D (7th fret) to E (9th fret), then continue in Form 2.',
  'Find the three A notes (roots) in Form 2.'],
 'A minor groove: start each phrase in Form 1 and end it in Form 2, or the other way round. Use a slide to cross.',
 ['Form 2 from memory at 60 bpm.', 'You can slide between forms on any string pair without stopping.'],
 review='Week 6: Play tab, 2 minutes.',
 figs=draw_form(A, MP, 1, 'deg', caption='Form 2 of A minor pentatonic (frets 7–10). Same two shapes, rearranged by the G–B shift.'))

week(8, 'Checkpoint: your first real solo',
 'record a 2-minute solo over a minor groove that you would happily show someone.',
 f'''<p>Time to put Part I together. A good beginner solo has: a <b>motif</b> that comes back, <b>space</b> between phrases, phrase endings on the <b>root</b>, a few well-placed <b>bends</b> and <b>vibrato</b> on the long notes. Use Forms 1 and 2.</p>
<p>Then share it. Real feedback from other players builds the kind of judgement practice alone can’t. The JustinGuitar Community has improvisation threads where beginners post recordings,{c('jgc')} and r/guitarlessons is another option.{c('rgl')}</p>''',
 viz('No new settings this week. Run through weeks 1–7 in the visualizer from memory: Forms 1–2, rectangles, stacks, roots.'),
 ['Plan a "solo arc": 1) quiet, few notes; 2) develop a motif; 3) climb to a high bend; 4) come back down and end on the root.',
  'Record 3 takes. Choose the best one and write down two things you like and one to fix.'],
 'Two minutes over an A minor backing track, Forms 1 and 2, following your arc.',
 ['Recorded and listened back.', 'You can honestly say it has a motif, space and good endings.', '(Optional) posted for feedback.'],
 review='Weeks 1–7, one item each.')
