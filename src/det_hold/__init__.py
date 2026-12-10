"""N-frame detection hold. Same rules as PickPolicy.observe_target."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class HoldConfig:
    stable_frames: int = 2
    lost_target_s: float = 2.0
    min_score: float = 0.35
    near_m: float = 0.03


@dataclass
class HoldState:
    xy: tuple[float, float] | None = None
    stable: int = 0
    time_since: float = 0.0
    locked: bool = False


class DetectionHold:
    """Accept a (x, y, score) stream. Lock after N near frames. Drop on timeout."""

    def __init__(self, cfg: HoldConfig | None = None) -> None:
        self.cfg = cfg or HoldConfig()
        self.reset()

    def reset(self) -> None:
        self.s = HoldState()

    def update(self, x: float, y: float, score: float, dt: float) -> HoldState:
        c = self.cfg
        if score < c.min_score:
            self.s.stable = 0
            self.s.time_since += dt
            if self.s.time_since > c.lost_target_s:
                self.s.locked = False
                self.s.xy = None
            return self.s
        if self.s.xy is not None:
            dx = x - self.s.xy[0]
            dy = y - self.s.xy[1]
            if dx * dx + dy * dy > c.near_m * c.near_m:
                self.s.stable = 1
                self.s.xy = (x, y)
                self.s.locked = False
                self.s.time_since = 0.0
                return self.s
            self.s.stable += 1
        else:
            self.s.stable = 1
            self.s.xy = (x, y)
        self.s.time_since = 0.0
        if self.s.stable >= c.stable_frames:
            self.s.locked = True
        return self.s
