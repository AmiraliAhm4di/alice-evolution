from particles import Particle, ParticleType, ParticleState, correcting
import random

WORLD_HEIGHT = 600
WORLD_WIDTH = 800
PARTICLE_RADIUS = 5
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
    for i in range(len(particles)):
        for j in range(i + 1, len(particles)):
            correcting(particles[i], particles[j], radius)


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

