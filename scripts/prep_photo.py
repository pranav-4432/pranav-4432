#!/usr/bin/env python3
"""Prepare a portrait for ASCII conversion using OpenCV GrabCut.

Usage: python scripts/prep_photo.py [input-image] [output-grayscale.png]
The source photograph is expected to have one centered person against a
reasonably separable background. The resulting grayscale image is square.
"""
import os, sys
import cv2
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
INP = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "source-photo.png")
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "..", "source-prepped.png")

image = Image.open(INP).convert("RGB")
rgb = np.asarray(image)
h, w = rgb.shape[:2]
mask = np.zeros((h, w), np.uint8)
bgd, fgd = np.zeros((1, 65), np.float64), np.zeros((1, 65), np.float64)
rect = (max(2, int(w*.01)), max(2, int(h*.02)), int(w*.98), int(h*.96))
cv2.grabCut(cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR), mask, rect, bgd, fgd, 8, cv2.GC_INIT_WITH_RECT)
alpha = np.where((mask == cv2.GC_FGD) | (mask == cv2.GC_PR_FGD), 255, 0).astype(np.uint8)
n, labels, stats, _ = cv2.connectedComponentsWithStats((alpha > 0).astype(np.uint8), 8)
if n > 1:
    largest = 1 + np.argmax(stats[1:, cv2.CC_STAT_AREA])
    alpha = np.where(labels == largest, 255, 0).astype(np.uint8)
alpha = cv2.GaussianBlur(alpha, (0, 0), 1.0)
ys, xs = np.where(alpha > 20)
if not len(xs):
    raise RuntimeError("Could not isolate a foreground subject; check the source photo.")
side = max(xs.max()-xs.min(), ys.max()-ys.min()) + 60
cx, cy = (xs.min()+xs.max())//2, (ys.min()+ys.max())//2
x0, y0 = cx-side//2, cy-side//2
canvas = np.full((side, side), 255, np.uint8)
sx0, sy0, sx1, sy1 = max(x0,0), max(y0,0), min(x0+side,w), min(y0+side,h)
gray = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)
smooth = gray.copy()
for _ in range(3):
    smooth = cv2.bilateralFilter(smooth, 9, 40, 9)
lo, hi = np.percentile(smooth[alpha > 128], [2, 92])
tone = np.clip((smooth.astype(np.float32)-lo)/max(1,hi-lo), 0, 1)
fine = cv2.GaussianBlur(smooth, (0,0), 1.5).astype(np.float32)
coarse = cv2.GaussianBlur(smooth, (0,0), 6).astype(np.float32)
lines = np.clip((coarse-fine)/40.0, 0, 1)
processed = np.clip(tone-0.6*lines, 0, 1)*255
feather = cv2.GaussianBlur(alpha.astype(np.float32)/255.0, (0,0), 1.0)
processed = processed*feather + 255*(1-feather)
canvas[sy0-y0:sy1-y0, sx0-x0:sx1-x0] = processed[sy0:sy1, sx0:sx1].astype(np.uint8)
Image.fromarray(canvas, mode="L").save(OUT)
print(f"Wrote {OUT}: {side} x {side}")
