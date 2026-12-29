import random
from particles import Particle
from particles import ParticleState
from particles import ParticleType
from particles import distance
from particles import overlap
from simulation import WORLD_HEIGHT, WORLD_WIDTH, PARTICLE_RADIUS, simulation_step, initializing_particles
from simulation import CONTACT_DISTANCE, can_form_bond, can_form_broader_bond, try_form_bond

particles = initializing_particles(20, 1, 1, 0, 0)
a, b = particles

a.x, a.y = 400, 300
b.x, b.y = 410.5, 300

bonds = set()

assert not try_form_bond(a, b, bonds, draw=0.5)
assert bonds == set()

assert try_form_bond(a, b, bonds, draw=0.0001)
assert bonds == {(0, 1)}

bonds = set()
b.x = 411.5

assert not try_form_bond(a, b, bonds, draw=0.0001)
assert bonds == set()

print("All tests passed")