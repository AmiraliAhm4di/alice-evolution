from particles import Particle, ParticleType, ParticleState
import random

WORLD_HEIGHT = 600
WORLD_WIDTH = 800
PARTICLE_RADIUS = 5
PARTICLE_COUNT = 500

p = Particle(0, ParticleType.A, ParticleState.NORMAL, 150, 100)

particles = []
for i in range(PARTICLE_COUNT):
    x = random.uniform(5, 795)
    y = random.uniform(5, 550)

    p_type = random.choice([ParticleType.A, ParticleType.B, ParticleType.C, ParticleType.D])
    p = Particle(id=i, kind=p_type, state=ParticleState.NORMAL, x=x, y=y)
    particles.append(p)

print(particles)

