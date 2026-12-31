import json
import os
from pathlib import Path
from unittest.mock import patch

import simulation
from simulation import experiment, save_experiment
from particles import distance


def test_replay():
    first = experiment(50)
    second = experiment(50)
    assert first == second
    assert len(first["final"]["particles"]) == 12
    assert first["events"][0]["step"] == 909
    assert first["events"][0]["ids"] == (9, 11)
    assert first["initial"]["particles"] != first["final"]["particles"]

    other = experiment(51, steps=1)
    assert other["final"]["particles"] != experiment(50, steps=1)["final"]["particles"]

    path = save_experiment(first)
    assert path.parent == Path(__file__).resolve().parents[1] / "experiments"
    assert json.loads(path.read_text(encoding="utf-8")) == json.loads(json.dumps(first))
    print("Deterministic replay and JSON round trip: Passed")


def test_viewer():
    import pygame
    import visualization

    # Seed 58 forms and breaks bonds within 1,300 steps at normal probabilities.
    frames = []
    changes = []
    previous = set()
    draw = visualization.draw_frame

    def check_frame(screen, particles, bonds):
        draw(screen, particles, bonds)
        assert len(particles) == 12
        frames.append([(p.x, p.y) for p in particles])
        for p in particles:
            assert 5 <= p.x <= 55 and 5 <= p.y <= 55
            center = (int(p.x * visualization.SCALE), int(p.y * visualization.SCALE))
            if not simulation.bond_count(p, bonds):
                assert screen.get_at(center)[:3] != (20, 30, 45)

        for pair in previous ^ bonds:
            a, b = (particles[i] for i in pair)
            event = "bond_formed" if pair in bonds else "bond_broken"
            changes.append((len(frames), event, pair, distance(a, b)))
        previous.clear()
        previous.update(bonds)

    drivers = {"SDL_VIDEODRIVER": "dummy", "SDL_AUDIODRIVER": "dummy"}
    with (
        patch.dict(os.environ, drivers),
        patch.object(visualization, "draw_frame", check_frame),
        patch.object(pygame.time, "Clock")
    ):
        result = visualization.run(58, 1300)
        path = simulation.EXPERIMENT_DIR / "experiment_58_1300.json"
        assert json.loads(path.read_text(encoding="utf-8")) == json.loads(json.dumps(result))

    assert len(frames) == 1300
    for i in range(12):
        for start in range(0, len(frames), 100):
            assert len({frame[i] for frame in frames[start:start + 100]}) > 1

    assert {e["event"] for e in result["events"]} == {"bond_formed", "bond_broken"}
    assert all(e["draw"] < e["probability"] for e in result["events"])
    assert changes == [(e["step"], e["event"], e["ids"], e["distance"])
                       for e in result["events"]]
    assert result == experiment(58, 1300)
    print("Viewer motion, boundaries, reactions, saving and replay: Passed")


if __name__ == "__main__":
    test_replay()
    test_viewer()
