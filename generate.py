#!/usr/bin/env python3
"""Generate entry.png — front page summing up Friday 4 December 2026.

Fresh build for comp news-image-20261204. All stories verified Dec 5, 2026
against AP / Reuters / The Guardian wire reporting of Dec 4:
  - Papua unrest: 62 dead (54 civilians, 2 TNI, 13 police), 69 injured,
    11,111 displaced, 39 dead in Wamena (Indonesian police, Dec 4).
  - Sarov blast: 5 killed, gunpowder charge, no radiation leaked (AP, Dec 4).
  - Gaza force: could enter within a month; up to 500 troops in 30-60 days,
    starting in Rafah (Board of Peace chief to AP, Dec 4).
  - Houthi strike on Saudi base kills Syria's navy commander + 3 officers
    (officials to AP, reported Dec 4).
  - Edmundo Gonzalez returns to Venezuela from exile (AP, Dec 4).
  - Philippine VP testifies at impeachment trial, unexplained-wealth charge
    (AP, Dec 4).
  - Bitcoin crashes below $42,000, ~-16% in 24h (CoinDesk, Dec 4).
  - Sydney 39C heatwave; Kremlin fake Macron-Burnham transcript denounced;
    UN urges human control of nuclear arms (AP, Dec 4).
Deterministic: fixed layout, fixed strings, no randomness, no timestamps,
no network. Run twice -> identical bytes.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (20, 20, 20)
RED = (176, 30, 30)
GREY = (90, 86, 78)
LIGHT = (203, 194, 176)
DARK = (20, 20, 20)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap, returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit_lines(draw, text, fnt, max_w, max_lines, min_size, path):
    """Shrink font until text fits max_w in at most max_lines lines."""
    size = fnt.size
    while size > min_size:
        f = font(path, size)
        if len(wrap(draw, text, f, max_w)) <= max_lines:
            return f, wrap(draw, text, f, max_w)
        size -= 2
    f = font(path, min_size)
    return f, wrap(draw, text, f, max_w)


def draw():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 36  # margin
    rx = W - mx

    # ---------- masthead ----------
    d.line([(mx, 30), (rx, 30)], fill=INK, width=3)
    f_mast = font(SERIF, 62)
    title = "THE WORLD IN ONE IMAGE"
    tw = d.textlength(title, font=f_mast)
    d.text(((W - tw) / 2, 38), title, font=f_mast, fill=INK)
    f_date = font(SANS_B, 21)
    d.text((mx, 116), "FRIDAY, 4 DECEMBER 2026", font=f_date, fill=RED)
    tag = "ONE DAY  ·  ONE IMAGE"
    d.text((rx - d.textlength(tag, font=f_date), 116), tag, font=f_date, fill=INK)
    d.line([(mx, 146), (rx, 146)], fill=INK, width=2)
    d.line([(mx, 151), (rx, 151)], fill=INK, width=1)

    # ---------- hero: Papua ----------
    hy = 168
    d.rectangle([(mx, hy), (mx + 7, hy + 296)], fill=RED)
    hx = mx + 24
    hw = 640
    f_kick = font(SANS_B, 21)
    d.text((hx, hy + 2), "INDONESIA  —  UNREST IN PAPUA", font=f_kick, fill=RED)
    f_head, lines = fit_lines(d, "62 dead as Papua unrest spreads",
                              font(SERIF, 72), hw, 2, 44, SERIF)
    y = hy + 34
    for ln in lines:
        d.text((hx, y), ln, font=f_head, fill=INK)
        y += f_head.size + 4
    f_deck = font(SANS, 23)
    deck = ("Police blame a hoax that 18 students were killed in Kendari. "
            "Wamena counts 39 of the dead; 69 are hurt and 11,111 have "
            "fled their homes.")
    y += 8
    for ln in wrap(d, deck, f_deck, hw):
        d.text((hx, y), ln, font=f_deck, fill=INK)
        y += 30
    # hero right: giant 62 + stats
    gx = 730
    f_big = font(SERIF, 215)
    d.text((gx, hy - 8), "62", font=f_big, fill=RED)
    f_stat = font(SANS_B, 24)
    d.text((gx + 4, hy + 218), "DEAD", font=f_stat, fill=INK)
    f_stat2 = font(SANS_B, 22)
    d.text((gx + 4, hy + 250), "39 in Wamena", font=f_stat2, fill=INK)
    d.text((gx + 4, hy + 276), "11,111 displaced", font=f_stat2, fill=INK)

    d.line([(mx, 482), (rx, 482)], fill=INK, width=2)

    # ---------- row 2: two cells ----------
    ry = 500
    cw = (rx - mx - 24) // 2
    cells2 = [
        ("RUSSIA  —  SAROV",
         "Blast kills 5 at Russia's nuclear arms centre",
         "A gunpowder charge detonates at a conventional-weapons shop in "
         "the closed city. Officials insist no radiation leaked."),
        ("GAZA",
         "Gaza force \u2018could enter within a month\u2019",
         "Board of Peace chief tells AP up to 500 troops could deploy in "
         "30\u201360 days, starting in Rafah."),
    ]
    for i, (kick, head, deck) in enumerate(cells2):
        x = mx + i * (cw + 24)
        d.text((x, ry), kick, font=f_kick, fill=RED)
        f_h, hlines = fit_lines(d, head, font(SERIF, 37), cw, 2, 28, SERIF)
        yy = ry + 30
        for ln in hlines:
            d.text((x, yy), ln, font=f_h, fill=INK)
            yy += f_h.size + 3
        yy += 4
        f_d = font(SANS, 20)
        for ln in wrap(d, deck, f_d, cw):
            d.text((x, yy), ln, font=f_d, fill=GREY)
            yy += 26
        if i == 0:
            d.line([(mx + cw + 12, ry), (mx + cw + 12, ry + 190)],
                   fill=LIGHT, width=2)

    d.line([(mx, 706), (rx, 706)], fill=INK, width=2)

    # ---------- row 3: three cells ----------
    ry3 = 724
    cw3 = (rx - mx - 48) // 3
    cells3 = [
        ("YEMEN  —  IRAN WAR",
         "Houthis hit Saudi base; Syria navy chief killed",
         "Strike kills Syria's navy commander and three officers, "
         "officials tell AP."),
        ("VENEZUELA",
         "Gonz\u00e1lez comes home",
         "Edmundo Gonz\u00e1lez, widely recognised as the election winner, "
         "returns from exile."),
        ("PHILIPPINES",
         "VP testifies at impeachment trial",
         "Vice-president answers a charge of unexplained wealth."),
    ]
    for i, (kick, head, deck) in enumerate(cells3):
        x = mx + i * (cw3 + 24)
        d.text((x, ry3), kick, font=f_kick, fill=RED)
        f_h, hlines = fit_lines(d, head, font(SERIF, 30), cw3, 3, 24, SERIF)
        yy = ry3 + 30
        for ln in hlines:
            d.text((x, yy), ln, font=f_h, fill=INK)
            yy += f_h.size + 3
        yy += 4
        f_d = font(SANS, 19)
        for ln in wrap(d, deck, f_d, cw3):
            d.text((x, yy), ln, font=f_d, fill=GREY)
            yy += 25
        if i < 2:
            d.line([(x + cw3 + 12, ry3), (x + cw3 + 12, ry3 + 168)],
                   fill=LIGHT, width=2)

    # ---------- bottom strip ----------
    by = 908
    d.rectangle([(mx, by), (rx, by + 76)], fill=DARK)
    f_also = font(SANS_B, 19)
    f_also2 = font(SANS, 19)
    d.text((mx + 14, by + 10), "ALSO:  ", font=f_also, fill=(232, 196, 90))
    line1 = ("Bitcoin crashes below $42,000 (\u221216% in a day)  \u00b7  "
             "Sydney bakes at 39\u00b0C")
    d.text((mx + 14 + d.textlength("ALSO:  ", font=f_also), by + 10),
           line1, font=f_also2, fill=(247, 243, 234))
    line2 = ("Kremlin's fake Macron transcript denounced  \u00b7  "
             "UN: humans must control nuclear arms")
    d.text((mx + 14, by + 40), line2, font=f_also2, fill=(247, 243, 234))

    # ---------- footer ----------
    f_foot = font(SANS, 15)
    foot = ("Sources: AP  \u00b7  Reuters  \u00b7  The Guardian  —  "
            "figures as reported Friday 4 December 2026")
    d.text((mx, 996), foot, font=f_foot, fill=GREY)

    return img


if __name__ == "__main__":
    out = os.environ.get("OUT", "entry.png")
    img = draw()
    img.save(out, "PNG")
    print("wrote", out, img.size, os.path.getsize(out), "bytes")
