"""Replay a short detection stream on stdin: x y score dt per line."""

from __future__ import annotations

import argparse
import json
import sys

from det_hold import DetectionHold, HoldConfig


def main() -> None:
    p = argparse.ArgumentParser(description="N-frame detection hold.")
    p.add_argument("--stable", type=int, default=2)
    p.add_argument("--min-score", type=float, default=0.35)
    args = p.parse_args()
    h = DetectionHold(HoldConfig(stable_frames=args.stable, min_score=args.min_score))
    out = []
    for line in sys.stdin:
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        x, y, score, dt = map(float, line.split())
        s = h.update(x, y, score, dt)
        out.append({"xy": s.xy, "stable": s.stable, "locked": s.locked})
    print(json.dumps(out))


if __name__ == "__main__":
    main()
