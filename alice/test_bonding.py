
import random
from simulation import initializing_particles, simulation_step, try_form_bond
from particles import Particle, ParticleType, ParticleState, distance

particles = initializing_particles(50, 1, 1, 0, 0)
a, b = particles

a.x, a.y = 5, 20
b.x, b.y = 15.5, 20

bonds = {(0, 1)}
distances = []

random.seed(50)

for step in range(60):
    simulation_step(particles, 60, 60, 5, bonds)

    d = distance(a, b)
    distances.append(d)
    assert 10 - 1e-6 <= d <= 11 + 1e-6, (step + 1, d)

    for p in particles:
        assert 5 <= p.x <= 55
        assert 5 <= p.y <= 55

assert bonds == {(0, 1)}

print("Min distance:", round(min(distances), 6))
print("Max distance:", round(max(distances), 6))


# Four possible neighbors, but only three available bonds.
center = Particle(0, ParticleType.A, ParticleState.NORMAL, 30, 30)
neighbors = [
    Particle(i, ParticleType.B, ParticleState.NORMAL, x, y)
    for i, (x, y) in enumerate([(20, 30), (40, 30), (30, 20), (30, 40)], 1)
]
bonds = set()
assert not try_form_bond(center, center, bonds, draw=0)
assert not try_form_bond(center, neighbors[0], bonds, draw=0.0003)
same = Particle(5, ParticleType.A, ParticleState.NORMAL, 20, 30)
assert not try_form_bond(center, same, bonds, draw=0)
assert not try_form_bond(neighbors[0], center, {(1, 0)}, draw=0)
neighbors[0].x = 18
assert not try_form_bond(center, neighbors[0], bonds, draw=0)
neighbors[0].x = 20
for neighbor in neighbors[:3]:
    assert try_form_bond(center, neighbor, bonds, draw=0)
    assert not try_form_bond(neighbor, center, bonds, draw=0)
assert not try_form_bond(neighbors[3], center, bonds, draw=0)
assert bonds == {(0, 1), (0, 2), (0, 3)}
print("Bond eligibility and three-bond limit: Passed")
