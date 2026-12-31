
from unittest.mock import Mock
from simulation import initializing_particles, break_bonds

particles = initializing_particles(50, 1, 1, 0, 0)
a, b = particles

a.x, a.y = 20, 20
b.x, b.y = 30.5, 20

bonds = {(0, 1)}
events = []

rng = Mock()
rng.random.return_value = 0.00001

break_bonds(bonds, rng, particles, events, 1)

assert bonds == set()
assert len(events) == 1
assert events[0]["event"] == "bond_broken"
assert rng.random.call_count == 1

print(events[0])
print("Breakage logging: Passed")
