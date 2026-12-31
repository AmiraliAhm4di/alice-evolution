from particles import Particle, ParticleType, ParticleState, correcting, distance
import json
from pathlib import Path
import random

WORLD_HEIGHT = 60
WORLD_WIDTH = 60
PARTICLE_RADIUS = 5
CONTACT_DISTANCE = PARTICLE_RADIUS * 2 + 1
STRUCTURAL_JOIN_PROBABILITY = 0.0003
STRUCTURAL_BREAK_PROBABILITY = 0.00003
COUNT_A = 3
COUNT_B = 3
COUNT_C = 3
COUNT_D = 3
PARTICLE_COUNT = COUNT_A + COUNT_B + COUNT_C + COUNT_D
seed = 50

EXPERIMENT_DIR = Path(__file__).resolve().parent.parent / "experiments"
EXPERIMENT_STEPS = 3600

def correct_overlaps(particles, radius, rng=random):
    for x in range(len(particles)):
        for y in range(x + 1, len(particles)):
            correcting(particles[x], particles[y], radius, rng)

def constrain_bonds(particles, bonds, radius):
    by_id = {p.id: p for p in particles}
    max_distance = 2 * radius + 1

    for a_id, b_id in sorted(bonds):
        a = by_id[a_id]
        b = by_id[b_id]

        d = distance(a, b)

        if d > max_distance:
            nx = (b.x - a.x) / d
            ny = (b.y - a.y) / d

            correction = (d - max_distance) / 2

            a.move(nx * correction, ny * correction)
            b.move(-nx * correction, -ny * correction)


def validate_geometry(particles, bonds, width, height, radius):
    tolerance = 1e-4

    for p in particles:
        if not (radius <= p.x <= width - radius and radius <= p.y <= height - radius):
            raise RuntimeError(f"Boundary violation: {p.id}")

    for x in range(len(particles)):
        for y in range(x + 1, len(particles)):
            a, b = particles[x], particles[y]

            if distance(a, b) < 2 * radius - tolerance:
                raise RuntimeError(f"Overlap: {a.id}, {b.id}, distance={distance(a, b):.9f}")

    by_id = {p.id: p for p in particles}

    for a_id, b_id in sorted(bonds):
        if distance(by_id[a_id], by_id[b_id]) > 2 * radius + 1 + tolerance:
            raise RuntimeError(f"Stretched bond: {a_id}, {b_id}")


def can_form_bond(p1, p2, bonds):
    if p1.id == p2.id:
        return False

    if p1.kind == p2.kind:
        return False

    if distance(p1, p2) > CONTACT_DISTANCE:
        return False

    if (p1.id, p2.id) in bonds or (p2.id, p1.id) in bonds:
        return False

    return bond_count(p1, bonds) < 3 and bond_count(p2, bonds) < 3

def try_form_bond(p1, p2, bonds, draw=None):
    if not can_form_bond(p1, p2, bonds):
        return False

    if draw is None:
        draw = random.random()

    if draw >= STRUCTURAL_JOIN_PROBABILITY:
        return False

    bond = tuple(sorted((p1.id, p2.id)))
    bonds.add(bond)
    return True

def break_bonds(bonds, reaction_rng, particles=None, events=None, step=None):
    broken = set()
    if events is not None:
        by_id = {p.id: p for p in particles}

    for bond in sorted(bonds):
        draw = reaction_rng.random()

        if draw < STRUCTURAL_BREAK_PROBABILITY:
            broken.add(bond)

            if events is not None:
                a = by_id[bond[0]]
                b = by_id[bond[1]]

                events.append({
                    "step": step,
                    "event": "bond_broken",
                    "ids": bond,
                    "types": (a.kind.value, b.kind.value),
                    "distance": distance(a, b),
                    "probability": STRUCTURAL_BREAK_PROBABILITY,
                    "draw": draw
                })

    bonds.difference_update(broken)
    return broken


def form_bonds(particles, bonds, broken, reaction_rng, events=None, step=None):
    pairs = []

    for x in range(len(particles)):
        for y in range(x + 1, len(particles)):
            a, b = particles[x], particles[y]
            pairs.append((a, b) if a.id < b.id else (b, a))

    reaction_rng.shuffle(pairs)

    for a, b in pairs:
        bond = tuple(sorted((a.id, b.id)))

        if bond in broken:
            continue

        if can_form_bond(a, b, bonds):
            draw = reaction_rng.random()

            if try_form_bond(a, b, bonds, draw=draw):
                if events is not None:
                    events.append({
                        "step": step,
                        "event": "bond_formed",
                        "ids": bond,
                        "types": (a.kind.value, b.kind.value),
                        "distance": distance(a, b),
                        "probability": STRUCTURAL_JOIN_PROBABILITY,
                        "draw": draw
                    })


def bond_count(particle, bonds):
    count = 0

    for bond in bonds:
        if particle.id in bond:
            count += 1
    return count

def simulation_step(
    particles, world_width, world_height,
    particle_radius, bonds,
    motion_rng=random, reaction_rng=None,
    events=None, step=None
):
    for p in particles:
        p.brownian_move(1 / 60, rng=motion_rng)
        p.boundaries(world_width, world_height, particle_radius)

    for attempt in range(100):
        correct_overlaps(particles, particle_radius, motion_rng)
        constrain_bonds(particles, bonds, particle_radius)

        for p in particles:
            p.boundaries(world_width, world_height, particle_radius)

        if attempt >= 29:
            try:
                validate_geometry(
                    particles, bonds,
                    world_width, world_height, particle_radius
                )
            except RuntimeError:
                continue
            else:
                break

    validate_geometry(particles, bonds, world_width, world_height, particle_radius)

    if reaction_rng is not None:
        broken = break_bonds(bonds, reaction_rng, particles, events, step)
        form_bonds(particles, bonds, broken, reaction_rng, events, step)

    validate_geometry(particles, bonds, world_width, world_height, particle_radius)

def snapshot(particles, bonds):
    return {"particles": [
            (p.id, p.kind.value, p.state.value, p.x, p.y)
            for p in sorted(particles, key=lambda p: p.id)
        ],
        "bonds": sorted(bonds)
    }

def initializing_particles(seed, count_a, count_b, count_c, count_d,
    world_width=WORLD_WIDTH, world_height=WORLD_HEIGHT, radius=PARTICLE_RADIUS):
    rng = random.Random(seed)

    if world_width < 2 * radius or world_height < 2 * radius:
        raise ValueError(f"Dish too small: seed={seed}")

    particle_types = (
        [ParticleType.A] * count_a +
        [ParticleType.B] * count_b +
        [ParticleType.C] * count_c +
        [ParticleType.D] * count_d
    )
    rng.shuffle(particle_types)
    particles = []

    for i, p_type in enumerate(particle_types):
        for _ in range(1000):
            x = rng.uniform(radius, world_width - radius)
            y = rng.uniform(radius, world_height - radius)

            p = Particle(i, p_type, ParticleState.NORMAL, x, y)

            no_overlap = True
            for other in particles:
                if distance(p, other) < 2 * radius:
                    no_overlap = False
                    break
            if no_overlap:
                particles.append(p)
                break
        else:
            raise RuntimeError(f"Placement failed: seed={seed}, particle={i}")
    return particles


def experiment(seed, steps=EXPERIMENT_STEPS, on_frame=None):
    particles = initializing_particles(seed, COUNT_A, COUNT_B, COUNT_C, COUNT_D)
    bonds = set()
    events = []
    motion_rng = random.Random(seed + 1)
    reaction_rng = random.Random(seed + 2)
    initial = snapshot(particles, bonds)

    step = 0
    for step in range(1, steps + 1):
        simulation_step(
            particles, WORLD_WIDTH, WORLD_HEIGHT, PARTICLE_RADIUS, bonds,
            motion_rng, reaction_rng, events, step
        )
        if on_frame is not None and not on_frame(particles, bonds):
            break

    return {
        "seed": seed,
        "steps": step,
        "initial": initial,
        "events": events,
        "final": snapshot(particles, bonds)
    }


def save_experiment(result):
    EXPERIMENT_DIR.mkdir(exist_ok=True)
    path = EXPERIMENT_DIR / f"experiment_{result['seed']}_{result['steps']}.json"
    with path.open("w", encoding="utf-8") as file:
        json.dump(result, file, indent=4, allow_nan=False)
    print(f"Experiment saved: {path}")
    return path
