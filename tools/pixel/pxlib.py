# Fast procedural pixel-art painter: float RGB canvas -> lights -> bloom -> palette snap with ordered dither.
import numpy as np
from PIL import Image, ImageDraw

BAYER4 = np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]], float) / 16.0 - 0.47

def hexc(h):
    h = h.lstrip('#'); return np.array([int(h[i:i+2], 16) for i in (0, 2, 4)], float) / 255.0

class Canvas:
    def __init__(s, w, h, seed=1):
        s.w, s.h = w, h
        s.rgb = np.zeros((h, w, 3)); s.emis = np.zeros((h, w, 3)); s.lit = np.zeros((h, w), bool)
        s.rng = np.random.default_rng(seed)
        s.Y, s.X = np.mgrid[0:h, 0:w].astype(float)

    # ---- masks
    def poly(s, pts):
        m = Image.new('L', (s.w, s.h), 0); ImageDraw.Draw(m).polygon([tuple(map(float, p)) for p in pts], fill=255)
        return np.array(m) > 127
    def rect(s, x0, y0, x1, y1):
        return (s.X >= x0) & (s.X < x1) & (s.Y >= y0) & (s.Y < y1)
    def disc(s, cx, cy, r):
        return (s.X - cx) ** 2 + (s.Y - cy) ** 2 <= r * r
    def line(s, pts, width=1):
        m = Image.new('L', (s.w, s.h), 0); ImageDraw.Draw(m).line([tuple(map(float, p)) for p in pts], fill=255, width=width)
        return np.array(m) > 127

    # ---- paint
    def fill(s, mask, color, a=1.0, lit=True):
        c = np.broadcast_to(color, s.rgb.shape) if np.ndim(color) == 1 else color
        a = mask * a if np.ndim(a) else mask * float(a)
        s.rgb = s.rgb * (1 - a[..., None]) + c * a[..., None]
        s.emis *= (1 - a[..., None])
        s.lit = np.where(a > 0.5, lit, s.lit)
    def glowfill(s, mask, color, strength=1.0):
        s.fill(mask, color, lit=False); s.emis = np.where(mask[..., None], np.array(color) * strength, s.emis)

    def vgrad(s, stops):  # stops [(y, color)], returns HxWx3
        ys = [p[0] for p in stops]; out = np.zeros((s.h, s.w, 3))
        for k in range(3):
            out[..., k] = np.interp(s.Y, ys, [p[1][k] for p in stops])
        return out

    def noise(s, sx, sy, octaves=3, seed=0):
        r = np.random.default_rng(seed); tot = np.zeros((s.h, s.w)); amp = 1.0; norm = 0
        for o in range(octaves):
            gx, gy = int(s.w / sx) + 3, int(s.h / sy) + 3
            g = r.random((gy, gx))
            fx, fy = s.X / sx, s.Y / sy
            x0, y0 = np.floor(fx).astype(int), np.floor(fy).astype(int)
            tx, ty = fx - x0, fy - y0
            tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
            v = (g[y0, x0] * (1 - tx) + g[y0, x0 + 1] * tx) * (1 - ty) + (g[y0 + 1, x0] * (1 - tx) + g[y0 + 1, x0 + 1] * tx) * ty
            tot += v * amp; norm += amp; amp *= 0.5; sx /= 2; sy /= 2
        return tot / norm

    # ---- light
    def light(s, lamps, ambient=0.55, ambient_col=(0.75, 0.75, 1.0)):
        L = np.ones((s.h, s.w, 3)) * ambient * np.array(ambient_col)
        for (x, y, r, col, k) in lamps:
            d = np.sqrt((s.X - x) ** 2 + ((s.Y - y) * 1.3) ** 2)
            f = np.clip(1 - d / r, 0, 1) ** 2 * k
            L += f[..., None] * np.array(col)
        s.rgb = np.where(s.lit[..., None], np.clip(s.rgb * L, 0, 1.2), s.rgb)

    def blur(s, a, r, passes=3):
        for _ in range(passes):
            for ax in (0, 1):
                c = np.cumsum(np.pad(a, [(r + 1, r) if i == ax else (0, 0) for i in range(a.ndim)], mode='edge'), axis=ax)
                hi = np.take(c, range(2 * r + 1, c.shape[ax]), axis=ax); lo = np.take(c, range(0, c.shape[ax] - 2 * r - 1), axis=ax)
                a = (hi - lo) / (2 * r + 1)
        return a

    def bloom(s, r=6, k=0.9, r2=2, k2=0.6):
        s.rgb = s.rgb + s.blur(s.emis, r) * k + s.blur(s.emis, r2) * k2

    def rim(s, mask, dx, dy, color, a=1.0, width=1):
        sh = np.zeros_like(mask)
        e = mask.copy()
        for i in range(1, width + 1):
            sh = np.roll(np.roll(mask, i * dy, 0), i * dx, 1)
            e &= sh if False else True
        edge = mask & ~np.roll(np.roll(mask, dy, 0), dx, 1)
        s.fill(edge, color, a, lit=False)
        return edge

    def save(s, path, ncolors=56, dither=0.045, scale=1):
        img = np.clip(s.rgb, 0, 1)
        base = Image.fromarray((img * 255).astype(np.uint8))
        pal = base.quantize(ncolors, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
        th = np.tile(BAYER4, (s.h // 4 + 1, s.w // 4 + 1))[:s.h, :s.w]
        d = np.clip(img + th[..., None] * dither, 0, 1)
        out = Image.fromarray((d * 255).astype(np.uint8)).quantize(palette=pal, dither=Image.Dither.NONE).convert('RGB')
        out.save(path)
        if scale > 1:
            out.resize((s.w * scale, s.h * scale), Image.NEAREST).save(path.replace('.png', f'@{scale}x.png'))
        return out
