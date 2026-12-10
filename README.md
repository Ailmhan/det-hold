# det-hold

Hysteresis for a noisy 2D detection stream: min score, N-frame proximity, lost-target timeout.

This is the gate inside [`ros2-perception-target`](https://github.com/Ailmhan/ros2-perception-target) `PickPolicy.observe_target`, without ROS. A tracker that flips every frame is not a grasp.

MIT. Author: Alimhan Nurekenov.

```bash
pip install -e ".[dev]"
python -m pytest -q
```

Defaults match the cell: `stable_frames=2`, `min_score=0.35`, `lost_target_s=2.0`, `near_m=0.03`.
