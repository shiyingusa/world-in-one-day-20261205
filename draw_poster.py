#!/usr/bin/env python3
"""Draw 'The World in One Day' - Saturday, 5 December 2026.

Fresh, self-contained poster renderer. All facts come from the verified
brief for this edition; nothing is invented. Unverified claims are labelled
as claims on the poster itself.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

PAPER = (248, 244, 236)
INK = (26, 26, 26)
NAVY = (22, 35, 63)
GOLD = (201, 162, 39)
RED = (166, 30, 30)
MUTED = (90, 86, 78)
RULE = (190, 182, 168)
CARD = (255, 255, 255)

SERIF_B = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf"
SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        cur = ""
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


def draw_wrapped(draw, x, y, text, fnt, max_w, fill, leading, max_lines=None):
    lines = wrap(draw, text, fnt, max_w)
    if max_lines is not None and len(lines) > max_lines:
        raise ValueError(f"text overflows: {len(lines)} lines > {max_lines}: {text[:60]!r}")
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 36  # side margin

    # ---------- Masthead ----------
    d.rectangle([0, 0, W, 116], fill=NAVY)
    d.rectangle([0, 116, W, 120], fill=GOLD)
    title_f = font(SERIF_B, 56)
    title = "THE WORLD IN ONE DAY"
    tw = d.textlength(title, font=title_f)
    d.text(((W - tw) / 2, 14), title, font=title_f, fill=(255, 255, 255))
    date_f = font(SANS, 21)
    date = "Saturday, 5 December 2026  ·  World news in one page"
    dw = d.textlength(date, font=date_f)
    d.text(((W - dw) / 2, 82), date, font=date_f, fill=(214, 196, 140))

    # ---------- Lead story ----------
    y = 130
    d.rectangle([mx, y, W - mx, y + 190], fill=CARD, outline=RULE, width=1)
    d.rectangle([mx, y, mx + 6, y + 190], fill=RED)
    lx = mx + 22
    kick_f = font(SANS_B, 15)
    d.text((lx, y + 11), "LEAD  ·  FORT HOOD, TEXAS", font=kick_f, fill=RED)
    head_f = font(SANS_B, 28)
    y = draw_wrapped(d, lx, y + 34, "First U.S. military execution since 1961: "
                     "Nidal Hasan put to death by firing squad",
                     head_f, W - mx - lx - 16, INK, 33, max_lines=2)
    body_f = font(SERIF, 17)
    draw_wrapped(d, lx, y + 6,
                 "Former Army Maj. Nidal Hasan, 56, was executed at Fort Hood, Texas, on "
                 "Saturday and pronounced dead at 1:17 p.m. CT — the first U.S. military "
                 "execution since 1961 and the first by firing squad since WWII. The Supreme "
                 "Court denied his second emergency appeal shortly before. Hasan killed 13 "
                 "and wounded 30+ in the 2009 attack; President Trump approved the "
                 "execution in October.",
                 body_f, W - mx - lx - 16, INK, 22, max_lines=4)

    # ---------- Two-column grid of short items ----------
    items = [
        ("HORMUZ", "Iran claims 5 more tankers hit in Hormuz",
         "The IRGC Navy said five oil tankers exploded and caught fire east of the "
         "Strait of Hormuz during ship-to-ship transfers. It named no ships and gave "
         "no cause; AP could not verify the claim."),
        ("PAKISTAN", "8 hostages executed at Reko Diq mine",
         "Gunmen seized about 30 workers at the Reko Diq mine and executed "
         "8 hostages — 1 Australian, 2 South Africans, 5 Pakistanis — before "
         "troops killed all 7 attackers and rescued the rest."),
        ("CHINA", "26 dead in Fujian tunnel fire",
         "A truck caught fire in the Jikeng Tunnel in Fuding, Fujian, late Friday; "
         "most victims were passengers on a bus behind it. 22 died at the scene, "
         "4 more in hospital. The driver was detained."),
        ("UKRAINE", "MI6 chief: 600,000 Russian troops killed",
         "MI6 chief Blaise Metreweli said at the Doha Forum that more than 600,000 "
         "Russian troops have been killed in Ukraine since Feb 2022, part of over "
         "1.6 million Russian casualties."),
        ("UKRAINE", "2 killed as missiles hit Kyiv",
         "Russian ballistic missiles struck Kyiv overnight, killing 2 and wounding 17, "
         "Ukrainian officials said. Homes were hit in the Dniprovskyi district."),
        ("SAUDI ARABIA", "Missile hits Farasan Port pier",
         "The Saudi-led coalition said a Houthi ballistic missile struck a pier at "
         "Farasan Port, causing limited damage and no injuries. The Houthis claimed "
         "extensive damage; AP could not verify either claim."),
        ("SPACE", "China samples asteroid Kamo'oalewa",
         "China's Tianwen-2 collected its first samples from asteroid "
         "Kamo'oalewa at 03:59 UTC — the smallest body ever sampled and China's "
         "first asteroid sample. Samples return in Nov 2027."),
        ("WASHINGTON", "Waltz named press secretary",
         "President Trump named UN Ambassador Mike Waltz as press secretary "
         "from Jan 1, 2027. Waltz was national security adviser when a "
         "journalist was added to a Signal chat on military strikes."),
        ("MARKETS", "Nvidia to file 10-Q late",
         "Nvidia will file its 10-Q late — its first missed quarterly deadline "
         "since Sept 2006 — citing internal-control weaknesses in a board probe "
         "of CEO Jensen Huang. Shares fell 7.8% Friday."),
        ("NEW YORK", "Mangione: “I am certainly not a hero”",
         "Luigi Mangione, 28, apologized to the family of UnitedHealthcare CEO Brian "
         "Thompson, whom he admitted killing in Dec 2024, in a letter to the judge "
         "filed Saturday. Sentencing is Dec 18."),
    ]

    grid_top = 330
    col_w = (W - 2 * mx - 16) // 2
    row_h = 100
    row_gap = 6
    head_f = font(SANS_B, 18)
    body_f = font(SANS, 14)
    tag_f = font(SANS_B, 12)
    for i, (tag, head, body) in enumerate(items):
        col = i % 2
        row = i // 2
        x0 = mx + col * (col_w + 16)
        y0 = grid_top + row * (row_h + row_gap)
        d.rectangle([x0, y0, x0 + col_w, y0 + row_h], fill=CARD, outline=RULE, width=1)
        d.text((x0 + 12, y0 + 6), tag, font=tag_f, fill=RED)
        hy = draw_wrapped(d, x0 + 12, y0 + 24, head, head_f, col_w - 24, INK, 21,
                          max_lines=1)
        draw_wrapped(d, x0 + 12, hy + 2, body, body_f, col_w - 24, (58, 58, 58),
                     16, max_lines=3)

    grid_bottom = grid_top + 5 * row_h + 4 * row_gap  # 330 + 500 + 24 = 854

    # ---------- Also in brief ----------
    y = grid_bottom + 10
    d.rectangle([mx, y, W - mx, y + 30], fill=(238, 232, 218), outline=RULE, width=1)
    also_f = font(SANS, 15)
    draw_wrapped(d, mx + 12, y + 6,
                 "ALSO: At least 23 migrants, incl. 4 children, died when their boat sank "
                 "off Tunisia on Friday; 15 were rescued.",
                 also_f, W - 2 * mx - 24, INK, 19, max_lines=1)

    # ---------- By the numbers ----------
    y = grid_bottom + 50
    d.rectangle([mx, y, W - mx, y + 78], fill=NAVY)
    num_title_f = font(SANS_B, 15)
    d.text((mx + 14, y + 8), "BY THE NUMBERS", font=num_title_f, fill=(214, 196, 140))
    num_f = font(SANS, 14)
    draw_wrapped(d, mx + 14, y + 30,
                 "Bitcoin $43,007 (-4.8% Sat)  ·  S&P 500 7,297.07 (-1.47% Fri)  ·  "
                 "Nasdaq 24,186.78 (-2.37% Fri)  ·  Nvidia -7.8% Fri, $138.81",
                 num_f, W - 2 * mx - 28, (255, 255, 255), 19, max_lines=1)
    draw_wrapped(d, mx + 14, y + 52,
                 "5 tankers claimed hit (unverified)  ·  8 hostages killed, Reko Diq  ·  "
                 "26 dead, Fujian  ·  >600,000 killed in Ukraine  ·  "
                 "2 killed, 17 hurt in Kyiv",
                 num_f, W - 2 * mx - 28, (255, 255, 255), 19, max_lines=1)

    # ---------- Footer ----------
    fy = grid_bottom + 50 + 78 + 8
    foot_f = font(SANS, 12)
    draw_wrapped(d, mx, fy,
                 "Sources: AP, Reuters, CNN, WSJ, CCTV, Xinhua, CNSA, SEC filing. All "
                 "items first reported Sat 5 Dec 2026; unverified claims are labelled "
                 "as claims.",
                 foot_f, W - 2 * mx, MUTED, 16, max_lines=2)
    assert fy + 34 <= H, "footer overflows page"
    img.save(OUT, "PNG", optimize=True)
    print(f"saved {OUT} {W}x{H}")


if __name__ == "__main__":
    main()
