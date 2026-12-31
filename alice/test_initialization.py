from simulation import initializing_particles
from particles import distance
from itertools import combinations
from collections import Counter

particles = initializing_particles(50, 3, 3, 3, 3)

assert len(particles) == 12

assert all(
    5 <= p.x <= 55 and 5 <= p.y <= 55
    for p in particles
)

assert all(
    distance(a, b) >= 10
    for a, b in combinations(particles, 2)
)

print("Particle count:", len(particles))
print("Type counts:", Counter(p.kind.value for p in particles))
print("Boundaries: Passed")
print("Overlaps: Passed")

try:
    initializing_particles(50, 1, 1, 0, 0, 10, 10, 5)
except RuntimeError as e:
    print(e)
else:
    raise AssertionError("Impossible placement was accepted")
