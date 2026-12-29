from particles import Particle, ParticleType, ParticleState, correcting, distance
import random

WORLD_HEIGHT = 600
WORLD_WIDTH = 800
PARTICLE_RADIUS = 5
CONTACT_DISTANCE = PARTICLE_RADIUS * 2 + 1
STRUCTURAL_JOIN_PROBABILITY = 0.0003
COUNT_A = 3
COUNT_B = 3
COUNT_C = 3
COUNT_D = 3
PARTICLE_COUNT = COUNT_A + COUNT_B + COUNT_C + COUNT_D
seed = 50

p = Particle(0, ParticleType.A, ParticleState.NORMAL, 150, 100)
particle_types = (
    [ParticleType.A] * COUNT_A +
    [ParticleType.B] * COUNT_B +
    [ParticleType.C] * COUNT_C +
    [ParticleType.D] * COUNT_D
)

def correct_overlaps(particles, radius):
    for x in range(len(particles)):
        for y in range(x + 1, len(particles)):
            correcting(particles[x], particles[y], radius)

def can_form_bond(p1, p2, bonds):
    if p1.id == p2.id:
        return False

    if p1.kind == p2.kind:
        return False

    if distance(p1, p2) > CONTACT_DISTANCE:
        return False

    for bond in bonds:
        if p1.id in bond or p2.id in bond:
            return False
    return True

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

def can_form_broader_bond(p1, p2, bonds):
    if p1.id == p2.id:
        return False

    if distance(p1, p2) > CONTACT_DISTANCE:
        return False

    bond = tuple(sorted((p1.id, p2.id)))

    if bond in bonds:
        return False

    if bond_count(p1, bonds) >= 3:
        return False

    if bond_count(p2, bonds) >= 3:
        return False
    return True

def bond_count(particle, bonds):
    count = 0

    for bond in bonds:
        if particle.id in bond:
            count += 1
    return count

def simulation_step(particles, world_width, world_height, particle_radius):
    for p in particles:
        p.brownian_move(1 / 60)
        p.boundaries(world_width, world_height, particle_radius)

    for _ in range(30):
        correct_overlaps(particles, particle_radius)
        for p in particles:
            p.boundaries(world_width, world_height, particle_radius)


def initializing_particles(seed, count_a, count_b, count_c, count_d):
    random.seed(seed)

    particle_types = (
        [ParticleType.A] * count_a +
        [ParticleType.B] * count_b +
        [ParticleType.C] * count_c +
        [ParticleType.D] * count_d
    )
    particles = []

    for i in range(len(particle_types)):
        x = random.uniform(5, 795)
        y = random.uniform(5, 550)

        p_type = particle_types[i]
        p = Particle(id=i, kind=p_type, state=ParticleState.NORMAL, x=x, y=y)
        particles.append(p)

    for _ in range(5):
        correct_overlaps(particles, PARTICLE_RADIUS)

        for p in particles:
            p.boundaries(WORLD_WIDTH, WORLD_HEIGHT, PARTICLE_RADIUS)
    return particles

particles = initializing_particles(seed, COUNT_A, COUNT_B, COUNT_C, COUNT_D)

