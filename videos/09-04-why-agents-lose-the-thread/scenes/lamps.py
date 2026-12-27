"""The city of lamps, the shot to remember of 9.4. Every word on the strip is a lamp that hangs over a street, and one of them is gold.

    City(n=3., lead=8., **camera)   n is the number of words as a power of ten, lead how many points the gold lamp scores above the others
    share(n, lead)                  the gold lamp's part of all the light. Labels use this function, never the painting
Dials: d distance of the camera, tilt degrees below the horizontal, turn degrees round the gold lamp, gx gy where the gold lamp stands in the frame,
       reach how far its light carries, wave how far a new blaze has rolled out, a.
The ground is worked out pixel by pixel, the houses are drawn from far to near, and the lamps are added on top as light.
"""
import numpy as np, cairo
from scipy.ndimage import gaussian_filter

NIGHT, SKY, GOLDEN, WHITE = np.array([.026, .032, .056]), np.array([.050, .061, .100]), np.array([1., .72, .28]), np.array([.90, .94, 1.])
STEP, TOP = 4., 1.35            # from street to street, and how high the lamps hang
def share(n, lead): e = float(np.exp(lead)); return e / (e + 10. ** n - 1)


def bend(x, y, sign=1):
    """Streets aren't straight: a smooth shift of every point. The gold lamp stays where it is."""
    f = lambda x, y: (2.6 * np.sin(x / 23 + .4) * np.cos(y / 31) + 1.3 * np.sin(y / 11 + 1.) + 5.5 * np.sin(y / 71) - 1.3 * np.sin(1.), 2.3 * np.sin(y / 19) * np.cos(x / 27 + .7) + 1.2 * np.sin(x / 13) + 6. * np.sin(x / 83))
    a = 1 - np.exp(-(x * x + y * y) / 200)
    if sign > 0: u, w = f(x, y); return x + .55 * a * u, y + .55 * a * w
    X, Y = x, y
    for _ in range(3): a = 1 - np.exp(-(X * X + Y * Y) / 200); u, w = f(X, Y); X, Y = x - .55 * a * u, y - .55 * a * w
    return X, Y


def _plan(reach=300.):
    """Lamps in the order in which they're lit, from the middle outwards, and the houses."""
    r = np.random.default_rng(3); k = int(reach / STEP) + 1; line = np.arange(-k * STEP, k * STEP + 1); on = np.arange(-k, k + 1) * STEP
    A = np.stack(np.meshgrid(line, on), -1).reshape(-1, 2); B = np.stack(np.meshgrid(on, line[np.abs(line % STEP) > .01]), -1).reshape(-1, 2); L = np.concatenate([A, B]); L = np.stack(bend(*L.T), -1); L = L[np.argsort(np.hypot(*L.T) + r.uniform(0, 1.5, len(L)) * (np.hypot(*L.T) > .5))][:100001]
    H = []
    for i in range(-k, k):
        for j in range(-k, k):
            x, y = (i + .5) * STEP, (j + .5) * STEP
            if np.hypot(x, y) > reach * .92: continue
            q = r.random()
            if r.random() < .045 and np.hypot(x, y) > 9: continue                # a square without houses
            for ox, oy, w, d in ([(0, 0, 2.9, 2.9)] if q < .3 else [(-.77, 0, 1.36, 2.9), (.77, 0, 1.36, 2.9)] if q < .6 else [(0, -.77, 2.9, 1.36), (0, .77, 2.9, 1.36)] if q < .8 else [(-.77, -.77, 1.36, 1.36), (.77, -.77, 1.36, 1.36), (0, .77, 2.9, 1.36)]): H.append((x + ox, y + oy, w / 2, d / 2, r.uniform(.45, 1.12), r.random()))
    H = np.array(H); H[:, 0], H[:, 1] = bend(H[:, 0], H[:, 1])
    return L, H


LAMPS = HOUSES = None
def ready():
    global LAMPS, HOUSES
    if LAMPS is None: LAMPS, HOUSES = _plan()


def _paste(c, a, w, h, add=False):
    """An image over the whole frame, w by h units. a: colours from 0 to 1."""
    b = np.empty((*a.shape[:2], 4), np.uint8); b[..., :3] = np.clip(a[..., ::-1], 0, 1) * 255; b[..., 3] = b[..., :3].max(-1) if add else 255; b = np.ascontiguousarray(b)
    s = cairo.ImageSurface.create_for_data(b, cairo.FORMAT_ARGB32, b.shape[1], b.shape[0]); c.save(); c.translate(-w / 2, h / 2); c.scale(w / b.shape[1], -h / b.shape[0]); c.set_source_surface(s, 0, 0); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.get_source().set_extend(cairo.EXTEND_PAD)
    if add: c.set_operator(cairo.OPERATOR_ADD)
    c.rectangle(0, 0, b.shape[1], b.shape[0]); c.fill(); c.restore()


def _shine(r, part, reach, wave):
    """How strongly the gold lamp lights something at distance r."""
    return part ** .55 * (1 / (1 + (r / reach) ** 2.2)) * np.clip((wave - r) / (4 + .25 * wave), 0, 1)


def city(m, c, v):
    ready(); W, H, F = 14.3, 8.05, 8.6; t = np.radians(v["tilt"]); ct, st = np.cos(t), np.sin(t); yaw = np.radians(v["turn"] + getattr(m, "drift", 0.)); cy, sy = np.cos(yaw), np.sin(yaw); part = share(v["n"], v["lead"]); reach, wave = v["reach"], v["wave"]; d = v["d"]; gx, gy = v["gx"], v["gy"]; n = 10 ** v["n"]; edge = np.hypot(*LAMPS[min(int(n), 100000) - 1]) if n < 99999 else 1e4
    hot = 1 + .9 * np.clip((v["lead"] - 8) / 8, 0, 1); dim = v["dim"]                                                      # turned coordinates: the gold lamp is the origin, y runs away from the camera
    cam = np.array([0., -d * ct, TOP + d * st])
    def look(x, y, z): e, u = y - cam[1], z - cam[2]; deep = e * ct - u * st; return gx + F * x / np.maximum(deep, .05), gy + F * (e * st + u * ct) / np.maximum(deep, .05), deep
    # ---- sky and ground, at a third of the size
    h, w = int(m.H / 3), int(m.W / 3); X, Y = np.meshgrid((np.arange(w) + .5) / w * W - W / 2 - gx, H / 2 - (np.arange(h) + .5) / h * H - gy); dz = Y * ct - F * st; dy = Y * st + F * ct; ground = dz < -.02; s = np.where(ground, cam[2] / np.maximum(-dz, .02), 0); gxw, gyw = X * s, cam[1] + dy * s; far = s * F; px = gxw * cy + gyw * sy; py = -gxw * sy + gyw * cy; r = np.hypot(px, py); ux, uy = bend(px, py, -1)
    fx, fy = np.abs((ux + STEP / 2) % STEP - STEP / 2), np.abs((uy + STEP / 2) % STEP - STEP / 2); road = np.exp(-(np.minimum(fx, fy) / .62) ** 4); blur = np.clip(far / 90, 0, 1); road = road * (1 - blur) + .42 * blur; spots = road * (.55 + .45 * np.cos(2 * np.pi * np.where(fx < fy, uy, ux)) * np.clip(1 - far / 25, 0, 1)); lit = np.clip((edge - r) / 3 + 1, 0, 1); fog = np.clip(far / 330, 0, 1) ** 1.5
    out = np.where(r > edge, np.exp(-np.maximum(r - edge, 0) / (6 + .16 * edge)), 0); base = NIGHT + (out * .10 * np.clip(v['n'] - 2.5, 0, 2) / 2 * dim)[..., None] * WHITE + (.028 + .115 * spots * lit * dim)[..., None] * np.array([.80, .90, 1.15]); base = base + (_shine(r, part, reach, wave) * (.22 + .95 * road))[..., None] * GOLDEN * .58 * hot; hz = (Y - F * st / ct); glowline = np.exp(-np.abs(hz) / .9); full = np.clip((v["n"] - 3) / 2, 0, 1)
    sky = SKY * .55 + (glowline * (.04 + .07 * full * dim))[..., None] * WHITE + (glowline * .16 * _shine(120., part, reach, wave))[..., None] * GOLDEN; img = np.where(ground[..., None], base * (1 - fog[..., None]) + sky * fog[..., None], sky); _paste(c, img, W, H)
    # ---- houses, far to near
    hx, hy = HOUSES[:, 0], HOUSES[:, 1]; X0, Y0 = hx * cy - hy * sy, hx * sy + hy * cy; sx, sY, deep = look(X0, Y0, .5); scale = F / np.maximum(deep, .05); keep = (deep > .8) & (np.abs(sx) < W / 2 + 3 * scale) & (sY > -H / 2 - 3 * scale) & (sY < H / 2 + 2 * scale) & (deep < 230) & (scale * m.px > 3.2); K = np.flatnonzero(keep); K = K[np.argsort(-deep[K])]
    if len(K):
        q = HOUSES[K]; C = []; e = np.array([[-1, -1], [1, -1], [1, 1], [-1, 1]])
        for a, b in e: x, y = q[:, 0] + a * q[:, 2], q[:, 1] + b * q[:, 3]; C.append((x * cy - y * sy, x * sy + y * cy))
        lo = [look(x, y, 0.) for x, y in C]; hi = [look(x, y, q[:, 4]) for x, y in C]; bot = np.stack([np.stack(p[:2], -1) for p in lo], 1); top = np.stack([np.stack(p[:2], -1) for p in hi], 1); fade = np.clip((scale[K] * m.px - 3.2) / 3, 0, 1); near = np.stack([p[2] for p in lo], 1).min(1); rr = np.hypot(q[:, 0], q[:, 1]); g = _shine(rr, part, reach, wave); lt = np.clip((edge - rr) / 3 + 1, 0, 1) * dim; fogk = np.clip(deep[K] / 330, 0, 1)[:, None] ** 1.5; tone = .8 + .45 * q[:, 5]
        normals = ((0, -1), (1, 0), (0, 1), (-1, 0)); walls = []
        for f, (nx, ny) in enumerate(normals):
            mid = np.stack([q[:, 0] + nx * q[:, 2], q[:, 1] + ny * q[:, 3]], -1); toward = -(mid[:, 0] * nx + mid[:, 1] * ny) / np.maximum(np.hypot(*mid.T), .5); n2 = nx * sy + ny * cy; side = nx * cy - ny * sy; Xm, Ym = mid[:, 0] * cy - mid[:, 1] * sy, mid[:, 0] * sy + mid[:, 1] * cy; seen = (-Xm * side + (cam[1] - Ym) * n2) > 0; warm = g * np.clip(.12 + 1.15 * toward, 0, 1)
            col = (np.array([.050, .058, .088]) * tone[:, None] + (.045 * lt)[:, None] * np.array([.8, .9, 1.15])) + warm[:, None] * GOLDEN * .72 * hot; walls.append((seen, col * (1 - fogk) + SKY * fogk * .8, warm))
        roof = np.array([.036, .042, .066]) * tone[:, None] + (.030 * lt)[:, None] * WHITE + (g * .13)[:, None] * GOLDEN; roof = roof * (1 - fogk) + SKY * fogk * .8; big = F / np.maximum(near, .05) * m.px
        c.set_line_width(.004)
        for i in range(len(K)):
            if near[i] < .4: continue
            for f in range(4):
                if not walls[f][0][i]: continue
                j = (f + 1) % 4; a, b, a2, b2 = bot[i, f], bot[i, j], top[i, j], top[i, f]; col = walls[f][1][i]; c.set_source_rgba(*col, fade[i]); c.move_to(*a); c.line_to(*b); c.line_to(*a2); c.line_to(*b2); c.close_path(); c.fill()
                if big[i] > 55:                                             # windows, only where they can be seen
                    k = 4 if q[i, 2 + f % 2] > 1 else 2; o = min(1., (big[i] - 55) / 60); c.set_source_rgba(*(col * .45), .8 * o)
                    for u in range(k):
                        u0, u1 = (u + .28) / k, (u + .72) / k; P = [(a + (b - a) * uu) + ((b2 + (a2 - b2) * uu) - (a + (b - a) * uu)) * zz for uu, zz in ((u0, .30), (u1, .30), (u1, .74), (u0, .74))]; c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.close_path()
                    c.fill()
            c.set_source_rgba(*roof[i], fade[i]); c.move_to(*top[i, 0]); [c.line_to(*top[i, k]) for k in (1, 2, 3)]; c.close_path(); c.fill()
    # ---- the lamps, as light
    n_on = min(int(np.ceil(n)), 100001); P = LAMPS[1:n_on]; x, y = P[:, 0] * cy - P[:, 1] * sy, P[:, 0] * sy + P[:, 1] * cy; a, b, deep = look(x, y, TOP); ok = (deep > .8) & (np.abs(a) < W / 2 + .5) & (np.abs(b) < H / 2 + .5); fresh = np.clip(n - np.arange(1, n_on), 0, 60) / 60 if n < 99999 else np.ones(n_on - 1); a, b, deep, fresh = a[ok], b[ok], deep[ok], fresh[ok]
    z = m.px / 2; size = F / deep * z; twinkle = 1 + .12 * np.sin(m.time * 1.7 + np.flatnonzero(ok) * 2.4)
    for radius, power in ((.060, 1.35), (.34, .26)):
        sg = size * radius; least = .62; gain = np.minimum(1, (sg / least) ** 1.15) * power * fresh * twinkle * dim / (1 + (deep / 185) ** 2.2); lv = np.clip(np.log2(np.maximum(sg, least) / least), 0, 6.99); L0 = lv.astype(int); fr = lv - L0
        for lev in range(8):
            wgt = np.where(L0 == lev, 1 - fr, np.where(L0 == lev - 1, fr, 0)) * gain; use = wgt > .002
            if not use.any(): continue
            sig = least * 2 ** lev; f = max(1, int(sig / 1.3)); hh, ww = int(m.H / 2 / f) + 2, int(m.W / 2 / f) + 2; U, V = (a[use] + W / 2) / W * (ww - 1e-3) - .5, (H / 2 - b[use]) / H * (hh - 1e-3) - .5; i0, j0 = np.floor(V).astype(int), np.floor(U).astype(int); fv, fu = V - i0, U - j0; B = np.zeros(hh * ww)
            for di, wi in ((0, 1 - fv), (1, fv)):
                for dj, wj in ((0, 1 - fu), (1, fu)): I, J = i0 + di, j0 + dj; good = (I >= 0) & (I < hh) & (J >= 0) & (J < ww); B += np.bincount((I * ww + J)[good], (wgt[use] * wi * wj)[good], hh * ww)
            s2 = max(sig / f, .55); B = gaussian_filter(B.reshape(hh, ww), s2) * 2 * np.pi * s2 ** 2; _paste(c, np.clip(B, 0, 1.2)[..., None] * WHITE, W, H, True)
    # ---- the gold one
    k = F / d; p = part; c.save(); c.set_operator(cairo.OPERATOR_ADD)
    for rad, o in ((k * (.9 + 5.5 * p) + .10 + 2.6 * (hot - 1), .20 + .45 * p), (k * .55 + .05 + .55 * p, .85), (.20 + .9 * p, .35 + .4 * p)):
        G = cairo.RadialGradient(gx, gy, 0, gx, gy, rad); [G.add_color_stop_rgba(q, 1., .80, .36, o * (1 - q) ** 2.4) for q in np.linspace(0, 1, 9)]; c.set_source(G); c.arc(gx, gy, rad, 0, 7); c.fill()
    c.restore(); c.set_source_rgb(1., .97, .80); c.arc(gx, gy, max(.075 * k, .042), 0, 7); c.fill()
