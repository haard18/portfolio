"""Cut a white-background illustration out and save it as a transparent WebP.

Usage: prep.py SRC DST_WEBP OUT_SIZE
Cuts at 2x OUT_SIZE (flood fill of near-white from the border), then downsamples so the
edge gets anti-aliased instead of a hard stair-step.
"""
import subprocess
import sys
from collections import deque

src, dst, out = sys.argv[1], sys.argv[2], int(sys.argv[3])
W = H = out * 2
raw = subprocess.run(
    ["ffmpeg", "-v", "error", "-i", src, "-vf", f"scale={W}:{H}:flags=lanczos", "-f", "rawvideo", "-pix_fmt", "rgba", "-"],
    capture_output=True, check=True,
).stdout
if len(raw) != W * H * 4:
    sys.exit(f"unexpected frame size from ffmpeg for {src}")


def white(i: int) -> bool:
    a = raw[4 * i + 3]
    if a < 20:
        return True
    return raw[4 * i] > 236 and raw[4 * i + 1] > 236 and raw[4 * i + 2] > 236


bg = bytearray(W * H)
q: deque[int] = deque()
for x in range(W):
    for y in (0, H - 1):
        i = y * W + x
        if white(i) and not bg[i]:
            bg[i] = 1
            q.append(i)
for y in range(H):
    for x in (0, W - 1):
        i = y * W + x
        if white(i) and not bg[i]:
            bg[i] = 1
            q.append(i)
while q:
    i = q.popleft()
    x = i % W
    for j in (i - 1 if x > 0 else -1, i + 1 if x < W - 1 else -1, i - W, i + W):
        if 0 <= j < W * H and not bg[j] and white(j):
            bg[j] = 1
            q.append(j)

# enclosed holes (inside a ribbon loop, a key ring, a mug handle) never touch the border, so the
# flood fill above misses them. Clear enclosed regions too, but only if they are pure paper white:
# cream parts of the drawing (badge cards, the mug) sit below this threshold and survive.
def pure(i: int) -> bool:
    return raw[4 * i] > 246 and raw[4 * i + 1] > 246 and raw[4 * i + 2] > 246


MIN_HOLE = (W * H) // 4000
seen = bytearray(bg)
for start in range(W * H):
    if seen[start] or not pure(start):
        continue
    region = [start]
    seen[start] = 1
    k = 0
    while k < len(region):
        i = region[k]
        k += 1
        x = i % W
        for j in (i - 1 if x > 0 else -1, i + 1 if x < W - 1 else -1, i - W, i + W):
            if 0 <= j < W * H and not seen[j] and pure(j):
                seen[j] = 1
                region.append(j)
    if len(region) >= MIN_HOLE:
        for i in region:
            bg[i] = 1

px = bytearray(raw)
for i in range(W * H):
    if bg[i]:
        # walnut-coloured RGB under the transparent area, so the resampled edge fades into
        # the desk instead of leaving a white halo
        px[4 * i:4 * i + 4] = b"\x3c\x2a\x1e\x00"

tmp = dst + ".rgba"
open(tmp, "wb").write(px)
png = dst + ".png"
subprocess.run(
    ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-i", tmp,
     "-vf", f"scale={out}:{out}:flags=lanczos", png],
    check=True,
)
subprocess.run(["cwebp", "-quiet", "-q", "82", "-alpha_q", "90", png, "-o", dst], check=True)
subprocess.run(["rm", "-f", tmp, png], check=True)
print("wrote", dst)
