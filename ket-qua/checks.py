"""Flag cuboids for review using a local VF point cloud and a snapshot CSV.

Team T054 (Day 24) — 7 rules:
  Starter rules:
    - R_DAY           (E2): bottom height gap vs local ground > 0.30 m
    - R_SIZE          (E3): dimensions outside Table 4.3 +/- 15%
    - R_PTS           (E6): fewer than 5 LiDAR points inside cuboid
  Added Team T054 rules:
    - R_OVERLAP       (E6): duplicate/overlapping cuboids with BEV-IoU > 0.30
    - R_YAW_PCA       (E1): heading misaligned > 30 deg vs principal axis of object points
    - R_CENTER_OFFSET (E7): cuboid center shifted from object point cluster > 0.35 m
    - R_GHOST_GROUND  (E6): box points sit flat on ground surface (ghost box on road/curb)
"""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import sys

import numpy as np

FIELDS = "frame,id,class,x,y,z,l,w,h,yaw,occluded".split(",")
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}


class Context:
    def __init__(self, points, boxes):
        self.points = points
        self.boxes = boxes

    def local_xy(self, box, pts=None):
        arr = self.points if pts is None else pts
        dx = arr[:, 0] - box["x"]
        dy = arr[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return c * dx + s * dy, -s * dx + c * dy

    def footprint(self, box):
        u, v = self.local_xy(box)
        return abs(u), abs(v)

    def points_in_box(self, box):
        u, v = self.footprint(box)
        z = self.points[:, 2]
        return self.points[(u <= box["l"] / 2) & (v <= box["w"] / 2)
                           & (abs(z - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = self.points[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def size_range(self, cls):
        return tuple((low * 0.85, high * 1.15) for low, high in SIZES[cls])

    def neighbors(self, box, radius):
        return [other for other in self.boxes if other["id"] != box["id"]
                and math.hypot(other["x"] - box["x"], other["y"] - box["y"]) <= radius]


def _box_corners(b):
    c, s = math.cos(b["yaw"]), math.sin(b["yaw"])
    return [(b["x"] + c * u - s * v, b["y"] + s * u + c * v)
            for u, v in ((b["l"] / 2, b["w"] / 2), (-b["l"] / 2, b["w"] / 2),
                         (-b["l"] / 2, -b["w"] / 2), (b["l"] / 2, -b["w"] / 2))]


def _poly_area(poly):
    return abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]))) / 2


def _line_cross(p, q, a, b):
    dx, dy, ex, ey = q[0] - p[0], q[1] - p[1], b[0] - a[0], b[1] - a[1]
    denom = dx * ey - dy * ex
    if abs(denom) < 1e-12:
        return p
    t = ((a[0] - p[0]) * ey - (a[1] - p[1]) * ex) / denom
    return p[0] + t * dx, p[1] + t * dy


def _clip_poly(subject, clipper):
    out = subject
    for (ax, ay), (bx, by) in zip(clipper, clipper[1:] + clipper[:1]):
        inside = lambda p: (bx - ax) * (p[1] - ay) - (by - ay) * (p[0] - ax) >= 0
        src, out = out, []
        for p, q in zip(src, src[1:] + src[:1]):
            if inside(q):
                if not inside(p):
                    out.append(_line_cross(p, q, (ax, ay), (bx, by)))
                out.append(q)
            elif inside(p):
                out.append(_line_cross(p, q, (ax, ay), (bx, by)))
        if not out:
            return []
    return out


def bev_iou(a, b):
    if math.hypot(a["x"] - b["x"], a["y"] - b["y"]) > (a["l"] + b["l"]) / 2 + (a["w"] + b["w"]) / 2:
        return 0.0
    inter = _clip_poly(_box_corners(a), _box_corners(b))
    inter_area = _poly_area(inter) if len(inter) >= 3 else 0.0
    union = a["l"] * a["w"] + b["l"] * b["w"] - inter_area
    return inter_area / union if union > 0 else 0.0


def _above_ground_points(box, ctx, clearance=0.25):
    pts = ctx.points_in_box(box)
    if len(pts) == 0:
        return pts
    ground = ctx.ground_z(box)
    bottom = box["z"] - box["h"] / 2
    ref_z = max(bottom, ground) if ground is not None else bottom
    return pts[pts[:, 2] >= ref_z + clearance]


def rule_day(box, ctx):
    ground = ctx.ground_z(box)
    bottom = box["z"] - box["h"] / 2
    return ["E2"] if ground is not None and abs(bottom - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = ctx.size_range(box["cls"])
    return ["E3"] if any(not low <= box[axis] <= high
                          for axis, (low, high) in zip(("l", "w", "h"), bounds)) else []


def rule_pts(box, ctx):
    # Few points are a reason to inspect E6, including when a real object is occluded.
    return ["E6"] if len(ctx.points_in_box(box)) < 5 else []


def rule_overlap(box, ctx):
    """Flag duplicate/heavily overlapping cuboids (BEV-IoU > 0.30) as E6."""
    radius = max(box["l"], box["w"]) + 10.0
    for other in ctx.neighbors(box, radius):
        if bev_iou(box, other) > 0.30:
            return ["E6"]
    return []


def rule_yaw_pca(box, ctx):
    """Flag elongated vehicles whose cuboid yaw deviates > 30 deg from the XY PCA axis of points."""
    if box["cls"] not in {"Car", "Truck", "Bus"} or box["l"] < 1.5 * box["w"]:
        return []
    pts = _above_ground_points(box, ctx, clearance=0.25)
    if len(pts) < 15:
        return []
    xy = pts[:, :2]
    centered = xy - xy.mean(axis=0)
    cov = np.cov(centered.T)
    eigvals, eigvecs = np.linalg.eigh(cov)
    lam_min, lam_max = float(eigvals[0]), float(eigvals[1])
    if lam_max <= 1e-4 or lam_max < 3.0 * max(lam_min, 0.0):
        return []
    major = eigvecs[:, 1]
    proj = centered @ major
    span = float(proj.max() - proj.min())
    if span < 0.45 * box["l"]:
        return []
    pca_yaw = math.atan2(float(major[1]), float(major[0]))
    diff = abs(pca_yaw - box["yaw"]) % math.pi
    angle_err = min(diff, math.pi - diff)
    return ["E1"] if angle_err > math.radians(30.0) else []


def rule_center_offset(box, ctx):
    """Flag unoccluded cuboids whose point cluster center is shifted > 0.35 m from box center."""
    if box["occluded"]:
        return []
    pts = _above_ground_points(box, ctx, clearance=0.25)
    if len(pts) < 15:
        return []
    u, v = ctx.local_xy(box, pts)
    u_min, u_max = float(u.min()), float(u.max())
    v_min, v_max = float(v.min()), float(v.max())
    span_u = u_max - u_min
    span_v = v_max - v_min
    shift_u = abs((u_min + u_max) / 2.0) if span_u >= 0.55 * box["l"] else 0.0
    shift_v = abs((v_min + v_max) / 2.0) if span_v >= 0.55 * box["w"] else 0.0
    if max(shift_u, shift_v) > 0.35:
        return ["E7"]
    return []


def rule_ghost_ground(box, ctx):
    """Flag boxes (>= 5 pts) whose points lie almost entirely flat on the road/ground surface."""
    pts = ctx.points_in_box(box)
    if len(pts) < 5:
        return []
    ground = ctx.ground_z(box)
    if ground is None:
        return []
    near_ground = np.count_nonzero(pts[:, 2] <= ground + 0.25)
    max_above = float(pts[:, 2].max() - ground)
    if near_ground / len(pts) >= 0.85 and max_above < 0.40:
        return ["E6"]
    return []


def load_snapshot(path):
    boxes = {}
    seen = set()
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if not set(FIELDS) <= set(reader.fieldnames or ()):
            raise ValueError(f"{path}: thiếu cột snapshot")
        for row in reader:
            f, ident = row["frame"], row["id"]
            key = f, ident
            box = {k: float(row[k]) for k in ("x", "y", "z", "l", "w", "h", "yaw")}
            if (key in seen or not ident or row["class"] not in SIZES
                    or not all(map(math.isfinite, box.values()))
                    or min(box["l"], box["w"], box["h"]) <= 0
                    or row["occluded"] not in {"0", "1"}):
                raise ValueError(f"{path}:{reader.line_num}: hộp không hợp lệ hoặc trùng ID")
            seen.add(key)
            if math.hypot(box["x"], box["y"]) <= 50:
                boxes.setdefault(f, []).append(dict(box, frame=f, id=ident, cls=row["class"],
                                                    occluded=row["occluded"] == "1"))
    return boxes


def load_points(data_dir, frame):
    match = re.fullmatch(r"s(\d{2})f(\d{2})", frame)
    if match is None:
        raise ValueError(f"Frame không hợp lệ: {frame}")
    seq, idx = match.groups()
    files = sorted((data_dir / f"sequence_{seq}" / "lidar").glob("*.bin"))
    if int(idx) >= len(files):
        raise ValueError(f"Không tìm thấy BIN VF cho {frame}")
    path = files[int(idx)]
    if not path.stat().st_size or path.stat().st_size % 16:
        raise ValueError(f"{path}: kích thước BIN không hợp lệ")
    return np.fromfile(path, dtype="<f4").reshape(-1, 4)


def compare_flags(flags, boxes, audit):
    """Quick check on one snapshot. Only meaningful when the audit errors still exist in it;
    on a K2 snapshot they were already fixed, so recall would be near zero by construction."""
    comparable = {(box["frame"], box["id"]) for frame in boxes.values() for box in frame}
    with audit.open(newline="", encoding="utf-8-sig") as handle:
        rows = csv.DictReader(handle)
        if not {"frame", "box_id", "ma_loi"} <= set(rows.fieldnames or ()):
            raise ValueError("Nhật ký thiếu frame, box_id hoặc ma_loi")
        keys = {(r["frame"], r["box_id"], r["ma_loi"]) for r in rows if r["ma_loi"]}
    observed = {key for key in keys if key[:2] in comparable}
    raised = {(f, ident, code) for f, ident, code, _ in flags}
    hits = len(observed & raised)
    return {"khop": hits, "audit_so_duoc": len(observed), "audit_ngoai_mau": len(keys - observed),
            "co_duy_nhat": len(raised), "recall": hits / len(observed) if observed else None,
            "precision": hits / len(raised) if raised else None}


def write_flags(handle, flags):
    writer = csv.writer(handle, lineterminator="\n")
    writer.writerow(("frame", "box_id", "ma_loi", "luat"))
    writer.writerows(flags)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("--data-vf", type=Path, required=True)
    parser.add_argument("--audit", type=Path,
                        help="Chỉ để thử nhanh trên MỘT snapshot chưa sửa. Recall/precision cho báo cáo: "
                             "dùng scripts/script_eval.py (chạy trên snapshot T và K1, không phải K2)")
    parser.add_argument("--out", type=Path, help="Ghi cờ CSV UTF-8 trực tiếp vào tệp")
    args = parser.parse_args()
    rules = [(f"R_{name[5:].upper()}", rule) for name, rule in globals().items()
             if name.startswith("rule_") and callable(rule)]
    try:
        boxes = load_snapshot(args.snapshot)
        flags = []
        for frame, rows in boxes.items():
            ctx = Context(load_points(args.data_vf, frame), rows)
            for box in rows:
                for label, rule in rules:
                    flags.extend((frame, box["id"], code, label) for code in rule(box, ctx))
        summary = {"cuboid": sum(map(len, boxes.values())), "co": len(flags)}
        if args.audit:
            summary.update(compare_flags(flags, boxes, args.audit))
    except (OSError, ValueError) as exc:
        parser.exit(2, f"{exc}\n")
    if args.out:
        with args.out.open("w", encoding="utf-8", newline="") as handle:
            write_flags(handle, flags)
    else:
        write_flags(sys.stdout, flags)
    print(json.dumps(summary, ensure_ascii=False), file=sys.stderr)


if __name__ == "__main__":
    main()
