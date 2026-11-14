import random
from alice.particles import Particle
from alice.particles import ParticleState
from alice.particles import ParticleType
from alice.particles import distance
from alice.particles import overlap
from alice.simulation import WORLD_HEIGHT, WORLD_WIDTH, PARTICLE_RADIUS

alpha = Particle(1, ParticleType.A, ParticleState.NORMAL, 0, 0)
gamma = Particle(2, ParticleType.B, ParticleState.NORMAL, 3, 4)

print(overlap(alpha, gamma, PARTICLE_RADIUS))