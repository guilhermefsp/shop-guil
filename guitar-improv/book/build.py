"""Builds book.html; render.js prints it to PDF with Chromium."""
import re, pathlib
import content_front as F
import content_extra as X  # noqa: E402
FRONT = F.front_matter() + F.visualizer_chapter() + X.blues_chapter()        # cite front matter first so numbers follow reading order
import content_weeks1 as W1                               # noqa: E402 (each import registers weeks and cites)
import content_weeks2  # noqa: E402,F401
import content_weeks3  # noqa: E402,F401
import content_appendix as AP                             # noqa: E402

CSS = '''
@page { size: A4; margin: 18mm 17mm 20mm 17mm; }
* { box-sizing: border-box; }
html { font-size: 10.2pt; }
body { font-family: "Source Serif 4", "Iowan Old Style", Palatino, "Palatino Linotype", Georgia, serif; color: #1d1d1b; line-height: 1.5; margin: 0; }
h1, h2, h3, .kicker, .wk-num, .part-num, table, .viz, .check, figcaption, .ctab, .vn, .goal b, .review b, nav { font-family: Inter, "Helvetica Neue", Arial, sans-serif; }
h1 { font-weight: 700; font-size: 22pt; line-height: 1.15; margin: 0 0 6pt; letter-spacing: -.01em; }
h2 { font-size: 13.5pt; margin: 16pt 0 5pt; font-weight: 700; }
h3 { font-size: 8.5pt; text-transform: uppercase; letter-spacing: .07em; color: #8a5a2b; margin: 12pt 0 3pt; }
p { margin: 0 0 6pt; } ul, ol { margin: 0 0 6pt; padding-left: 15pt; } li { margin: 1.5pt 0; }
a { color: #1d1d1b; text-decoration: none; }
.lead { font-size: 11.2pt; color: #333; }
sup.cite { font: 600 6.5pt Inter, Arial, sans-serif; color: #c8651b; margin-left: 1pt; }
sup.cite a { color: #c8651b; }
code { font: 8.5pt ui-monospace, Menlo, Consolas, monospace; background: #f3f1e8; padding: 0 2pt; border-radius: 2pt; }

.cover { height: 255mm; display: flex; flex-direction: column; justify-content: center; page-break-after: always; }
.cover .kicker { text-transform: uppercase; letter-spacing: .14em; font-size: 9pt; color: #c8651b; font-weight: 700; }
.cover h1 { font-size: 44pt; margin: 8pt 0 10pt; }
.cover-sub { font-size: 14pt; color: #444; max-width: 140mm; font-style: italic; }
.cover-art { margin: 18mm 0 8mm; } .cover-art svg { width: 150mm !important; }
.cover-note { font: 9pt Inter, Arial, sans-serif; color: #888; }

nav.toc { page-break-after: always; }
nav.toc h1 { margin-bottom: 10pt; }
nav.toc ol { list-style: none; padding: 0; columns: 2; column-gap: 10mm; font-size: 8.6pt; }
nav.toc li { break-inside: avoid; margin: 0 0 2pt; }
nav.toc li.p { font-weight: 700; margin-top: 7pt; color: #c8651b; }
nav.toc span.n { display: inline-block; width: 30pt; color: #999; }

.chapter { page-break-before: always; }
.part { page-break-before: always; page-break-after: always; padding-top: 70mm; }
.part-num { font-size: 11pt; text-transform: uppercase; letter-spacing: .16em; color: #c8651b; font-weight: 700; }
.part h1 { font-size: 36pt; margin: 6pt 0; }
.part-weeks { font: 11pt Inter, Arial, sans-serif; color: #888; }
.part-intro { max-width: 140mm; font-size: 11.5pt; margin-top: 16pt; }

.week { page-break-before: always; }
.wk-head { border-bottom: 2.5pt solid #1d1d1b; padding-bottom: 4pt; margin-bottom: 8pt; }
.wk-num { font-size: 9pt; font-weight: 700; text-transform: uppercase; letter-spacing: .12em; color: #c8651b; }
.wk-head h2 { font-size: 19pt; margin: 2pt 0 0; }
.goal { background: #fbf3ea; border-left: 3pt solid #c8651b; padding: 5pt 8pt; }
.viz { border: 1pt solid #d9d3c2; background: #f7f5ee; border-radius: 4pt; padding: 6pt 9pt 3pt; margin: 9pt 0; font-size: 8.8pt; page-break-inside: avoid; }
.viz > b { font-size: 7.8pt; text-transform: uppercase; letter-spacing: .08em; color: #2b6cb0; }
.viz ol { margin: 3pt 0 4pt; }
.check { border: 1pt solid #2f7d4f; border-radius: 4pt; padding: 6pt 9pt 3pt; margin: 9pt 0 6pt; font-size: 8.8pt; page-break-inside: avoid; }
.check > b { color: #2f7d4f; font-size: 7.8pt; text-transform: uppercase; letter-spacing: .08em; }
.check ul { list-style: none; padding-left: 2pt; margin: 3pt 0 4pt; }
.skills { border: 1pt solid #c9b8e8; background: #f6f2fc; border-radius: 4pt; padding: 6pt 9pt 3pt; margin: 9pt 0; font-size: 8.8pt; page-break-inside: avoid; }
.skills > b { font-size: 7.8pt; text-transform: uppercase; letter-spacing: .08em; color: #6b46c1; font-family: Inter, Arial, sans-serif; }
.skills ul { margin: 3pt 0 4pt; }
.blues { border: 1pt solid #9db7d9; background: #eef4fb; border-radius: 4pt; padding: 6pt 9pt 5pt; margin: 9pt 0; font-size: 9pt; page-break-inside: avoid; }
.blues > b { font-size: 7.8pt; text-transform: uppercase; letter-spacing: .08em; color: #1e4e8c; font-family: Inter, Arial, sans-serif; display: block; margin-bottom: 2pt; }
.blues figure { margin: 5pt 0 0; }
table.bar12 td, table.bar12 th { text-align: center; font-size: 8pt; padding: 3pt 2pt; }
.review { font-size: 9pt; color: #555; } .review b { font-size: 8pt; text-transform: uppercase; letter-spacing: .06em; color: #8a5a2b; }

figure { margin: 8pt 0; page-break-inside: avoid; }
figure.fb svg { max-width: 100%; height: auto; display: block; }
figcaption { font-size: 7.8pt; color: #666; margin-top: 2pt; }
.figgrid { display: grid; grid-template-columns: 1fr 1fr; gap: 4pt 10pt; }
figure.tab pre { font: 8.6pt/1.35 ui-monospace, Menlo, Consolas, "DejaVu Sans Mono", monospace; background: #f7f5ee; padding: 6pt 8pt; border-radius: 3pt; margin: 0; overflow: hidden; }
.crow { display: flex; flex-wrap: wrap; gap: 6pt 10pt; margin: 8pt 0; page-break-inside: avoid; }
.cbox { text-align: center; } .ctab { font-size: 7pt; color: #666; }

table { border-collapse: collapse; width: 100%; font-size: 8.6pt; margin: 6pt 0 8pt; page-break-inside: avoid; }
th { text-align: left; font-size: 7.4pt; text-transform: uppercase; letter-spacing: .05em; color: #777; border-bottom: 1pt solid #1d1d1b; padding: 3pt 5pt; }
td { border-bottom: .6pt solid #e2ded2; padding: 3pt 5pt; vertical-align: top; }
.twocol { display: grid; grid-template-columns: 52mm 1fr; gap: 8mm; align-items: center; }
ul.tight li { margin: 1pt 0; }
.dot { display: inline-block; width: 8pt; height: 8pt; border-radius: 50%; vertical-align: -1pt; }
.dot.ring { border: 1pt solid #bbb; }
.bar { display: inline-block; width: 16pt; height: 4pt; border-radius: 2pt; vertical-align: 1pt; }
.dash { display: inline-block; width: 16pt; border-top: 1.5pt dashed #e11; vertical-align: 2pt; }

.scale { display: grid; grid-template-columns: 70mm 1fr; gap: 6mm; border-top: 1pt solid #e2ded2; padding: 6pt 0; page-break-inside: avoid; align-items: center; }
.scale h3 { font-size: 10.5pt; text-transform: none; letter-spacing: 0; color: #1d1d1b; margin: 0 0 3pt; }
.vn { font-size: 7pt; color: #2b6cb0; font-weight: 600; margin-left: 4pt; }
table.kv { font-size: 8pt; margin: 0; } table.kv td { border: 0; padding: 1pt 4pt 1pt 0; } table.kv td:first-child { color: #888; width: 17mm; }
.scale-fig figure { margin: 0; }
dl.gloss dt { font: 700 9pt Inter, Arial, sans-serif; margin-top: 5pt; } dl.gloss dd { margin: 0 0 2pt 0; }
table.log td { height: 9.5mm; }
ol.sources { font-size: 8.4pt; } ol.sources li { margin: 3pt 0; page-break-inside: avoid; } ol.sources .url { color: #999; font-size: 7.2pt; word-break: break-all; }
'''


def toc(weeks_html):
    items = ['<li><a href="#intro"><span class="n"></span>How this book works</a></li>',
             '<li><a href="#visualizer"><span class="n"></span>Your Scale Visualizer: review and v2</a></li>', '<li><a href="#blues"><span class="n"></span>The blues track</a></li>']
    for chunk in weeks_html:
        m = re.search(r'class="part-num">Part (\w+)</div><h1>([^<]+)</h1>', chunk)
        if m: items.append(f'<li class="p">Part {m.group(1)} · {m.group(2)}</li>'); continue
        m = re.search(r'id="week-(\d+)".*?<h2>(.*?)</h2>', chunk, re.S)
        if m: items.append(f'<li><a href="#week-{m.group(1)}"><span class="n">Wk {m.group(1)}</span>{m.group(2)}</a></li>')
    items += ['<li class="p">Appendices</li>'] + [f'<li><a href="#{i}"><span class="n"></span>{t}</a></li>' for i, t in
              [('catalog', 'A · Scale catalogue'), ('chordapp', 'B · Chord vocabulary'), ('glossary', 'C · Glossary'), ('skillsapp', 'D · Skills map'), ('logs', 'E · Practice log and rubric'), ('sources', 'F · Sources and communities')]]
    return f'<nav class="toc"><h1>Contents</h1><ol>{"".join(items)}</ol></nav>'


def main():
    body = [F.title_page()]
    front = FRONT
    weeks = W1.WEEKS
    apps = AP.catalog_html() + AP.chords_html() + AP.glossary_html() + X.skills_chart() + AP.logs_html()
    body += [toc(weeks), front, ''.join(weeks), apps, AP.sources_section()]
    html = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Improvising on Guitar: from zero to neo-soul</title>
<style>{CSS}</style></head><body>{"".join(body)}</body></html>'''
    out = pathlib.Path(__file__).with_name('book.html'); out.write_text(html)
    print('weeks:', sum(1 for w in weeks if 'class="week"' in w), 'chars:', len(html))


if __name__ == '__main__':
    main()
