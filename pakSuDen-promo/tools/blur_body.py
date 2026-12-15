"""Tracked "frosted" blur over bare torso skin (aurat cover) for shirtless footage.

usage: python3 tools/blur_body.py <src.mp4> <start> <dur> <out.mp4> <mode> <models_dir> [debug.jpg]
  mode  torso : blur shoulders -> knees region (pose-tracked) plus bare skin inside it, plus a chest panel
                under the chin; face/forearms/shins stay sharp (standing / walking shots)
        tub   : chest panel under the chin + bare skin below the chin (seated bather who turns around)
        low   : only bare skin below the chin (bather lying in foam up to the neck)
        The face (pose landmarks 0-10) is always left untouched.
Models (MediaPipe): pose_landmarker_heavy.task, selfie_multiclass_256x256.tflite
The source file is only read. Output is a near-lossless H.264 at native resolution, 30 fps, no audio.
"""
import json, subprocess, sys

import cv2
import mediapipe as mp
import numpy as np
from mediapipe.tasks import python as mpt
from mediapipe.tasks.python import vision

src, ss, dur, out, mode, mdir = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), sys.argv[4], sys.argv[5], sys.argv[6]
debug = sys.argv[7] if len(sys.argv) > 7 else None

info = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                  "stream=width,height:stream_side_data=rotation", "-of", "json", src],
                                 capture_output=True, text=True).stdout)["streams"][0]
w, h = info["width"], info["height"]
if any(abs(sd.get("rotation", 0)) == 90 for sd in info.get("side_data_list", [])):
    w, h = h, w
raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(ss), "-t", str(dur), "-i", src, "-vf", "fps=30",
                      "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
frames = np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3)
N = len(frames)

pose = vision.PoseLandmarker.create_from_options(vision.PoseLandmarkerOptions(
    base_options=mpt.BaseOptions(model_asset_path=f"{mdir}/pose_landmarker_heavy.task"),
    running_mode=vision.RunningMode.VIDEO, num_poses=1,
    min_pose_detection_confidence=0.3, min_tracking_confidence=0.3))
seg = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(
    base_options=mpt.BaseOptions(model_asset_path=f"{mdir}/selfie_multiclass_256x256.tflite"),
    output_category_mask=True))

lm = np.full((N, 33, 3), np.nan)
skin = np.zeros((N, h, w), np.uint8)
for i, f in enumerate(frames):
    im = mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(f))
    r = pose.detect_for_video(im, int(i * 1000 / 30))
    if r.pose_landmarks:
        lm[i] = [[p.x * w, p.y * h, p.visibility] for p in r.pose_landmarks[0]]
    skin[i] = (seg.segment(im).category_mask.numpy_view().reshape(h, w) == 2)

# fill gaps + temporal smoothing of landmarks
t = np.arange(N)
for k in range(33):
    for c in range(2):
        v = lm[:, k, c]; ok = ~np.isnan(v)
        if ok.sum() >= 2:
            lm[:, k, c] = np.interp(t, t[ok], v[ok])
        elif ok.sum() == 1:
            lm[:, k, c] = v[ok][0]
ker = np.ones(5) / 5
for k in range(33):
    for c in range(2):
        v = lm[:, k, c]
        if not np.isnan(v).any():
            lm[:, k, c] = np.convolve(np.pad(v, 2, mode="edge"), ker, mode="valid")

def face_circle(p):
    face = p[0:11, :2]
    if np.isnan(face).any():
        return None
    c = face.mean(0)
    r = max(np.linalg.norm(p[7, :2] - p[8, :2]) * 0.95, np.ptp(face[:, 1]) * 1.6, 0.05 * h)
    return c, r

def chest_panel(m, fc, sx=2.1, sy=3.6):
    (cx, cy), r = fc
    x0, x1 = int(cx - sx * r), int(cx + sx * r)
    y0, y1 = int(cy + 0.55 * r), int(cy + sy * r)
    cv2.ellipse(m, ((cx, (y0 + y1) / 2), (x1 - x0, (y1 - y0) * 1.15), 0), 1, -1)

masks = np.zeros((N, h, w), np.float32)
for i in range(N):
    p = lm[i]; m = np.zeros((h, w), np.uint8)
    fc = face_circle(p)
    below = np.zeros((h, w), np.uint8)
    if fc is not None:
        below[int(fc[0][1] + 0.5 * fc[1]):, :] = 1
    if mode in ("tub", "low"):
        m = (skin[i] & below) if fc is not None else skin[i].copy()
        if mode == "tub" and fc is not None:
            chest_panel(m, fc)
    elif mode == "torso" and not np.isnan(p[[11, 12, 23, 24], :2]).any():
        sh, hp = p[[11, 12], :2], p[[23, 24], :2]
        kn = p[[25, 26], :2] if not np.isnan(p[[25, 26], :2]).any() else hp + (hp - sh) * 0.9
        tl = np.linalg.norm(sh.mean(0) - hp.mean(0))
        pad = 0.30 * tl
        pts = []
        for q in np.vstack([sh, hp, kn]):
            pts += [q + (pad, 0), q - (pad, 0), q + (0, pad * 0.5), q - (0, pad * 0.5)]
        top = sh.mean(0) - (0, 0.12 * tl)
        pts += [top + (pad, 0), top - (pad, 0)]
        roi = np.zeros_like(m)
        cv2.fillConvexPoly(roi, cv2.convexHull(np.array(pts, np.float32)).astype(np.int32), 1)
        core_pts = []
        for q in np.vstack([sh, hp]):
            core_pts += [q + (0.18 * tl, 0), q - (0.18 * tl, 0), q + (0, 0.1 * tl), q - (0, 0.1 * tl)]
        cv2.fillConvexPoly(m, cv2.convexHull(np.array(core_pts, np.float32)).astype(np.int32), 1)
        m |= (skin[i] & roi)
        if fc is not None:
            chest_panel(m, fc, 1.7, 3.0)
    else:  # torso mode without a pose: cover all bare skin
        m = skin[i].copy()
    if fc is not None:
        cv2.circle(m, tuple(int(v) for v in fc[0]), int(fc[1]), 0, -1)
    masks[i] = cv2.dilate(m, np.ones((11, 11), np.uint8)).astype(np.float32)

# temporal max over +-3 frames (no flicker leaks), then feather
acc = np.zeros_like(masks)
for i in range(N):
    lo, hi = max(0, i - 3), min(N, i + 4)
    acc[i] = masks[lo:hi].max(0)
sig = max(4, w / 110)
alpha = np.stack([cv2.GaussianBlur(a, (0, 0), sig) for a in acc])
alpha = np.clip(alpha * 1.4, 0, 1)

enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}",
                        "-r", "30", "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "12",
                        "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
s1, s2 = w / 22, w / 9
outs = []
for i, f in enumerate(frames):
    ff = f.astype(np.float32)
    frost = 0.6 * cv2.GaussianBlur(ff, (0, 0), s1) + 0.4 * cv2.GaussianBlur(ff, (0, 0), s2)
    a = alpha[i][..., None]
    o = (ff * (1 - a) + frost * a).clip(0, 255).astype(np.uint8)
    enc.stdin.write(o.tobytes())
    if debug: outs.append(o)
enc.stdin.close(); enc.wait()

if debug:
    idx = np.linspace(0, N - 1, 20).astype(int); tiles = []
    for i in idx:
        d = outs[i].copy()
        cv2.putText(d, f"{ss + i / 30:.2f}", (5, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 0), 2)
        tiles.append(cv2.resize(d, (int(w * 360 / h), 360)))
    sheet = np.vstack([np.hstack(tiles[:10]), np.hstack(tiles[10:])])
    cv2.imwrite(debug, cv2.cvtColor(sheet, cv2.COLOR_RGB2BGR))
print(f"{out}: {N} frames, mean cover {alpha.mean():.3f}")
