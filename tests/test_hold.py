from det_hold import DetectionHold, HoldConfig


def test_lock_after_two_near_frames():
    h = DetectionHold(HoldConfig(stable_frames=2))
    h.update(0.33, 0.01, 0.9, 0.04)
    assert h.s.locked is False
    h.update(0.331, 0.011, 0.9, 0.04)
    assert h.s.locked is True
    assert h.s.xy is not None


def test_low_score_does_not_lock():
    h = DetectionHold()
    h.update(0.33, 0.0, 0.1, 0.04)
    h.update(0.33, 0.0, 0.1, 0.04)
    assert h.s.locked is False


def test_jump_resets_stable():
    h = DetectionHold()
    h.update(0.33, 0.0, 0.9, 0.04)
    h.update(0.45, 0.1, 0.9, 0.04)
    assert h.s.stable == 1
    assert h.s.locked is False


def test_lost_target_unlocks():
    h = DetectionHold(HoldConfig(lost_target_s=0.1, stable_frames=1))
    h.update(0.33, 0.0, 0.9, 0.04)
    assert h.s.locked is True
    h.update(0.33, 0.0, 0.05, 0.2)
    assert h.s.locked is False
    assert h.s.xy is None
