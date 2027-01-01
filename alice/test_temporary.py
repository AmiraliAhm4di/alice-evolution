import random
from particles import Particle, ParticleType, ParticleState
from simulation import (
    can_form_temporary_bond,
    try_form_temporary_bond,
    break_temporary_bonds,
    get_join_probability
)

a = Particle(0, ParticleType.A, ParticleState.NORMAL, 20, 20)
b = Particle(1, ParticleType.B, ParticleState.NORMAL, 30.5, 20)
c = Particle(2, ParticleType.A, ParticleState.NORMAL, 20, 31.5)
d = Particle(3, ParticleType.B, ParticleState.NORMAL, 30.5, 31.5)

bonds = {(0, 1)}
temporary_bonds = set()

assert can_form_temporary_bond(a, c, bonds, temporary_bonds)
assert not can_form_temporary_bond(a, b, bonds, temporary_bonds)
assert try_form_temporary_bond(a, c, bonds, temporary_bonds, 0.01)
assert try_form_temporary_bond(b, d, bonds, temporary_bonds, 0.01)
assert temporary_bonds == {(0, 2), (1, 3)}
assert get_join_probability(c, d, temporary_bonds) == 0.08

rng = random.Random(50)

for _ in range(100):
    break_temporary_bonds(temporary_bonds, "release", rng)

assert not temporary_bonds
assert bonds == {(0, 1)}

print("Temporary bonding: Passed")