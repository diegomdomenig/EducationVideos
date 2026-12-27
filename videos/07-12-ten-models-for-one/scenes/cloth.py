"""The sheet of cloth of 7.12: one height for every place, seen at a slant and lit from the left.

    weave(W, H, peaks, ...)   an RGBA picture (H, W, 4), premultiplied. peaks: rows of (u, v, height, width)
    spot(u, v, h, cam)        where a point of the sheet lands in its picture, in units of the picture's half width

Every column of the picture runs from near to far. The highest point so far hides what lies behind it, so one running maximum does the hidden parts, and another one,
from left to right, the shadows, because the light comes from the left. Nothing here is a measurement: the shape is invented.
"""
import numpy as np
from scipy.ndimage import gaussian_filter, map_coordinates, zoom

N = 512; _r = np.random.default_rng(12); PER = 9.0          # the folds repeat every nine units
def _noise(s, k): return (lambda q: q / q.std())(gaussian_filter(np.random.default_rng(k).normal(size=(N, N)), s, mode="wrap"))
_a, _b = _noise((26, 26), 1), _noise((26, 26), 2); _i, _j = np.mgrid[0:N, 0:N].astype(float)
def _bent(s, k, m): return map_coordinates(_noise(s, k), [(_i + m * _a) % N, (_j + m * _b) % N], order=1, mode="grid-wrap")
_long = _bent((30, 9), 3, 22); _fine = _bent((13, 3.6), 4, 16); _fold = 1 - np.abs(_long) / 1.6
FOLDS = np.stack([.62 * _long + .38 * gaussian_filter(_fold, 2.5, mode="wrap") * 1.2, _fine, _bent((2.6, 1.6), 5, 6)]).astype(np.float32)
CAM = dict(eye=4.3, f=7.6, far=15.5, near=3.45, up=4.0)          # eye: height above the sheet; up: where the horizon would be on the picture


def look(k, u, v): return map_coordinates(FOLDS[k], np.stack([(v / PER * N) % N, (u / PER * N) % N]).astype(np.float32), order=1, mode="grid-wrap", output=np.float32)


def shape(u, v, peaks, t, folds, seed, crumple=0.):
    """Height of the sheet at (u, v)."""
    pu, pv = u + seed * 2.37, v + seed * 1.71; h = 0.; tight = 0.
    for i, (a, b, A, s) in enumerate(peaks):
        if abs(A) < .004: continue
        du, dv = u - a, v - b; r2 = (du * du + dv * dv) / (s * s); q = np.sqrt(r2 + .05); body = np.exp(-(q - .2236) * 1.25); h = h + A * body
        pull = A * body * np.minimum(r2, 1.) * .55 / (r2 + .4); pu = pu + pull * du / s; pv = pv + pull * dv / s          # the cloth is dragged towards the peak
        th = np.arctan2(dv, du); ray = np.exp(-(q - .9) ** 2 / 1.1) * np.minimum(1, r2 * 3); w = look(0, u * .8 + i * 1.3, v * .8)
        h = h + .115 * A * ray * (np.cos(9 * th + 1.5 * w + i) + .55 * np.cos(17 * th - 1.9 * w + 2 * i)); tight = np.maximum(tight, np.minimum(1, abs(A)) * np.exp(-r2 * 1.8))
    calm = 1 - .55 * tight
    return h + folds * calm * (.150 * look(0, pu + .05 * np.sin(.35 * t), pv + .06 * t * .3) + (.027 + .05 * crumple) * look(1, pu, pv)) + .0045 * folds * look(2, pu * 1.3, pv * 1.3) + .055 * np.sin(1.1 * u - .7 * t) * np.cos(.8 * v + .45 * t)


SHADE = np.array([[0, 5, 8, 17], [.16, 20, 27, 48], [.38, 62, 74, 106], [.62, 138, 150, 180], [.82, 208, 215, 230], [1.0, 250, 251, 255], [1.3, 255, 255, 255]], float)


def weave(W, H, peaks, t=0., folds=1., seed=0., patch=None, lift=0., glowat=(), crumple=0., cam=CAM, half=7.111, bright=1., rows=1.35, back=0., tint=None):
    """half: half the width of the picture in the same units as cam. patch: (u0, u1, v0, v1), the sheet's own edges. lift: the near edge is raised."""
    c = CAM | cam; half_h = half * H / W; full = W
    if W > 700: W = W // 2          # a smooth cloth doesn't need every column; the light is stretched back before the hidden parts are worked out
    ss = 2; HH = H * ss; n = int(H * rows); x = ((np.arange(W) + .5) / W * 2 * half - half).astype(np.float32)
    near = 1 / c["near"]; far = 1 / c["far"]; d = (1 / np.linspace(near, far, n)).astype(np.float32)[:, None]; u = x[None] * d / c["f"]; v = np.broadcast_to(d, u.shape) - c.get("zero", c["near"])
    u = u + c.get("pan", 0.); h = shape(u, v, peaks, t, folds, seed, crumple)
    if lift > 0: h = h + lift * 9 * np.exp(-v / (1.2 + 3.2 * lift)) + 5.5 * max(0, lift - .45) ** 1.5 * 3
    if patch is not None:
        a0, a1, b0, b1 = patch; hem = np.minimum(np.minimum(u - a0, a1 - u), np.minimum(v - b0, b1 - v)); h = h - .28 * np.exp(-np.maximum(hem, 0) / .22); gone = hem < 0
    Y = c["up"] - c["f"] * (c["eye"] - h) / d
    # ---- light
    dx = u[:, 1:2] - u[:, :1]; hx = np.empty_like(h); hx[:, 1:-1] = (h[:, 2:] - h[:, :-2]) / (2 * dx); hx[:, 0], hx[:, -1] = hx[:, 1], hx[:, -2]
    hv = np.gradient(h, axis=0) / np.gradient(d[:, 0])[:, None] - x[None] / c["f"] * hx          # the rows spread as they go back
    m = 1 / np.sqrt(1 + hx * hx + hv * hv); nx, nv, nz = -hx * m, -hv * m, m; Lx, Lv, Lz = -.80, .22, .56; lam = nx * Lx + nv * Lv + nz * Lz
    vx, vv, vz = -(u - c.get("pan", 0.)), -d, c["eye"] - h; q = 1 / np.sqrt(vx * vx + vv * vv + vz * vz); vx, vv, vz = vx * q, vv * q, vz * q; hx_, hv_, hz_ = vx + Lx, vv + Lv, vz + Lz; q = 1 / np.sqrt(hx_ ** 2 + hv_ ** 2 + hz_ ** 2)
    s = np.clip((nx * hx_ + nv * hv_ + nz * hz_) * q, 0, 1); rim = (1 - np.clip(nx * vx + nv * vv + nz * vz, 0, 1)) ** 3
    slope = .52; over = np.maximum.accumulate(h + slope * u, axis=1) - (h + slope * u); shade = np.exp(-np.maximum(over - .03, 0) * 3.2)
    k = 8; low = zoom(gaussian_filter(h[::k, ::k], 5, mode="nearest"), (h.shape[0] / h[::k, ::k].shape[0], h.shape[1] / h[::k, ::k].shape[1]), order=1)[:h.shape[0], :h.shape[1]]; hollow = np.clip(1 + .9 * (h - low), .45, 1.25)
    fill = np.clip(.62 * nx + .10 * nv + .35 * nz, 0, 1); lum = (.085 + .19 * fill + .58 * np.clip(lam * .9 + .10, 0, 1) ** 1.25 * (.30 + .70 * shade) + .36 * s ** 26 * shade + .16 * s ** 5 * shade + .20 * rim) * hollow
    warm = np.zeros_like(lum)
    for a, b, g, w in glowat: warm += g * np.exp(-((u - a) ** 2 + (v - b) ** 2) / (w * w))
    lum = lum * (1 + .28 * warm) + .06 * warm
    haze = np.exp(-np.maximum(d - 8.5, 0) / 5.5); lum = lum * haze * bright * (1 - .30 * np.clip((np.abs(x)[None] / half - .55) / .45, 0, 1) ** 2)
    # ---- what hides what
    if patch is not None: Y = np.where(gone, -99., Y)
    if W < full:
        Y, lum = _wide(Y[..., None], full)[..., 0], _wide(lum[..., None], full)[..., 0]; W = full
        if len(glowat): warm = _wide(warm[..., None], full)[..., 0]
    M = np.maximum.accumulate(Y, axis=0); row = np.clip(np.ceil((M + half_h) / (2 * half_h) * HH - .5), 0, HH).astype(np.int64)          # the first pixel row above each sample
    cnt = np.bincount((row * W + np.arange(W)[None]).ravel(), minlength=(HH + 1) * W).reshape(HH + 1, W); idx = np.cumsum(cnt, 0)[:HH]          # how many samples lie below each pixel
    hit = idx < n; i1 = np.minimum(idx, n - 1); i0 = np.maximum(i1 - 1, 0); ypix = (np.arange(HH)[:, None] + .5) / HH * 2 * half_h - half_h
    y0, y1 = np.take_along_axis(M, i0, 0), np.take_along_axis(M, i1, 0); fr = np.where(y1 - y0 > 1e-6, (ypix - y0) / np.maximum(y1 - y0, 1e-6), 0); big = (y1 - np.take_along_axis(Y, i0, 0)) > .10; fr = np.where(big, 1., np.clip(fr, 0, 1))
    get = lambda z: np.take_along_axis(z, i0, 0) * (1 - fr) + np.take_along_axis(z, i1, 0) * fr; L = get(lum); hit = hit & ((idx > 0) | (lift <= 0) & (patch is None)); tone = get(warm) if len(glowat) else None
    if patch is not None: hit = hit & (np.take_along_axis(M, i0, 0) > -90)          # nothing hangs below the near hem
    edge = np.ones_like(L) if patch is not None else np.clip((n - 1 - idx) / (.10 * n), 0, 1)
    al = hit * edge; rgb = np.stack([np.interp(L, SHADE[:, 0], SHADE[:, k]).astype(np.float32) for k in (1, 2, 3)], -1)
    if tint is not None: rgb = rgb * np.asarray(tint)
    if tone is not None: rgb = rgb * (1 - .30 * np.clip(tone, 0, 1)[..., None] * (1 - np.array([1., .93, .72])))
    out = np.concatenate([rgb, np.full((*L.shape, 1), 255.)], -1) * al[..., None]; out = out.reshape(H, ss, W, 4).mean(1); out = np.clip(out[::-1], 0, 255); return out.astype(np.uint8)


def _wide(a, W):
    n = a.shape[1]; p = (np.arange(W) + .5) / W * n - .5; i = np.clip(np.floor(p).astype(int), 0, n - 2); f = np.clip(p - i, 0, 1).astype(np.float32)[None, :, None]; return a[:, i] * (1 - f) + a[:, i + 1] * f


def spot(u, v, h, cam=CAM):
    c = CAM | cam; d = v + c.get("zero", c["near"]); return c["f"] * (u - c.get("pan", 0.)) / d, c["up"] - c["f"] * (c["eye"] - h) / d


if __name__ == "__main__":
    import sys, time
    from PIL import Image
    t = time.time(); a = weave(1920, 1080, [(-2.2, 2.6, 1.9, 1.1), (2.6, 3.4, .5, 1.0), (.4, 6.5, .7, 1.2)], 1.0, glowat=[(-2.2, 2.6, 1., 1.6)]); print(time.time() - t)
    b = np.zeros((1080, 1920, 3)) + [18, 20, 28]; o = a[..., 3:] / 255; Image.fromarray((a[..., :3] + b * (1 - o)).clip(0, 255).astype(np.uint8)).save(sys.argv[1] + "/cloth1.png")
    t = time.time(); a = weave(900, 620, [(0, 1.9, 1.7, .8)], 1.0, patch=(-2, 2, .1, 4), cam=dict(near=6., far=10.6, eye=4.6, f=7.6, up=4.0), half=2.7); print(time.time() - t); o = a[..., 3:] / 255; Image.fromarray((a[..., :3] + b[:620, :900] * (1 - o)).clip(0, 255).astype(np.uint8)).save(sys.argv[1] + "/cloth2.png")
