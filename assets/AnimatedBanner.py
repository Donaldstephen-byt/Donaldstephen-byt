#!/usr/bin/env python3
"""
Animate your banner image with Python (OpenCV + NumPy).

The original pixels are kept as the base layer. Motion is added only where it
would happen in a real scene:

  - slow camera push-in and drift
  - breathing of the person, plants swaying in the breeze, trophy floating
  - code on the right monitor scrolling, scanlines rolling down all screens
  - neon tubes flickering, scene bloom pulsing
  - shine sweeping across the name and the tech badges
  - light orbiting the tagline border
  - keyboard RGB cycling, Stream Deck keys pulsing
  - floating dust motes

Output is a seamless looping MP4.

Usage:
    pip install opencv-python-headless numpy
    python animate_banner.py Futuristic_Developer_Workspace_Showcase.png
    python animate_banner.py banner.png -o out.mp4 --seconds 12 --fps 30
"""
import argparse

import cv2
import numpy as np

# Region boxes (x0, y0, x1, y1) were measured on a 2172 x 724 reference image.
# They are scaled automatically if your image has a different size.
REF_W, REF_H = 2172, 724
REGIONS = {
    "person":    (0, 120, 620, 724),
    "plant_top": (455, 0, 600, 200),
    "plant_r":   (1060, 0, 1215, 520),
    "plant_l":   (0, 470, 200, 724),
    "screen_l":  (360, 200, 615, 400),
    "screen_m":  (620, 185, 858, 410),
    "screen_r":  (862, 165, 1095, 430),
    "code_in":   (875, 180, 1080, 415),
    "neon_l":    (330, 0, 410, 140),
    "neon_r":    (1190, 0, 1225, 140),
    "shelf":     (590, 10, 1210, 190),
    "keyboard":  (540, 500, 790, 570),
    "deck":      (840, 455, 970, 535),
    "name":      (1205, 225, 1970, 320),
    "pill":      (1265, 410, 1915, 470),
    "badges":    (1195, 512, 2035, 580),
    "trophy":    (2025, 225, 2165, 475),
}

TAU = 2.0 * np.pi


def sweep(frame, box, frac, width, strength):
    """Move a bright band across a region. Only bright pixels (text, glass) catch it."""
    x0, y0, x1, y1 = box
    xs = np.arange(x0, x1, dtype=np.float32)
    xb = x0 - 2 * width + frac * ((x1 - x0) + 4 * width)
    band = np.exp(-((xs - xb) ** 2) / (2 * width ** 2)).astype(np.float32)
    region = frame[y0:y1, x0:x1]
    brightness = np.clip(region.mean(axis=2) / 255.0 * 1.5, 0, 1)
    region += (band[None, :] * brightness * strength)[..., None]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("image", help="path to the banner image")
    ap.add_argument("-o", "--out", default="animated_banner.mp4", help="output video path")
    ap.add_argument("--seconds", type=float, default=12.0, help="loop length in seconds")
    ap.add_argument("--fps", type=int, default=30)
    args = ap.parse_args()

    img = cv2.imread(args.image, cv2.IMREAD_COLOR)
    if img is None:
        raise SystemExit(f"Could not read image: {args.image}")

    H, W = img.shape[:2]
    sx, sy = W / REF_W, H / REF_H
    base = img.astype(np.float32)
    lum = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(np.float32)
    N = int(round(args.seconds * args.fps))

    def S(name):
        x0, y0, x1, y1 = REGIONS[name]
        return int(x0 * sx), int(y0 * sy), int(x1 * sx), int(y1 * sy)

    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)

    def mask(name, feather):
        x0, y0, x1, y1 = S(name)
        m = np.zeros((H, W), np.float32)
        m[y0:y1, x0:x1] = 1.0
        return cv2.GaussianBlur(m, (0, 0), feather)

    feather = 0.012 * W
    m_person = mask("person", feather * 2)
    m_plants = [mask(n, feather) for n in ("plant_top", "plant_r", "plant_l")]
    m_trophy = mask("trophy", feather)

    # Bloom: bright areas glow a little, and the glow pulses over the loop
    bright = np.clip((lum - 150) / 105.0, 0, 1)[..., None]
    bloom = cv2.GaussianBlur(base * bright, (0, 0), 18)

    # Neon tubes: extra glow that flickers
    neon_mask = np.zeros((H, W), np.float32)
    for n in ("neon_l", "neon_r", "shelf"):
        x0, y0, x1, y1 = S(n)
        neon_mask[y0:y1, x0:x1] = np.clip((lum[y0:y1, x0:x1] - 90) / 120.0, 0, 1)
    neon_glow = cv2.GaussianBlur(base * neon_mask[..., None], (0, 0), 10) * 1.4

    # Floating dust motes
    rng = np.random.default_rng(7)
    n_motes = 90
    mx = rng.uniform(0, W, n_motes)
    my = rng.uniform(0, H, n_motes)
    mr = rng.uniform(1.0, 2.5, n_motes) * sx
    mph = rng.uniform(0, TAU, n_motes)
    msw = rng.uniform(6, 18, n_motes) * sx

    # Pill border orbit geometry
    px0, py0, px1, py1 = S("pill")
    pcx, pcy = (px0 + px1) / 2, (py0 + py1) / 2
    pa, pb = (px1 - px0) / 2 - 6 * sx, (py1 - py0) / 2 - 3 * sy
    pill_yy, pill_xx = np.mgrid[py0:py1, px0:px1].astype(np.float32)

    # Stream Deck key centres (3 rows x 4 columns)
    dx0, dy0, dx1, dy1 = S("deck")
    keys = []
    for r in range(3):
        for c in range(4):
            kx = dx0 + (dx1 - dx0) * (0.2 + 0.6 * c / 3)
            ky = dy0 + (dy1 - dy0) * (0.25 + 0.5 * r / 2)
            keys.append((kx, ky, (r * 4 + c) / 12.0))

    fourcc = cv2.VideoWriter_fourcc(*"mp4v")
    writer = cv2.VideoWriter(args.out, fourcc, args.fps, (W, H))
    if not writer.isOpened():
        raise SystemExit("Could not open video writer")

    for i in range(N):
        t = i / N
        p = TAU * t  # one full cycle per loop, so the video repeats seamlessly

        # 1. Organic motion: plants sway, person breathes, trophy floats
        dxmap = np.zeros((H, W), np.float32)
        dymap = np.zeros((H, W), np.float32)
        for m in m_plants:
            dxmap += m * 3.0 * sx * np.sin(p + xx / 90.0 + yy / 120.0) * (1.0 - yy / H)
        dymap += m_person * 1.6 * sy * np.sin(p) * (1.0 - yy / H)
        dymap += m_trophy * 2.0 * sy * np.sin(p)
        frame = cv2.remap(base, xx - dxmap, yy - dymap, cv2.INTER_LINEAR,
                          borderMode=cv2.BORDER_REFLECT)

        # 2. Code on the right monitor scrolls upward
        x0, y0, x1, y1 = S("code_in")
        h = y1 - y0
        shift = int(round(i * h / N))
        frame[y0:y1, x0:x1] = np.roll(frame[y0:y1, x0:x1], -shift, axis=0)

        # 3. Monitors: scanline rolls down, slight flicker
        flicker = 1.0 + 0.02 * np.sin(TAU * 6 * t)
        for n in ("screen_l", "screen_m", "screen_r"):
            x0, y0, x1, y1 = S(n)
            h = y1 - y0
            band_y = y0 - 20 * sy + t * (h + 40 * sy)
            rows = np.arange(y0, y1, dtype=np.float32)
            g = np.exp(-((rows - band_y) ** 2) / (2 * (6 * sy) ** 2))
            reg = frame[y0:y1, x0:x1]
            reg *= flicker
            reg += (g * 18)[:, None, None]

        # 4. Neon tubes flicker, scene bloom pulses
        gain = 0.7 + 0.2 * np.sin(TAU * 2 * t) + 0.1 * np.sin(TAU * 5 * t)
        frame += neon_glow * gain
        frame += bloom * (0.15 + 0.05 * np.sin(p))

        # 5. Shine across the name (twice per loop), badges (three times), trophy (once)
        sweep(frame, S("name"), (2 * t) % 1.0, 60 * sx, 110)
        sweep(frame, S("badges"), (3 * t) % 1.0, 40 * sx, 90)
        sweep(frame, S("trophy"), t, 14 * sx, 120)

        # 6. Light travelling around the tagline border
        glow = np.exp(-(((pill_xx - (pcx + pa * np.cos(p))) ** 2
                          + (pill_yy - (pcy + pb * np.sin(p))) ** 2)) / (2 * (5 * sx) ** 2))
        frame[py0:py1, px0:px1] += glow[..., None] * np.array([255, 190, 80], np.float32) * 0.9

        # 7. Keyboard RGB colour cycle over the key lights
        kx0, ky0, kx1, ky1 = S("keyboard")
        kw = kx1 - kx0
        hue = ((np.arange(kw, dtype=np.float32) / kw) * 180 + t * 180) % 180
        hsv = np.zeros((1, kw, 3), np.uint8)
        hsv[..., 0] = hue.astype(np.uint8)[None]
        hsv[..., 1] = 200
        hsv[..., 2] = 255
        rgb = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR).astype(np.float32)
        key_mask = np.clip((lum[ky0:ky1, kx0:kx1] - 60) / 120.0, 0, 1)[..., None]
        frame[ky0:ky1, kx0:kx1] += key_mask * rgb * 0.35

        # 8. Stream Deck keys light up in a rolling sequence
        for kx, ky, ph in keys:
            amt = max(0.0, np.sin(p - TAU * ph)) ** 6
            if amt > 0.02:
                cv2.circle(frame, (int(kx), int(ky)), max(2, int(7 * sx)),
                           (255 * amt, 170 * amt, 60 * amt), -1, cv2.LINE_AA)

        # 9. Floating dust motes drift upward and sway
        for k in range(n_motes):
            mpy = (my[k] - t * H) % H
            mpx = (mx[k] + msw[k] * np.sin(p + mph[k])) % W
            a = 0.3 + 0.5 * (0.5 + 0.5 * np.sin(p + mph[k]))
            cv2.circle(frame, (int(mpx), int(mpy)), max(1, int(mr[k])),
                       (255 * a, 210 * a, 150 * a), -1, cv2.LINE_AA)

        # 10. Gentle camera push-in and drift, applied last so the whole frame moves
        zoom = 1.0 + 0.02 * (1 - np.cos(p)) / 2
        M = cv2.getRotationMatrix2D((W * 0.5, H * 0.5), 0, zoom)
        out = cv2.warpAffine(frame, M, (W, H), flags=cv2.INTER_LINEAR,
                             borderMode=cv2.BORDER_REFLECT)

        writer.write(np.clip(out, 0, 255).astype(np.uint8))
        if i % 60 == 0:
            print(f"frame {i + 1}/{N}")

    writer.release()
    print(f"Saved {args.out}  ({N} frames, {args.seconds}s loop, {W}x{H})")


if __name__ == "__main__":
    main()