"""Đo bố cục tối giản của ảnh và soát theo ngưỡng `system/15_MINIMALISM.md` §2.

Cần: opencv-python, numpy (không như t1lint, tool này dùng thư viện ngoài).

    python tools/minimal_measure.py <thư mục hoặc ảnh...> [--json out.json] [--sheet out.jpg]

Đo mỗi ảnh:
- khoảng trống: lưới 24x24, ô có mật độ cạnh (Canny) dưới 1,5% là trống;
- chân trời: hàng có chuyển sáng theo chiều dọc mạnh nhất (0 = mép trên, 1 = mép dưới);
- bão hoà trung bình, tương phản (độ lệch chuẩn độ sáng);
- 5 màu chính (k-means trong Lab) và tỷ phần.
Vân mịn (cát gợn, cỏ, ruộng) bị tính là có chi tiết, nên khoảng trống đo được là cận dưới.
Cỡ chủ thể KHÔNG đo được tin cậy bằng cách này; soát bằng mắt (ngưỡng ≤ 15% khung).
"""
import argparse
import json
import sys
from pathlib import Path

import cv2
import numpy as np

EXTS = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}
TH = {"negative_space_min": 0.60, "saturation_max": 0.55, "contrast_max": 0.26, "horizon_band": (0.45, 0.55)}


def load(p):
    img = cv2.imdecode(np.fromfile(str(p), np.uint8), cv2.IMREAD_COLOR)
    if img is None:
        raise ValueError(f"không đọc được {p}")
    return img


def measure(img, grid=24):
    h, w = img.shape[:2]
    s = 480 / max(h, w)
    sm = cv2.resize(img, (max(1, int(w * s)), max(1, int(h * s))), interpolation=cv2.INTER_AREA)
    sh, sw = sm.shape[:2]
    gray = cv2.cvtColor(sm, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(cv2.GaussianBlur(gray, (5, 5), 0), 40, 120)
    busy = np.zeros((grid, grid), bool)
    for y in range(grid):
        for x in range(grid):
            c = edges[y * sh // grid:(y + 1) * sh // grid, x * sw // grid:(x + 1) * sw // grid]
            busy[y, x] = c.size and c.mean() / 255 > 0.015
    blur = cv2.GaussianBlur(gray, (0, 0), 3).astype(np.float32)
    dy = np.abs(np.diff(blur, axis=0)).mean(axis=1)
    dy[: int(sh * 0.05)] = 0
    dy[int(sh * 0.95):] = 0
    lab = cv2.cvtColor(sm, cv2.COLOR_BGR2LAB).reshape(-1, 3).astype(np.float32)
    crit = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 0.5)
    _, lbl, ctr = cv2.kmeans(lab, 5, None, crit, 3, cv2.KMEANS_PP_CENTERS)
    share = np.bincount(lbl.ravel(), minlength=5) / len(lbl)
    pal = []
    for k in np.argsort(-share):
        b, g, r = cv2.cvtColor(ctr[k].reshape(1, 1, 3).astype(np.uint8), cv2.COLOR_LAB2BGR)[0, 0]
        pal.append({"hex": f"#{r:02X}{g:02X}{b:02X}", "share": round(float(share[k]), 3)})
    hsv = cv2.cvtColor(sm, cv2.COLOR_BGR2HSV)
    return {
        "size": [w, h],
        "negative_space": round(float(1 - busy.mean()), 3),
        "horizon_y": round(float(np.argmax(dy)) / sh, 3),
        "saturation": round(float(hsv[..., 1].mean() / 255), 3),
        "contrast": round(float(gray.std() / 255), 3),
        "palette": pal,
    }, sm, busy


def verdict(m):
    bad = []
    if m["negative_space"] < TH["negative_space_min"]:
        bad.append("ít khoảng trống")
    if m["saturation"] > TH["saturation_max"]:
        bad.append("bão hoà cao")
    if m["contrast"] > TH["contrast_max"]:
        bad.append("tương phản cao")
    lo, hi = TH["horizon_band"]
    if lo <= m["horizon_y"] <= hi:
        bad.append("chân trời giữa khung (kiểm bằng mắt)")
    return bad


def tile(sm, busy, m):
    vis = sm.copy()
    sh, sw = vis.shape[:2]
    g = busy.shape[0]
    ov = vis.copy()
    for y, x in zip(*np.nonzero(busy)):
        cv2.rectangle(ov, (x * sw // g, y * sh // g), ((x + 1) * sw // g, (y + 1) * sh // g), (0, 0, 255), -1)
    vis = cv2.addWeighted(ov, 0.35, vis, 0.65, 0)
    for t in (1 / 3, 2 / 3):
        cv2.line(vis, (int(sw * t), 0), (int(sw * t), sh), (255, 255, 255), 1)
        cv2.line(vis, (0, int(sh * t)), (sw, int(sh * t)), (255, 255, 255), 1)
    cv2.line(vis, (0, int(m["horizon_y"] * sh)), (sw, int(m["horizon_y"] * sh)), (0, 220, 255), 2)
    x0 = 0
    for c in m["palette"]:
        hx = c["hex"]
        x1 = x0 + int(sw * c["share"]) + 1
        cv2.rectangle(vis, (x0, sh - 20), (x1, sh), (int(hx[5:7], 16), int(hx[3:5], 16), int(hx[1:3], 16)), -1)
        x0 = x1
    return cv2.resize(vis, (300, int(300 * sh / sw)))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("paths", nargs="+")
    ap.add_argument("--json")
    ap.add_argument("--sheet")
    a = ap.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")  # Windows cp1252 không in được tiếng Việt
    files = []
    for p in map(Path, a.paths):
        files += sorted(f for f in p.iterdir() if f.suffix.lower() in EXTS) if p.is_dir() else [p]
    res, tiles = {}, []
    for f in files:
        m, sm, busy = measure(load(f))
        m["flags"] = verdict(m)
        res[f.name] = m
        tiles.append(tile(sm, busy, m))
        print(f"{'PASS' if not m['flags'] else 'XEM '}  {f.name[:40]:40}  trống {m['negative_space']:.2f}  "
              f"chân trời {m['horizon_y']:.2f}  bão hoà {m['saturation']:.2f}  tương phản {m['contrast']:.2f}  "
              f"{', '.join(m['flags'])}")
    if a.json:
        Path(a.json).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    if a.sheet and tiles:
        hmax = max(t.shape[0] for t in tiles)
        tiles = [cv2.copyMakeBorder(t, 0, hmax - t.shape[0], 0, 0, cv2.BORDER_CONSTANT) for t in tiles]
        rows = [tiles[i:i + 6] for i in range(0, len(tiles), 6)]
        rows = [np.hstack(r + [np.zeros_like(tiles[0])] * (6 - len(r))) for r in rows]
        cv2.imwrite(a.sheet, np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 88])


if __name__ == "__main__":
    main()
