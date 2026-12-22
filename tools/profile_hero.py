"""Build the profile hero image (light and dark) from two screens.

    python3 tools/profile_hero.py            # on-chain window marked as placeholder
    python3 tools/profile_hero.py --final    # drop the placeholder label

Inputs:  profile/screens/store.png    the online store
         profile/screens/onchain.png  the on-chain project (about 16:9)
Outputs: profile/hero-light.png, profile/hero-dark.png

To show the real on-chain project, replace profile/screens/onchain.png with a
screenshot of it and run with --final. Needs Pillow and the Inter font family
(set INTER_DIR if it is not in /usr/share/fonts/opentype/inter/).
"""
import os
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS = os.environ.get('INTER_DIR', '/usr/share/fonts/opentype/inter/')
FINAL = '--final' in sys.argv

THEMES = {
    'light': dict(bg=((238, 241, 247), (204, 212, 227)), title=(16, 19, 24), sub=(86, 95, 110),
                  rule=(16, 19, 24), bar=(247, 248, 250), bar_text=(98, 106, 120), pill=(234, 237, 242),
                  shadow=95, edge=None, glow=None),
    'dark': dict(bg=((22, 27, 38), (9, 12, 18)), title=(240, 243, 247), sub=(146, 156, 170),
                 rule=(240, 243, 247), bar=(35, 40, 50), bar_text=(160, 168, 182), pill=(48, 54, 66),
                 shadow=200, edge=(66, 74, 90), glow=(46, 70, 160)),
}
W, H, SCALE = 1800, 970, 2  # drawn at 2x, saved at 1x for clean edges


def font(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size * SCALE)


def s(v):
    return tuple(int(x * SCALE) for x in v) if isinstance(v, tuple) else int(v * SCALE)


def gradient(size, c1, c2):
    w, h = size
    small = Image.new('RGB', (64, 64))
    px = small.load()
    for y in range(64):
        for x in range(64):
            t = (x / 63 * 0.55 + y / 63 * 0.45)
            px[x, y] = tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(3))
    return small.resize(size, Image.BICUBIC)


def rounded(size, r):
    m = Image.new('L', size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, size[0] - 1, size[1] - 1), r, fill=255)
    return m


def window(screen, width, label, t):
    bar = s(60)
    im = screen.resize((width, round(screen.height * width / screen.width)), Image.LANCZOS)
    f = Image.new('RGB', (width, im.height + bar), t['bar'])
    d = ImageDraw.Draw(f)
    for i, col in enumerate([(237, 106, 94), (245, 191, 79), (98, 197, 84)]):
        x = s(24 + i * 28)
        d.ellipse((x, s(22), x + s(16), s(38)), fill=col)
    fnt = font('Inter-Medium.otf', 23)
    tw = d.textlength(label, font=fnt)
    pw = tw + s(40)
    x0 = (width - pw) / 2
    d.rounded_rectangle((x0, s(12), x0 + pw, s(48)), s(18), fill=t['pill'])
    d.text((x0 + s(20), s(16)), label, font=fnt, fill=t['bar_text'])
    f.paste(im, (0, bar))
    return f


def drop_shadow(canvas, box, radius, blur, strength):
    sh = Image.new('L', canvas.size, 0)
    x0, y0, x1, y1 = box
    ImageDraw.Draw(sh).rounded_rectangle((x0, y0 + s(22), x1, y1 + s(22)), radius, fill=strength)
    sh = sh.filter(ImageFilter.GaussianBlur(blur))
    canvas.paste(Image.new('RGB', canvas.size, (0, 0, 0)), (0, 0), sh)


def edge(canvas, box, radius, t):
    if t['edge']:
        x0, y0, x1, y1 = box
        ImageDraw.Draw(canvas).rounded_rectangle((x0, y0, x1 - 1, y1 - 1), radius, outline=t['edge'], width=s(1))


def build(mode):
    t = THEMES[mode]
    size = (s(W), s(H))
    c = gradient(size, *t['bg'])
    d = ImageDraw.Draw(c)
    d.text((s(104), s(84)), 'ISLANDO', font=font('InterDisplay-Bold.otf', 118), fill=t['title'])
    d.line((s(110), s(244), s(170), s(244)), fill=t['rule'], width=s(4))
    d.text((s(110), s(272)), 'Full-stack engineer', font=font('Inter-Medium.otf', 38), fill=t['sub'])

    store = Image.open(os.path.join(ROOT, 'profile/screens/store.png')).convert('RGB')
    chain = Image.open(os.path.join(ROOT, 'profile/screens/onchain.png')).convert('RGB')
    chain_label = 'on-chain project' if FINAL else 'on-chain project  ·  in progress  ·  placeholder art'
    big = window(chain, s(1000), chain_label, t)
    small = window(store, s(860), 'cross-border store  ·  live', t)
    r = s(18)
    bx, by = s(720), s(120)
    drop_shadow(c, (bx, by, bx + big.width, by + big.height), r, s(40), t['shadow'])
    if t['glow']:
        g = Image.new('L', size, 0)
        ImageDraw.Draw(g).ellipse((bx + s(150), by - s(60), bx + big.width - s(150), by + big.height + s(60)), fill=90)
        g = g.filter(ImageFilter.GaussianBlur(s(120)))
        c.paste(Image.new('RGB', size, t['glow']), (0, 0), g)
        drop_shadow(c, (bx, by, bx + big.width, by + big.height), r, s(40), t['shadow'])
    c.paste(big, (bx, by), rounded(big.size, r))
    edge(c, (bx, by, bx + big.width, by + big.height), r, t)
    sx, sy = s(104), s(452)
    drop_shadow(c, (sx, sy, sx + small.width, sy + small.height), r, s(40), t['shadow'] + 20)
    c.paste(small, (sx, sy), rounded(small.size, r))
    edge(c, (sx, sy, sx + small.width, sy + small.height), r, t)

    out = c.resize((W, H), Image.LANCZOS).convert('RGBA')
    out.putalpha(rounded((W, H), 28))
    path = os.path.join(ROOT, f'profile/hero-{mode}.png')
    out.save(path, optimize=True)
    print(path, os.path.getsize(path) // 1024, 'KB')


if __name__ == '__main__':
    for m in THEMES:
        build(m)
