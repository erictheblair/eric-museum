from PIL import Image, ImageDraw, ImageFilter
import random, numpy as np
W, H = 1536, 192
heights = [12, 15, 19, 24, 30, 40, 52]
r = random.Random(4); rng = np.random.default_rng(4)
base = np.array([92, 62, 38], float)  # mid-brown; rooms tint it
out = np.zeros((H, W, 3), np.uint8); y = 0
for i, h in enumerate(heights):
    row = np.zeros((h, W, 3), float); x = 0
    while x < W:
        L = r.randint(380, 720)
        if W - x - L < 220: L = W - x
        # grain: noise smeared sideways (wrap-safe via roll later)
        n = Image.fromarray((rng.random((h * 2, L + 200)) * 255).astype(np.uint8)).filter(ImageFilter.BoxBlur(0))
        n = n.resize((L + 200, h * 2)).filter(ImageFilter.GaussianBlur((0.1)))
        g = np.array(n.resize(((L + 200) // 40, h * 2)).resize((L + 200, h * 2), Image.BICUBIC), float)[:h, 100:100 + L] / 255
        fine = np.array(Image.fromarray((rng.random((h, L // 25 + 2)) * 255).astype(np.uint8)).resize((L, h), Image.BICUBIC), float) / 255
        tone = r.uniform(.82, 1.18)
        v = tone * (0.86 + 0.18 * g + 0.10 * fine)
        row[:, x:x + L] = base * v[..., None]
        row[:, x] = (24, 14, 8)
        x += L
    row = np.roll(row, r.randrange(W), axis=1)
    row[0] = (26, 15, 8)
    row *= (.72 + .28 * i / (len(heights) - 1))
    out[y:y + h] = np.clip(row, 0, 255).astype(np.uint8); y += h
Image.fromarray(out).save('/home/user/eric-museum/rooms/floor-planks.jpg', quality=84)
