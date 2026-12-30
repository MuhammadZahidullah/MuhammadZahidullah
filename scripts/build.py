"""Draws the animated SVGs in assets/.

Run:  pip install fonttools brotli uharfbuzz && python scripts/build.py

Text is converted to outlines because GitHub shows SVGs as images, which
cannot load web fonts. Without an animation preference (or with reduced
motion) every drawing rests on a complete, readable still frame.
"""
import io
from pathlib import Path

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
FONTS = ROOT / "scripts" / "fonts"

GREEN, DEEP, PAPER, INK = "#14532d", "#0d3b20", "#f6f5ef", "#1b211d"
MUTED, WASH, MINT, LINE = "#58615b", "#e4ebe1", "#8ccba0", "#d9dad0"


def load(name, weight=None):
    tt = TTFont(FONTS / name)
    tt.flavor = None
    buf = io.BytesIO()
    tt.save(buf)
    font = hb.Font(hb.Face(buf.getvalue()))
    if weight:
        font.set_variations({"wght": weight})
    return font


SERIF = load("young-serif.woff2")
SANS = load("hanken-grotesk.woff2", 450)
BOLD = load("hanken-grotesk.woff2", 650)
URDU = load("nastaliq-suffah.woff2")
ARABIC = load("amiri-suffah.woff2")


def text(s, x, y, size, fill=INK, font=SANS, anchor="start"):
    buf = hb.Buffer()
    buf.add_str(s)
    buf.guess_segment_properties()
    hb.shape(font, buf)
    k = size / font.face.upem
    width = sum(p.x_advance for p in buf.glyph_positions) * k
    x -= {"start": 0, "middle": width / 2, "end": width}[anchor]
    pen = SVGPathPen(None, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        if info.codepoint == 0:
            raise ValueError(f"font has no glyph for part of {s!r}")
        shift = (k, 0, 0, -k, x + pos.x_offset * k, y - pos.y_offset * k)
        font.draw_glyph_with_pen(info.codepoint, TransformPen(pen, shift))
        x += pos.x_advance * k
    return f'<path fill="{fill}" d="{pen.getCommands()}"/>'


def rect(x, y, w, h, r, fill, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" {extra}/>'


class Scene:
    """Collects shapes and the looping keyframes that drive them."""

    def __init__(self, seconds, still):
        self.t, self.still, self.css, self.n = seconds, still, [], 0

    def _animate(self, frames, easing="ease-in-out"):
        self.n += 1
        name = f"a{self.n}"
        body = "".join(f"{100 * t / self.t:.2f}%{{{css}}}" for t, css in frames)
        self.css.append(
            f"@keyframes {name}{{{body}}}.{name}{{animation:{name} {self.t}s {easing} infinite}}"
        )
        return name

    def show(self, start, end, content, fade=0.25):
        """Visible from start to end seconds."""
        on, off = "opacity:1", "opacity:0"
        frames = [(0, on if start <= 0 else off)]
        if start > 0:
            frames += [(start, off), (start + fade, on)]
        if end < self.t:
            frames += [(end, on), (end + fade, off), (self.t, off)]
        else:
            frames += [(self.t - fade, on), (self.t, on if start <= 0 else off)]
        rest = 1 if start <= self.still < end else 0
        return f'<g class="{self._animate(frames)}" opacity="{rest}">{content}</g>'

    def tap(self, at, x, y):
        """A fingertip ring that lands on a button."""
        big, small = "transform:scale(1.8);opacity:0", "transform:scale(1);opacity:.9"
        name = self._animate(
            [(0, big), (at - 0.5, big), (at, small), (at + 0.35, big), (self.t, big)]
        )
        return (
            f'<g transform="translate({x} {y})"><circle class="{name}" opacity="0" r="15" '
            f'fill="{MINT}" fill-opacity=".45" stroke="{GREEN}" stroke-width="2"/></g>'
        )

    def travel(self, start, end, a, b):
        """A dot that carries a change from a to b."""
        at = lambda p, o: f"transform:translate({p[0]}px,{p[1]}px);opacity:{o}"
        name = self._animate(
            [(0, at(a, 0)), (start - 0.01, at(a, 0)), (start, at(a, 1)),
             (end, at(b, 1)), (end + 0.15, at(b, 0)), (self.t, at(b, 0))]
        )
        return f'<circle class="{name}" opacity="0" r="7" fill="{PAPER}"/>'

    def svg(self, w, h, title, desc, body):
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" '
            f'aria-labelledby="t d"><title id="t">{title}</title><desc id="d">{desc}</desc>'
            f"<style>@media (prefers-reduced-motion:no-preference){{{''.join(self.css)}}}</style>"
            f"{body}</svg>\n"
        )


# --- Hero: one HireNear booking, seen from both sides -----------------------

PW, PH = 176, 316  # phone size
SENT, ACCEPTED, DONE = 3.2, 6.4, 10.0  # when both phones show each status


def phone(x, y, heading, screens):
    return (
        rect(x, y, PW, PH, 24, DEEP, f'stroke="{MINT}" stroke-width="2"')
        + rect(x + 8, y + 8, PW - 16, PH - 16, 17, PAPER)
        + text(heading, x + 22, y + 46, 21, GREEN, SERIF)
        + screens
    )


def button(x, y, label):
    return rect(x + 20, y + 244, PW - 40, 46, 12, GREEN) + text(
        label, x + PW / 2, y + 273, 18, PAPER, BOLD, "middle"
    )


def badge(x, y, label, solid=False):
    return rect(x + 20, y + 244, PW - 40, 46, 23, MINT if solid else WASH) + text(
        label, x + PW / 2, y + 273, 18, INK if solid else GREEN, BOLD, "middle"
    )


def job(x, y):
    return (
        rect(x + 20, y + 66, PW - 40, 112, 12, WASH)
        + text("Electrician", x + 32, y + 97, 19, INK, BOLD)
        + text("Tomorrow", x + 32, y + 128, 18, MUTED)
        + text("10:00", x + 32, y + 156, 18, MUTED)
    )


def star(cx, cy, fill):
    pts = "0,-10 2.9,-3.6 9.8,-3 4.6,1.7 6.2,8.4 0,4.8 -6.2,8.4 -4.6,1.7 -9.8,-3 -2.9,-3.6"
    return f'<polygon transform="translate({cx} {cy})" points="{pts}" fill="{fill}"/>'


def booking(sc, cust, work, record, rec_size, ports):
    """Two phones and the shared record. ports = customer, record-in, record-out, worker."""
    (cx, cy), (wx, wy), (rx, ry), (rw, rh) = cust, work, record, rec_size
    pc, ra, rb, pw = ports
    end = sc.t
    out = [
        f'<path d="M{pc[0]} {pc[1]}L{ra[0]} {ra[1]}M{rb[0]} {rb[1]}L{pw[0]} {pw[1]}" '
        f'stroke="{MINT}" stroke-width="2" stroke-dasharray="2 7" stroke-linecap="round"/>'
    ]
    for start, stop, a, b in [
        (1.8, 2.5, pc, ra), (2.5, 3.2, rb, pw),
        (5.0, 5.7, pw, rb), (5.7, 6.4, ra, pc),
        (8.6, 9.3, pw, rb), (9.3, 10.0, ra, pc),
    ]:
        out.append(sc.travel(start, stop, a, b))

    # The record
    out.append(rect(rx, ry, rw, rh, 14, PAPER))
    out.append(text("Booking", rx + 18, ry + 36, 21, GREEN, SERIF))
    wide = rw > 200
    if wide:
        out.append(text("One Firestore document", rx + 18, ry + 66, 17, MUTED))
        out.append(text("for both phones", rx + 18, ry + 90, 17, MUTED))
    sx, sy, step = (rx + rw - 142, ry + 14, 34) if wide else (rx + 12, ry + 56, 42)
    for i, (label, on, off) in enumerate(
        [("pending", 2.5, 5.7), ("accepted", 5.7, 9.3), ("completed", 9.3, end)]
    ):
        y = sy + i * step
        w = 130 if wide else rw - 24
        out.append(text(label, sx + 14, y + 22, 18, MUTED))
        out.append(sc.show(on, off, rect(sx, y, w, 32, 9, GREEN)
                           + text(label, sx + 14, y + 22, 18, PAPER, BOLD)))

    customer = (
        job(cx, cy)
        + sc.show(0, SENT - 0.2, button(cx, cy, "Book"))
        + sc.show(SENT - 0.2, ACCEPTED, badge(cx, cy, "Pending"))
        + sc.show(ACCEPTED, DONE, badge(cx, cy, "Accepted", True))
        + sc.show(DONE, end, badge(cx, cy, "Completed", True))
        + sc.show(DONE, end, "".join(star(cx + 38 + i * 25, cy + 211, LINE) for i in range(5)))
        + "".join(sc.show(DONE + 0.6 + i * 0.15, end, star(cx + 38 + i * 25, cy + 211, GREEN), 0.12)
                  for i in range(5))
        + sc.tap(1.6, cx + PW / 2, cy + 267)
    )
    empty = text("No new", wx + 22, wy + 100, 18, MUTED) + text("requests", wx + 22, wy + 124, 18, MUTED)
    worker = (
        sc.show(0, SENT - 0.25, empty)
        + sc.show(SENT, end, job(wx, wy))
        + sc.show(SENT, 5.0, button(wx, wy, "Accept"))
        + sc.show(5.0, 8.6, button(wx, wy, "Complete job"))
        + sc.show(8.6, end, badge(wx, wy, "Job done", True))
        + sc.tap(4.8, wx + PW / 2, wy + 267)
        + sc.tap(8.4, wx + PW / 2, wy + 267)
    )
    out.append(phone(cx, cy, "Customer", customer))
    out.append(phone(wx, wy, "Worker", worker))
    return "".join(out)


HERO = (
    "Muhammad Zahidullah, software engineer building Flutter and Firebase apps",
    "Animation of a HireNear booking. A customer books an electrician, the shared "
    "Firestore record moves from pending to accepted to completed, and the customer "
    "and worker phones follow it.",
)


def hero_wide():
    sc = Scene(14, still=7)
    y, mid = 72, 230
    body = (
        rect(0, 0, 1200, 460, 28, GREEN)
        + text("Muhammad", 60, 178, 66, PAPER, SERIF)
        + text("Zahidullah", 60, 250, 66, PAPER, SERIF)
        + text("Software engineer building", 62, 308, 26, WASH)
        + text("Flutter and Firebase apps", 62, 342, 26, WASH)
        + booking(sc, (536, y), (968, y), (764, 132), (152, 196),
                  ((712, mid), (764, mid), (916, mid), (968, mid)))
    )
    return sc.svg(1200, 460, *HERO, body)


def hero_narrow():
    sc = Scene(14, still=7)
    body = (
        rect(0, 0, 440, 770, 24, GREEN)
        + text("Muhammad", 28, 84, 56, PAPER, SERIF)
        + text("Zahidullah", 28, 144, 56, PAPER, SERIF)
        + text("Software engineer building", 30, 192, 23, WASH)
        + text("Flutter and Firebase apps", 30, 221, 23, WASH)
        + booking(sc, (28, 424), (236, 424), (28, 256), (384, 124),
                  ((116, 424), (116, 380), (324, 380), (324, 424)))
    )
    return sc.svg(440, 770, *HERO, body)


# --- Suffah Education: three languages, and a rule that guards each class ---

THEMES = {
    "light": dict(bg=WASH, ink=INK, accent=GREEN, muted=MUTED, row=PAPER, on=PAPER),
    "dark": dict(bg="#213027", ink="#eceee7", accent=MINT, muted="#a5aea7", row="#171b18", on=INK),
}


def suffah(theme, narrow):
    c, sc = THEMES[theme], Scene(12, still=1)
    w, h = (440, 470) if narrow else (1200, 320)
    x, base = (28, 92) if narrow else (60, 150)
    size = 42 if narrow else 58
    names = [
        text("Suffah Education", x, base, size, c["ink"], SERIF),
        text("صفہ ایجوکیشن", x, base - 6, size * 0.92, c["ink"], URDU),
        text("تعليم الصفة", x, base - size * 0.24, size * 1.05, c["ink"], ARABIC),
    ]
    out = [rect(0, 0, w, h, 24 if narrow else 28, c["bg"])]
    out += [sc.show(i * 4, (i + 1) * 4 - 0.3, n, 0.3) for i, n in enumerate(names)]
    s = 21 if narrow else 25
    out.append(text("Madrasa management in English,", x, base + 58, s, c["muted"]))
    out.append(text("Urdu and Arabic", x, base + 58 + s * 1.35, s, c["muted"]))

    lx, ly, lw = (28, 254, 384) if narrow else (690, 58, 450)
    out.append(text("A teacher opens a class", lx, ly, 21, c["ink"], BOLD))
    rows = [("Class 3", True), ("Class 4", True), ("Class 5", False)]
    for i, (label, ok) in enumerate(rows):
        y = ly + 22 + i * 62
        word = "Assigned" if ok else "Blocked"
        out.append(rect(lx, y, lw, 52, 12, c["row"]))
        out.append(text(label, lx + 20, y + 33, 20, c["ink"]))
        if ok:
            tag = rect(lx + lw - 126, y + 9, 114, 34, 10, c["accent"])
            tag += text(word, lx + lw - 69, y + 32, 18, c["on"], BOLD, "middle")
        else:
            tag = rect(lx + lw - 125, y + 10, 112, 32, 10, "none",
                       f'stroke="{c["muted"]}" stroke-width="2"')
            tag += text(word, lx + lw - 69, y + 32, 18, c["muted"], BOLD, "middle")
        # Each check lands once per loop, then stays.
        out.append(check(sc, 0.8 + i * 0.9, tag))
    return sc.svg(
        w, h, "Suffah Education",
        "The app's name changes between English, Urdu and Arabic. Beside it, a teacher "
        "can open the two classes assigned to them and is blocked from a third.",
        "".join(out),
    )


def check(sc, at, content):
    off, on = "opacity:0", "opacity:1"
    name = sc._animate([(0, off), (at, off), (at + 0.3, on), (sc.t - 0.3, on), (sc.t, off)])
    return f'<g class="{name}">{content}</g>'


if __name__ == "__main__":
    files = {"hero.svg": hero_wide(), "hero-mobile.svg": hero_narrow()}
    for theme in THEMES:
        files[f"suffah-{theme}.svg"] = suffah(theme, False)
        files[f"suffah-{theme}-mobile.svg"] = suffah(theme, True)
    for name, svg in files.items():
        (ROOT / "assets" / name).write_text(svg, encoding="utf-8")
        print(f"{name}: {len(svg) / 1024:.0f} KB")
