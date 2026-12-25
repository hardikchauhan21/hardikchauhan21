"""Draws the pictures on the profile page: python assets/build.py

Every picture is saved twice, for GitHub's light and dark mode.
"""
from pathlib import Path

OUT = Path(__file__).parent
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"
MODES = {
    "light": dict(bg="#f4f8fb", line="#cfdce6", ink="#0b1f2e", soft="#4a6072", accent="#0369a1",
                  track="#d5e2ec", mute="#8aa0b2", scan="#0f2536", brain="#29465c", fold="#4b6d86"),
    "dark": dict(bg="#0c1720", line="#223645", ink="#eef6fb", soft="#9db2c2", accent="#38bdf8",
                 track="#1d303e", mute="#5f7789", scan="#050c12", brain="#1f3646", fold="#40607a"),
}


def text(x, y, s, size=14, fill="soft", weight=400, anchor="start"):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" fill="{{{fill}}}">{s}</text>'


def bar(x, y, w, h, fill):
    return f'<rect x="{x}" y="{y}" width="{w:.1f}" height="{h}" rx="3" fill="{{{fill}}}"/>'


def save(name, w, h, label, body):
    for mode, colors in MODES.items():
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
               f'role="img" aria-label="{label}" font-family="{SANS}">'
               f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="12" fill="{{bg}}" stroke="{{line}}"/>'
               + "".join(body) + "</svg>\n")
        for key, value in colors.items():
            svg = svg.replace("{" + key + "}", value)
        (OUT / f"{name}-{mode}.svg").write_text(svg)


def banner():
    b = [text(36, 84, "Hardik Chauhan", 46, "ink", 700),
         text(38, 122, "I build AI systems, then test", 21, "ink"),
         text(38, 150, "whether their good scores are real.", 21, "ink"),
         text(38, 202, "AI/ML and software engineering", 15),
         text(38, 224, "B.Tech Computer Science (AI &amp; ML), UPES Dehradun, 2027", 15)]
    # a brain scan with the tumor painted out
    b += ['<rect x="478" y="36" width="126" height="188" rx="10" fill="{scan}"/>',
          '<ellipse cx="541" cy="130" rx="47" ry="62" fill="{brain}" stroke="{fold}" stroke-width="2.5"/>',
          '<path d="M541 70V190M524 80q-14 12-4 24t-8 24M514 146q12 8 6 22M558 80q14 12 4 24M566 152q-12 6-6 20" '
          'fill="none" stroke="{fold}" stroke-width="2.5" stroke-linecap="round"/>',
          '<rect x="551" y="106" width="34" height="34" rx="4" fill="{scan}" stroke="#38bdf8" stroke-width="2" stroke-dasharray="5 4"/>']
    b += [text(624, 52, "I covered the tumor.", 15, "ink", 600),
          text(624, 72, "Did the model still see it?", 15, "ink", 600),
          text(624, 112, "First model", 13), text(804, 112, "94% said yes", 13, "ink", 600, "end"),
          bar(624, 121, 180, 12, "track"), bar(624, 121, 180 * .945, 12, "mute"),
          text(624, 166, "After retraining", 13), text(804, 166, "11%", 13, "ink", 600, "end"),
          bar(624, 175, 180, 12, "track"), bar(624, 175, 180 * .109, 12, "accent"),
          text(624, 214, "From my NeuroScan AI project", 12)]
    save("banner", 840, 260, "Hardik Chauhan. I build AI systems, then test whether their good scores are real.", b)


def card(name, title, lines, alt, chart):
    b = [text(22, 38, title, 19, "ink", 700)]
    b += [text(22, 62 + 20 * i, s, 14) for i, s in enumerate(lines)]
    save(name, 410, 196, alt, b + chart)


def pair(rows, top):
    """Two labelled bars on the same scale."""
    out = []
    for i, (label, shown, share, fill) in enumerate(rows):
        y = top + i * 37
        out += [text(22, y, label, 13), text(388, y, shown, 13, "ink", 600, "end"),
                bar(22, y + 7, 366, 9, "track"), bar(22, y + 7, 366 * share, 9, fill)]
    return out


def cards():
    squares = [text(22, 124, "33 of 40 hard cases right", 14, "ink", 600),
               text(388, 124, "one prompt: 24", 13, "soft", 400, "end")]
    for i in range(40):
        squares.append(bar(22 + (i % 20) * 18.4, 138 + (i // 20) * 19, 15, 15, "accent" if i < 33 else "track"))
    card("prior-auth", "Prior Authorization Agent",
         ["An LLM agent finds proof in patient notes.", "Code checks each quote. A person decides."],
         "Prior Authorization Agent", squares)

    x, parts = 22, []
    for n, fill in ((21, "accent"), (19, "fold"), (3, "ink"), (57, "track")):
        w = 3.6 * n
        parts.append(f'<rect x="{x:.1f}" y="124" width="{w:.1f}" height="16" rx="2" fill="{{{fill}}}"/>')
        x += w + 2
    parts += [text(22, 114, "100 unseen questions, graded by an AI", 13)]
    for x, fill, s in ((22, "accent", "21 correct"), (113, "fold", "19 partly"), (198, "ink", "3 wrong"), (276, "track", "57 refused")):
        parts += [f'<rect x="{x}" y="157" width="10" height="10" rx="2" fill="{{{fill}}}"/>', text(x + 15, 167, s, 13, "ink")]
    card("medcite", "MedCite", ["Answers health questions from NIH, CDC and", "FDA pages, or refuses if it finds no proof."],
         "MedCite", parts)

    dots = [text(22, 114, "Brain tumors found at new hospitals", 13)]
    for i, (label, a, z) in enumerate((("Contrast MRI", 20, 59), ("FLAIR MRI", 34, 88))):
        y, x0, k = 138 + i * 30, 120, 2.35
        dots += [text(22, y + 5, label, 13),
                 f'<line x1="{x0+a*k}" x2="{x0+z*k}" y1="{y}" y2="{y}" stroke="{{accent}}" stroke-width="3"/>',
                 f'<circle cx="{x0+a*k}" cy="{y}" r="5" fill="{{mute}}"/><circle cx="{x0+z*k}" cy="{y}" r="6" fill="{{accent}}"/>',
                 text(x0 + a * k - 10, y + 5, f"{a}%", 13, "soft", 400, "end"), text(x0 + z * k + 11, y + 5, f"{z}%", 13, "ink", 600)]
    card("neuroscan", "NeuroScan AI", ["Screens brain MRI and breast ultrasound for", "tumors, with an outline and a heatmap."],
         "NeuroScan AI", dots)

    card("fed-derma", "fed-derma", ["I found a data leak in a common skin-image", "benchmark, then measured the methods again."],
         "fed-derma",
         [text(22, 140, "66%", 38, "accent", 700), text(118, 122, "of test images show a lesion", 14, "ink", 600),
          text(118, 141, "that is also in training", 14, "ink", 600),
          bar(22, 158, 366, 9, "track"), bar(22, 158, 366 * .66, 9, "accent")])

    card("fl-dermabench", "FL-DermaBench", ["Hospitals train one skin model together and", "keep their images. Built in a team of four."],
         "FL-DermaBench", pair([("FedProx, very different hospitals", "0.919 AUC", .919, "accent"),
                                ("FedAvg, same setting", "0.862 AUC", .862, "mute")], 116))

    zero = 215
    card("summaries", "Clinical summarization", ["Three small LLMs write hospital summaries.", "The top score came mostly from length."],
         "Clinical summarization",
         [text(22, 114, "Llama lead over MedGemma, ROUGE-1 points", 13),
          text(22, 140, "As written", 13), bar(zero, 129, 5.8 * 21, 13, "mute"), text(zero + 5.8 * 21 + 8, 140, "+5.8", 13, "ink", 600),
          text(22, 170, "Same length", 13), bar(zero - 1.1 * 21, 159, 1.1 * 21, 13, "accent"), text(zero - 1.1 * 21 - 8, 170, "−1.1", 13, "ink", 600, "end"),
          f'<line x1="{zero}" x2="{zero}" y1="124" y2="178" stroke="{{mute}}"/>'])


if __name__ == "__main__":
    banner()
    cards()
