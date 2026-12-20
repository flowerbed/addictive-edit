#!/usr/bin/env python3
"""Cut the presenter out of a clip, keeping what they hold or sit behind.
  cutout.py PROJECT [--fill-from Y --cut-at Y] [--test N]
Reads PROJECT/raw/mNNNNN.png (from matte.swift) and PROJECT/source.mp4.
--fill-from / --cut-at  put back a microphone, stand or tool that the person detector dropped: every row between these
                        two heights is filled between the body's left and right edge. --cut-at is the desk line.
--test N                only do frame N and write PROJECT/test.jpg on bright green, to look for holes first."""
import argparse, os, cv2, numpy as np
a = argparse.ArgumentParser(); a.add_argument('project'); a.add_argument('--fill-from', type=int); a.add_argument('--cut-at', type=int); a.add_argument('--test', type=int); a = a.parse_args()
P = a.project; cap = cv2.VideoCapture(f'{P}/source.mp4'); n = 0
for d in ('cut', 'plate'): os.makedirs(f'{P}/footage/{d}', exist_ok=True)
while True:
    ok, f = cap.read(); p = f'{P}/raw/m{n:05d}.png'
    if not ok or not os.path.exists(p): break
    if a.test is not None and n != a.test: n += 1; continue
    h, w = f.shape[:2]; m = cv2.resize(cv2.imread(p, 0), (w, h)); b = (m > 110).astype(np.uint8)
    k, lab, st, _ = cv2.connectedComponentsWithStats(b)
    if k > 1: b = (lab == 1 + np.argmax(st[1:, 4])).astype(np.uint8)
    fill = np.zeros_like(b)
    if a.fill_from is not None:
        for y in range(a.fill_from, a.cut_at or h):
            x = np.flatnonzero(b[y])
            if len(x) > 40: fill[y, x[0] + 3:x[-1] - 2] = 255
    near = cv2.dilate(b, np.ones((9, 9), np.uint8)); out = np.maximum(np.where(near > 0, m, 0), cv2.GaussianBlur(fill, (5, 5), 0)).astype(np.uint8)
    if a.cut_at: out[a.cut_at:] = 0
    out = cv2.GaussianBlur(cv2.erode(out, np.ones((3, 3), np.uint8)), (3, 3), 0)
    if a.test is not None:
        al = out[..., None] / 255; cv2.imwrite(f'{P}/test.jpg', (f * al + np.array([0, 220, 0]) * (1 - al)).astype(np.uint8)); print('look at', f'{P}/test.jpg'); raise SystemExit
    cv2.imwrite(f'{P}/footage/cut/c{n:05d}.webp', np.dstack([f, out]), [cv2.IMWRITE_WEBP_QUALITY, 88])
    cv2.imwrite(f'{P}/footage/plate/p{n:05d}.jpg', f, [cv2.IMWRITE_JPEG_QUALITY, 90]); n += 1
print(n, 'frames cut out')
