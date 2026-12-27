import random
from particles import Particle
from particles import ParticleState
from particles import ParticleType
from particles import distance
from particles import overlap
from simulation import WORLD_HEIGHT, WORLD_WIDTH, PARTICLE_RADIUS, simulation_step, initializing_particles

particles = initializing_particles(20, 1, 1, 0, 0)

particles[0].x = 400
particles[0].y = 300
particles[1].x = 403
particles[1].y = 300

simulation_step(
    particles,
    WORLD_WIDTH,
    WORLD_HEIGHT,
    PARTICLE_RADIUS
)

distance = ((particles[0].x - particles[1].x)**2 + (particles[0].y - particles[1].y)**2)**0.5

print(distance)
