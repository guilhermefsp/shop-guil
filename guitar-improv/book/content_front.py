from engine import *

SRC = {
    'fs_rect': ('Fret Science: "The rectangle and the stack"', 'https://fretscience.com/2022/10/30/the-rectangle-and-the-stack'),
    'fs_rect_v': ('Fret Science: "The rectangle and the stack: the video"', 'https://fretscience.com/2023/01/16/the-rectangle-and-the-stack-the-video'),
    'fs_geom': ('Fret Science: "Standard tuning geometry"', 'https://fretscience.com/2022/09/26/standard-tuning-geometry'),
    'fs_box': ('Fret Science: "Break into the box"', 'https://fretscience.com/2022/10/23/break-into-the-box/'),
    'fs_hier': ('Fret Science: "A hierarchy of notes"', 'https://fretscience.com/2022/10/26/a-hierarchy-of-notes/'),
    'fs_caged': ('Fret Science: "The CAGED system (and triads) simplified"', 'https://fretscience.com/2023/02/08/the-caged-system-and-triads-simplified'),
    'fs_triad': ('Fret Science: "Triad geometry"', 'https://fretscience.com/2022/10/05/triad-geometry/'),
    'fs_thirds': ('Fret Science: "Easy, delicious harmonies with 3rds and 6ths in all seven diatonic modes"', 'https://fretscience.com/2022/11/06/mmmmmmm-easy-delicious-harmonies-with-3rds-and-6ths-in-all-seven-diatonic-modes'),
    'fs_blues': ('Fret Science: "Learn the blues scale across the fretboard in under a minute"', 'https://fretscience.com/2022/11/03/learn-the-blues-scale-across-the-fretboard-in-under-a-minute/'),
    'fs_every': ('Fret Science: "Every scale, everywhere, all at once"', 'https://fretscience.com/2025/07/06/every-scale-everywhere-all-at-once'),
    'fs_pent': ('Fret Science: "The only pentatonic scale lesson you’ll ever need"', 'https://fretscience.com/lessons/the-only-pentatonic-scale-lesson-youll-ever-need'),
    'fs_improv': ('Fret Science: Improv 101 course', 'https://fretscience.com/courses/improv101'),
    'fs_lessons': ('Fret Science lesson library', 'https://fretscience.com/lessons'),
    'fs_yt': ('Fret Science on YouTube', 'https://www.youtube.com/@fretscience'),
    'jg_pent': ('JustinGuitar: Minor Pentatonic, Essential Information', 'https://justinguitar.com/guitar-lessons/minor-pentatonic-essential-information-sc-301'),
    'jg_why': ('JustinGuitar: Minor Pentatonic, How & Why', 'https://justinguitar.com/guitar-lessons/minor-pentatonic-how-why-sc-302'),
    'jg_arp': ('JustinGuitar: Arpeggios: Why? How? Which? When?', 'https://justinguitar.com/guitar-lessons/arpeggios-why-how-which-when-ar-101'),
    'gw_asato': ('Guitar World: Mateus Asato poetic soloing', 'https://www.guitarworld.com/lessons/artist-lessons/mateus-asato-poetic-soloing'),
    'gw_asato2': ('Guitar World: Capture Mateus Asato’s rhythm and lead techniques', 'https://guitarworld.com/lessons/mateus-asato-neo-soul-lesson'),
    'gw_asato3': ('Guitar World: Mateus Asato, shred-rock neo-soul guitar', 'https://www.guitarworld.com/lessons/mateus-asato-shred-neo-soul-guitar'),
    'wiki_asato': ('Wikipedia: Mateus Asato', 'https://en.wikipedia.org/wiki/Mateus_Asato'),
    'tf_cr': ('TrueFire: Call and response guitar', 'https://blog.truefire.com/guitar-lessons/call-and-response-guitar-the-conversation-of-improvisation/'),
    'mr_less': ('MusicRadar: Less is more, improvise a fresh guitar solo', 'https://www.musicradar.com/how-to/how-to-improvise-a-guitar-solo'),
    'pg_less': ('Premier Guitar: Blues Basics, Saying More With Less', 'https://www.premierguitar.com/articles/Blues_Basics_Saying_More_With_Less'),
    'gw_ct': ('Guitar World: Bring out the sound of chord solos', 'https://www.guitarworld.com/lessons/bring-out-the-sound-of-chord-solos'),
    'aw_ct': ('ArtistWorks: targeting chord tones', 'https://blog.artistworks.com/?p=8615'),
    'jgb_arp': ('JazzGuitar.be: Guitar arpeggios', 'https://www.jazzguitar.be/blog/guitar-arpeggios/'),
    'andersen': ('Andersen: guide tones on the jazz blues (LEEME)', 'https://pasquin.uv.es/public/journals/35/pdfs/andersen10.pdf'),
    'fc_neo': ('Fundamental Changes: Neo soul guitar lesson', 'https://www.fundamental-changes.com/neo-soul-guitar-lesson/'),
    'gw_ds': ('Guitar World: Neo-soul double-stops', 'https://guitarworld.com/lessons/neo-soul-doublestop'),
    'pg_soul': ('Premier Guitar: Sweet soul music', 'https://www.premierguitar.com/articles/27845-sweet-soul-music'),
    'pg_stops': ('Premier Guitar: Using double- and triple-stops to enhance your grooves', 'https://www.premierguitar.com/lessons/stoppin-on-a-dime-using-double-and-triple-stops-to-enhance-your-grooves'),
    'yam_ds': ('Yamaha: How to play guitar double-stops', 'https://hub.yamaha.com/?p=50528'),
    'cp_triads': ('Chicken Picks: Neo soul triads', 'https://www.chickenpicks.com/?p=22263'),
    'pg_arp': ('Premier Guitar: Style guide, all about arpeggios', 'https://www.premierguitar.com/lessons/style-guide-all-about-arpeggios'),
    'jgc': ('JustinGuitar Community', 'https://community.justinguitar.com/'),
    'rgl': ('r/guitarlessons', 'https://www.reddit.com/r/guitarlessons/'),
}
_order = []


def cite(key):
    if key not in _order: _order.append(key)
    n = _order.index(key) + 1
    return f'<sup class="cite"><a href="#src-{key}">{n}</a></sup>'


def sources_html():
    items = ''.join(f'<li id="src-{k}"><a href="{SRC[k][1]}">{SRC[k][0]}</a><br><span class="url">{SRC[k][1]}</span></li>' for k in _order)
    return f'<ol class="sources">{items}</ol>'


def viz(*steps):
    """A 'Visualizer lab' box: exact settings in Scale Visualizer v2."""
    lis = ''.join(f'<li>{s}</li>' for s in steps)
    return f'<div class="viz"><b>Scale Visualizer lab</b><ol>{lis}</ol></div>'


def title_page():
    return '''
<section class="cover">
  <div class="kicker">A one-year course · from zero to blues, neo-soul and fusion</div>
  <h1>Improvising on Guitar</h1>
  <p class="cover-sub">Rectangles, stacks, the blues, and the neo-soul language of Mateus Asato, built week by week around your own Scale Visualizer</p>
  <div class="cover-art">''' + draw_form('A', 'minor pentatonic', 0, 'deg') + '''</div>
  <p class="cover-note">Second edition · 52 weekly lessons with skills and a parallel blues track · scale, chord and blues reference · practice logs</p>
</section>'''


def front_matter():
    c = cite
    return f'''
<section class="chapter" id="intro">
<h1>How this book works</h1>

<p class="lead">This is a one-year plan for learning to improvise: playing your own solo, on the spot, over a backing track. It starts from nothing and ends with the neo-soul and fusion sound you hear in Mateus Asato’s videos. Each week gives you a little theory, exact settings to explore in your Scale Visualizer, exercises, and an improvisation task with a clear pass/fail checkpoint.</p>

<h2>Your teacher’s three rules</h2>
<ol>
<li><b>Improvise every single day, from week 1.</b> Theory and shapes only matter if they come out in your playing. Every week ends with improvising over a track, even if you only use three notes.</li>
<li><b>Rhythm and space before notes.</b> Beginners who play fewer notes with good timing sound more musical than those who run scales.{c('mr_less')}{c('pg_less')} Mateus Asato’s playing is praised as <i>lyrical and emotive</i>, with fast runs used as seasoning.{c('gw_asato3')}</li>
<li><b>Understand more, memorise less.</b> That’s the Fret Science motto. Instead of memorising dozens of boxes, you learn two small shapes (the <b>rectangle</b> and the <b>stack</b>) and how the guitar’s tuning moves them around.{c('fs_rect')}{c('fs_yt')}</li>
</ol>

<h2>The path at a glance</h2>
<table class="plan">
<tr><th>Part</th><th>Weeks</th><th>You will be able to…</th></tr>
<tr><td>I. Foundations</td><td>1–8</td><td>Solo with the minor pentatonic rectangle and stack, phrase in time, and bend, slide and add vibrato.</td></tr>
<tr><td>II. The whole neck</td><td>9–16</td><td>Play all five pentatonic forms, connect them, use the major pentatonic and blues scales, and land on target notes.</td></tr>
<tr><td>III. Chord tones and modes</td><td>17–28</td><td>Hear and use triads, seventh arpeggios and the modes (pentatonic plus two colour notes), and follow chord changes.</td></tr>
<tr><td>IV. Neo-soul language</td><td>29–40</td><td>Use extended chords, Hendrix-style embellishments, 3rds and 6ths double-stops, slides, hybrid picking and ghost notes, mixing rhythm and lead.</td></tr>
<tr><td>Blues track</td><td>1–52</td><td>Runs alongside every week: 12-bar form, shuffle, boogie riffs, turnarounds, B.B. King box, major/minor mixing, chord tones and Mixolydian, minor and jazz blues, 9th chords, Chuck Berry double-stops, slow blues.</td></tr>
<tr><td>V. Fusion colours</td><td>41–52</td><td>Use harmonic and melodic minor, altered and diminished sounds, legato speed bursts, and build whole solos.</td></tr>
</table>

<h2>Your daily practice session</h2>
<p>The plan assumes <b>about 45 minutes a day, 5–6 days a week</b>. On busy days, do the 20-minute version: it keeps the habit and the spacing going, and that matters more than any single long session.</p>
<table class="plan">
<tr><th>Block</th><th>45 min</th><th>20 min</th><th>What</th></tr>
<tr><td>1. Warm-up and skills</td><td>5</td><td>3</td><td>The week’s <b>Skills to practise</b> box (picking, bends, muting, ear…), slowly and cleanly.</td></tr>
<tr><td>2. Visualizer lab</td><td>10</td><td>4</td><td>The week’s settings in Scale Visualizer v2: look, then play it on the guitar, then look away and play it again from memory.</td></tr>
<tr><td>3. Vocabulary</td><td>10</td><td>5</td><td>The week’s exercises with a metronome.</td></tr>
<tr><td>4. Improvise</td><td>15</td><td>8</td><td>Over a backing track, applying the week’s idea. <b>Alternate days:</b> the main (neo-soul/fusion) task one day, the <b>Blues track</b> task the next. <b>Record</b> once a week.</td></tr>
<tr><td>5. Review and log</td><td>5</td><td>–</td><td>Replay one older item (the "spaced review" line in each week) and write one line in the practice log (appendix).</td></tr>
</table>
<p>Each week also has a <b>spaced review</b> item that brings back an older skill. Coming back to things after a gap feels harder, but it is how skills move into long-term memory. Don’t skip it because it feels "already done".</p>

<h2>Backing tracks</h2>
<p>Search YouTube for the key and style named in each week, e.g. <i>"A minor neo soul backing track"</i>, <i>"Dm7 G7 Cmaj7 backing track"</i> or <i>"A Dorian groove backing track"</i>. Pick slow ones (60–80 bpm) at first. Lesson 1 in your workspace (<code>guitar-improv/lessons/</code>) also has a built-in groove with call and response and microphone feedback.</p>

<h2>How to read the diagrams</h2>
<div class="twocol">
<div>''' + fretboard([dict(s=5, f=5, label='1', kind='root'), dict(s=4, f=5, label='5'), dict(s=3, f=5, label='2', kind='colour'), dict(s=2, f=5, label='', kind='ghost')], 4, 6, [(1, 5, 7, 'stack'), (0, 5, 8, 'rect')], '', width=180) + f'''</div>
<div><ul class="tight">
<li>Strings run <b>high e at the top</b> to low E at the bottom, like tab, and the same as your visualizer.</li>
<li><span class="dot" style="background:#c8651b"></span> root · <span class="dot" style="background:#1d1d1b"></span> scale note · <span class="dot" style="background:#2b6cb0"></span> colour note (added to a pentatonic) · <span class="dot ring"></span> other note, for context.</li>
<li><span class="bar" style="background:#f26b6b"></span> <b>rectangle</b> (notes 3 frets apart) · <span class="bar" style="background:#6b6bf2"></span> <b>stack</b> (notes 2 frets apart) · <span class="dash"></span> the G–B "shift" line.</li>
<li>Labels are <b>degrees</b> (1, ♭3, 5…) unless the caption says note names. Degrees work in every key.</li>
</ul></div></div>

<h2>A word on the sources</h2>
<p>The pentatonic method follows the Fret Science channel by Keith Martin:{c('fs_yt')} the rectangle and stack, the G–B shift, modes as "pentatonic plus two notes", the hierarchy of notes, and triad-based CAGED. If you want to go deeper, his <i>Improv 101</i> course follows a similar order (pentatonic, target notes, chord tones and triads, then harmonic and melodic minor).{c('fs_improv')} Fret Science doesn’t teach neo-soul specifically. The neo-soul parts of this book come from the lessons and articles listed in the Sources appendix, and from analysis of the techniques they describe. Every source is cited with a numbered link.</p>
</section>
'''


def visualizer_chapter():
    c = cite
    return f'''
<section class="chapter" id="visualizer">
<h1>Your Scale Visualizer: a review and v2</h1>
<p class="lead">You built a very good tool. It already follows the Fret Science ideas: a pentatonic form is split into <b>rectangles</b> (strings where neighbouring notes are 3 frets apart) and <b>stacks</b> (2 frets apart), and it draws the G–B shift line. This book uses <b>Scale Visualizer v2</b> (<code>guitar-improv/visualizer/Scale_Visualizer_2.html</code>), which is your file with the fixes and additions below. Every week’s "Visualizer lab" box gives exact settings for v2.</p>

<h2>Corrections</h2>
<table class="plan">
<tr><th>#</th><th>What was wrong</th><th>Fix in v2</th></tr>
<tr><td>1</td><td><b>Forms lost notes near the nut.</b> When a form started at frets 0–1, notes that would fall below fret 0 were dropped. The form then showed 9–11 notes instead of 12. Found in 6 cases, e.g. A major pentatonic Form 4, E major pentatonic Form 1, D♭ minor pentatonic Form 2, F♯ minor pentatonic Form 5.</td><td>The form is moved up an octave (12 frets) when it would fall off the nut.</td></tr>
<tr><td>2</td><td><b>Wrong CAGED shape on pentatonic Forms 2 and 3.</b> The matcher counted how many chord notes landed in the form, so the 5-string C shape always beat the 4-string D shape. A minor pentatonic showed "C shape" on both Form 2 and Form 3. Correct: Form 1 = E shape, 2 = D, 3 = C, 4 = A, 5 = G.</td><td>Shapes are scored by the <i>share</i> of their strings that fall inside the form. All five forms now read E–D–C–A–G.</td></tr>
<tr><td>3</td><td><b>Altered scale spelling.</b> Degrees "1 ♭2 ♭3 ♭4 ♭5 ♭6 ♭7" produce note names like D♭ for C♯ (in A). The pitches were right, but over a dominant chord you need to see the 3rd.</td><td>Spelled <b>1 ♭2 ♭3 3 ♭5 ♭6 ♭7</b> (read as ♭9 ♯9 3 ♭5 ♭13 ♭7). In A: A B♭ C C♯ E♭ F G.</td></tr>
<tr><td>4</td><td><b>Extensions above 7 crashed the degree maths</b> (a "9" degree returned NaN), so no 9th, 11th or 13th could be added.</td><td>Degree numbers wrap every 7 (9 = 2, 11 = 4, 13 = 6). Chord tones print correctly, e.g. E7♯9 = E G♯ D G.</td></tr>
</table>

<h2>Additions for this course</h2>
<ul>
<li><b>New view, "Three strings (triads)":</b> pick a string set (G B e, D G B, A D G, E A D) and an arpeggio as the scale to see every triad inversion along the neck. Used from week 19.</li>
<li><b>New arpeggios</b> (scale menu): 33 Half-diminished (m7♭5), 34 Diminished seventh, 35 Major sixth, 36 Minor sixth, 37 Major ninth, 38 Minor ninth, 39 Dominant ninth.</li>
<li><b>New neo-soul chord types</b> (Chords tab): m9, maj9, 6/9, m11, 13, 7♯9, m7♭5, dim7. Each voicing was checked note by note.</li>
</ul>

<h2>Small notes (not bugs)</h2>
<ul>
<li><b>Rectangles/Stacks views</b> really only apply to pentatonic-based scales. Seven-note scales use 3 notes per string and have no 3-fret gaps (except harmonic minor), so those views look empty. This matches Fret Science, where the modes are built by adding notes <i>to</i> the pentatonic.{c('fs_box')}</li>
<li><b>Form 4 of the minor pentatonic</b> (in A) sits at frets 0–3 in the visualizer and at 12–15 in this book. It’s the same shape an octave apart.</li>
<li>The <b>Diagonal</b> view always uses 24 frets, whatever the Frets setting.</li>
</ul>

<h2>Map of the visualizer (as used in this book)</h2>
<table class="plan">
<tr><th>Tab</th><th>Use it for</th></tr>
<tr><td><b>Forms</b></td><td>One form at a time. <i>Key, Scale</i> (numbered 1–39), ◀ ▶ to change form, <i>Settings → View</i>: In position · Rectangles only · Stacks only · Diagonal · Two strings · Three strings · One string · Notes per string. <i>Labels</i>: degrees or note names. Pentatonic scales also have <i>Show CAGED chord</i> and <i>Show blues note</i>.</td></tr>
<tr><td><b>Full neck</b></td><td>The whole scale coloured by form, with form chips to hide or show each one. <b>Overlay</b> a second scale. This is how you see "pentatonic + 2 colour notes" (modes) and "scale + triad" (target notes).</td></tr>
<tr><td><b>Note drill</b></td><td>A random line of all 12 notes, twice. Find each one; tap to check.</td></tr>
<tr><td><b>Play</b></td><td>Sight-reading game: the mic listens and the staff moves on when you play the right note.</td></tr>
<tr><td><b>Chords</b></td><td>CAGED voicings for every root and type, with the chord tones shown across the neck.</td></tr>
</table>
</section>'''
