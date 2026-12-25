"""Draws the animated pictures on the profile page.

The banner is made by banner/. This file draws the project panels.

    pip install fonttools uharfbuzz
    python assets/build.py HankenGrotesk[wght].ttf      # github.com/google/fonts, ofl/hankengrotesk

Text is drawn as shapes, so it looks
the same on every computer. Without animation, or with "reduce motion" on, the finished picture shows.
"""
import io
import sys
from pathlib import Path

import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

OUT = Path(__file__).parent
COLORS = dict(ink="#f4f5f7", soft="#b7b2c4", mute="#7f7b93", track="#2c2a3c", line="#343147", paper="#12111c", bad="#ff6b6b", key="#ffb27a")
MARK, ON_MARK = "#ffb27a", "#12111c"
LOOP = 12  # seconds
fonts, count, css = {}, 0, []


def font(weight):
    if weight not in fonts:
        buffer = io.BytesIO()
        instantiateVariableFont(TTFont(sys.argv[1]), {"wght": weight}).save(buffer)
        fonts[weight] = hb.Font(hb.Face(buffer.getvalue()))
    return fonts[weight]


def shape(s, size, weight):
    f, buf = font(weight), hb.Buffer()
    buf.add_str(s)
    buf.guess_segment_properties()
    hb.shape(f, buf)
    k, tight = size / f.face.upem, -.012 * size if size >= 24 else 0
    x, d = 0, []
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        def pt(a, b, x=x, pos=pos):
            return f"{(a + pos.x_offset) * k + x:.1f} {-b * k:.1f}"
        pen = hb.DrawFuncs()
        pen.set_move_to_func(lambda a, b, c: c.append("M" + pt(a, b)))
        pen.set_line_to_func(lambda a, b, c: c.append("L" + pt(a, b)))
        pen.set_quadratic_to_func(lambda a, b, e, g, c: c.append("Q" + pt(a, b) + " " + pt(e, g)))
        pen.set_cubic_to_func(lambda a, b, e, g, h, i, c: c.append("C" + pt(a, b) + " " + pt(e, g) + " " + pt(h, i)))
        pen.set_close_path_func(lambda c: c.append("Z"))
        f.draw_glyph(info.codepoint, pen, d)
        x += pos.x_advance * k + tight
    return "".join(d), x


def text(x, y, s, size=15, fill="ink", weight=400, anchor="start"):
    d, w = shape(s, size, weight)
    x -= {"start": 0, "middle": w / 2, "end": w}[anchor]
    color = fill if fill.startswith("#") else "{" + fill + "}"
    return f'<path transform="translate({x:.1f} {y})" fill="{color}" d="{d}"/>'


def step(start, end, hide, show, extra="", once=False):
    """A class that goes from hidden to shown between two seconds, then waits for the next loop."""
    global count
    count += 1
    if once:
        css.append(f"@keyframes k{count}{{from{{{hide}}}to{{{show}}}}}.a{count}{{{extra}animation:k{count} {end-start}s {start}s cubic-bezier(.3,.7,.2,1) both}}")
    else:
        a, b = start / LOOP * 100, end / LOOP * 100
        css.append(f"@keyframes k{count}{{0%,{a:.1f}%{{{hide}}}{b:.1f}%,97%{{{show}}}100%{{{hide}}}}}"
                   f".a{count}{{{extra}animation:k{count} {LOOP}s cubic-bezier(.3,.7,.2,1) infinite}}")
    return f"a{count}"


def fade(start, inner, length=.5):
    return f'<g class="{step(start, start + length, "opacity:0", "opacity:1")}">{inner}</g>'


def grow(start, x, y, w, h, fill, length=1.2, right=False):
    cls = step(start, start + length, "transform:scaleX(0)", "transform:none",
               f"transform-box:fill-box;transform-origin:{'right' if right else 'left'};")
    return f'<rect class="{cls}" x="{x:.1f}" y="{y}" width="{w:.1f}" height="{h}" fill="{{{fill}}}"/>'


def marked(start, x, y, s, size=15, weight=700, anchor="start", once=False, length=.7):
    """Text that a highlighter pen passes over."""
    _, w = shape(s, size, weight)
    x -= {"start": 0, "middle": w / 2, "end": w}[anchor]
    pad = size * .16
    cls = step(start, start + length, "clip-path:inset(0 100% 0 0)", "clip-path:inset(0 0 0 0)", once=once)
    return (text(x, y, s, size, "ink", weight) + f'<g class="{cls}"><rect x="{x-pad:.1f}" y="{y-size*.86:.1f}" width="{w+2*pad:.1f}" '
            f'height="{size*1.18:.1f}" fill="{MARK}"/>{text(x, y, s, size, ON_MARK, weight)}</g>')


def bar(x, y, w, h, fill="track"):
    return f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{h}" fill="{{{fill}}}"/>'


def save(name, w, h, label, body):
    global css
    style = "".join(css) + "@media(prefers-reduced-motion:reduce){*{animation:none!important}}"
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" '
           f'aria-label="{label}"><style>{style}</style>' + "".join(body) + "</svg>\n")
    for key, value in COLORS.items():
        svg = svg.replace("{" + key + "}", value)
    (OUT / f"{name}.svg").write_text(svg)
    css = []


def frame(w, h):
    return f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" fill="{{paper}}" stroke="{{line}}"/>'


def tick(start, x, y):
    cls = step(start, start + .5, "stroke-dashoffset:30", "stroke-dashoffset:0", "stroke-dasharray:30;")
    return f'<path class="{cls}" d="M{x} {y}l5 6 10-13" fill="none" stroke="{{ink}}" stroke-width="2.6"/>'


def prior_auth():
    b = [frame(840, 356), text(24, 34, "LLM agent", 13, "key", 600), text(24, 64, "Prior Authorization Agent", 27, "ink", 700),
         text(24, 90, "An agent that must prove every claim: it quotes evidence, code verifies it, and a person decides.", 16, "soft"),
         '<g transform="translate(0 24)">']
    cols = (24, 298, 572)
    for i, (x, s) in enumerate(zip(cols, ("Agent searches the notes", "Code checks the quote", "A person decides"))):
        b += [text(x, 110, s, 15, "ink", 700), f'<rect x="{x+.5}" y="122.5" width="243" height="104" fill="none" stroke="{{line}}"/>']
        if i < 2:
            cls = step(3 + 3 * i, 3.6 + 3 * i, "opacity:0;transform:translateX(-8px)", "opacity:1;transform:none")
            b.append(f'<path class="{cls}" d="M{x+250} 174h16m-6-6 6 6-6 6" fill="none" stroke="{{ink}}" stroke-width="2"/>')
    x = cols[0] + 14
    b += [bar(x, 138, 190, 6), bar(x, 153, 214, 6), marked(1, x + 2, 183, "PT x 8 weeks, no relief", 15, 400, length=1.2),
          bar(x, 199, 204, 6), bar(x, 212, 120, 6)]
    x = cols[1] + 14
    b += [text(x, 147, "Rule: 6 weeks of therapy", 14, "soft")]
    for i, s in enumerate(("Same words are in the note", "8 is at least 6", "No later note disagrees")):
        b += [tick(3.6 + .7 * i, x, 168 + 22 * i), fade(3.6 + .7 * i, text(x + 24, 172 + 22 * i, s, 14))]
    x = cols[2] + 14
    cls = step(7.6, 7.9, "opacity:0", "opacity:1")
    b += [text(x, 147, "Agent recommends", 14, "soft"), fade(6.6, text(x, 170, "Approve, 1 proof attached", 15, "ink", 700)),
          f'<rect x="{x+.5}" y="184.5" width="86" height="29" fill="none" stroke="{{ink}}"/>', text(x + 43.5, 204, "Approve", 14, "ink", 400, "middle"),
          f'<rect x="{x+98.5}" y="184.5" width="112" height="29" fill="none" stroke="{{line}}"/>', text(x + 154.5, 204, "Ask for more", 14, "soft", 400, "middle"),
          f'<g class="{cls}"><rect x="{x}" y="184" width="87" height="30" fill="{{key}}"/>', text(x + 43.5, 204, "Approve", 14, "paper", 700, "middle"), "</g>"]
    b += [marked(9, 26, 262, "33 of 40 hard cases right", 16), text(816, 262, "Same model with one prompt: 24", 15, "soft", 400, "end")]
    for i in range(40):
        cx = 24 + i * 19.9
        b.append(bar(cx, 276, 16, 16))
        if i < 33:
            b.append(f'<g class="{step(7.8 + i * .04, 7.95 + i * .04, "opacity:0", "opacity:1")}">{bar(cx, 276, 16, 16, "key")}</g>')
    b += [f'<path d="M{24+24*19.9-2:.1f} 270v28" stroke="{{bad}}" stroke-width="2"/>', text(24, 314, "Synthetic cases. The red line marks the single prompt", 12.5, "soft"), "</g>"]
    save("prior-auth", 840, 356, "Prior Authorization Agent", b)


def card(name, kind, title, lines, chart, w=410, h=250):
    """The chart is drawn 18 pixels lower, to leave room for the kind of project on top."""
    b = [frame(w, h), text(20, 32, kind, 13, "key", 600), text(20, 60, title, 23, "ink", 700)]
    b += [text(20, 84 + 20 * i, s, 15, "soft") for i, s in enumerate(lines)]
    chart = ['<g transform="translate(0 18)">', *chart, "</g>"]
    save(name, w, h, title, b + chart)


def medcite():
    kinds, b = ["key"] * 21 + ["mute"] * 19 + ["bad"] * 3 + [None] * 57, []
    for i, fill in enumerate(kinds):
        x, y = 20 + (i // 4) * 14.95, 112 + (i % 4) * 14.95
        dot = (f'<rect x="{x:.1f}" y="{y:.1f}" width="11" height="11" fill="{{{fill}}}"/>' if fill else
               f'<rect x="{x+.6:.1f}" y="{y+.6:.1f}" width="9.8" height="9.8" fill="none" stroke="{{mute}}"/>')
        b.append(f'<g class="{step(.5 + i * .025, .7 + i * .025, "opacity:0", "opacity:1")}">{dot}</g>')
    b += [text(20, 192, "21 correct", 14, "ink", 700), text(107, 192, "19 partly", 14, "soft"), marked(3.4, 190, 192, "3 wrong", 14),
          text(268, 192, "57 refused", 14, "soft"), text(20, 214, "100 unseen questions, graded by an AI", 12.5, "soft")]
    card("medcite", "Retrieval-augmented generation", "MedCite", ["Checks every generated sentence against its", "source, and refuses when nothing supports it."], b)


def neuroscan():
    b = [text(20, 118, "Brain tumors found at new hospitals", 13.5, "soft")]
    for i, (label, a, z) in enumerate((("Contrast MRI", 20, 59), ("FLAIR MRI", 34, 88))):
        y, x0, k = 146 + i * 36, 122, 2.3
        cls = step(1.2 + i * 1.4, 2.6 + i * 1.4, f"transform:translateX({(a-z)*k:.1f}px)", "transform:none")
        b += [text(20, y + 5, label, 14), bar(x0, y - 1, 230, 2),
              grow(1.2 + i * 1.4, x0 + a * k, y - 2, (z - a) * k, 4, "key", 1.4),
              f'<circle cx="{x0+a*k}" cy="{y}" r="5" fill="{{mute}}"/><circle class="{cls}" cx="{x0+z*k:.1f}" cy="{y}" r="7" fill="{{key}}"/>',
              text(x0 + a * k, y - 11, f"{a}%", 12.5, "soft", 400, "middle"),
              marked(2.5 + i * 1.4, x0 + z * k + 14, y + 5, f"{z}%", 14, length=.4)]
    b += [text(20, 214, "Before and after adding data from other hospitals", 12.5, "soft")]
    card("neuroscan", "Computer vision", "NeuroScan AI", ["Full-stack scan reader, stress-tested on data", "from places the model had never seen."], b)


def two_bars(rows, note):
    b = []
    for i, (label, shown, share, key) in enumerate(rows):
        y = 124 + i * 40
        b += [text(20, y, label, 14), (marked(2.6 + i, 386, y, shown, 14, anchor="end", length=.4) if key else
              fade(1.6 + i, text(388, y, shown, 14, "ink", 700, "end"))),
              bar(20, y + 8, 370, 9), grow(.8 + i, 20, y + 8, 370 * share, 9, "key" if key else "mute")]
    return b + [text(20, 214, note, 12.5, "soft")]


def fed_derma():
    b, sx, sy = [], 304, 152
    for i, y in enumerate((112, 128, 144, 160, 176, 192)):
        b += [f'<path d="M212 {y}L{sx-22} {sy}" stroke="{{line}}" stroke-width="1.5"/>',
              f'<rect x="201" y="{y-5.5}" width="11" height="11" fill="{{mute}}"/>',
              f'<circle class="p" style="--x:{sx-22-212}px;--y:{sy-y}px;animation-delay:{i*.3:.2f}s" cx="212" cy="{y}" r="3.5" fill="{{key}}"/>']
    css.append("@keyframes p{0%{opacity:0;transform:none}15%{opacity:1}85%{opacity:1}100%{opacity:0;transform:translate(var(--x),var(--y))}}"
               ".p{opacity:0;animation:p 2.8s ease-in-out infinite}")
    b += [f'<rect x="{sx-22}" y="{sy-20}" width="98" height="40" fill="{{key}}"/>', text(sx + 27, sy + 5, "One model", 14, "paper", 700, "middle"),
          marked(1.2, 23, 142, "66% leaked", 22), text(20, 166, "of the usual test images,", 13.5, "soft"), text(20, 184, "so I made a clean split", 13.5, "soft"),
          text(20, 214, "Six hospital collections, images stay separate", 12.5, "soft")]
    card("fed-derma", "Federated learning", "fed-derma", ["Trains one model on six separate datasets, and", "exposes a leak in the usual benchmark."], b)


def summaries():
    zero, k, y = 74, 42, 148
    cls = step(3, 5, f"transform:translateX({6.9*k:.1f}px)", "transform:none")
    b = [text(20, 118, "Llama lead over MedGemma, ROUGE-1", 13, "soft"),
         text(388, 118, "+5.8 as written", 13.5, "ink", 700, "end"), bar(20, y, 370, 2), bar(zero - 1, y - 9, 2, 20, "mute"),
         f'<circle cx="{zero+5.8*k:.1f}" cy="{y+1}" r="6" fill="{{paper}}" stroke="{{mute}}" stroke-width="2"/>',
         f'<circle class="{cls}" cx="{zero-1.1*k:.1f}" cy="{y+1}" r="8" fill="{{key}}"/>',
         marked(5, 23, y + 34, "−1.1 at the same length", 14), text(20, 214, "Three local models, 500 cases", 12.5, "soft")]
    card("summaries", "LLM evaluation", "Local LLM Benchmark", ["The popular score picked a winner. At equal", "length, that winner lost."], b)


if __name__ == "__main__":
    prior_auth()
    medcite()
    neuroscan()
    fed_derma()
    summaries()
    card("fake-news", "Search and ranking", "Fake News Detector", ["Finds the fact check that matches a claim,", "among 37,264 published ones."],
         two_bars((("Keyword search", "73%", .73, False), ("My search", "88%", .88, True)), "Right fact check ranked first, 209 test tweets"))
    card("fl-dermabench", "Federated learning, team of four", "FL-DermaBench", ["Compares ways to train across hospitals that", "are slow and see different patients."],
         two_bars((("FedAvg", "0.862", .862, False), ("FedProx", "0.919", .919, True)), "AUC with very different data and 80% slow hospitals"))
