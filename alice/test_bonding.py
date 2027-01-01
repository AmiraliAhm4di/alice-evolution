from simulation import can_form_bond, try_form_bond
from particles import Particle, ParticleType, ParticleState

a = Particle(0, ParticleType.A, ParticleState.NORMAL, 20, 20)
b = Particle(1, ParticleType.B, ParticleState.NORMAL, 30.5, 20)
c = Particle(2, ParticleType.C, ParticleState.NORMAL, 20, 30.5)

bonds = set()
assert can_form_bond(a, b, bonds)
assert not try_form_bond(a, b, bonds, 0.5)
assert try_form_bond(a, b, bonds, 0.0001)
assert not try_form_bond(b, a, bonds, 0)
assert not try_form_bond(a, c, bonds, 0)
assert bonds == {(0, 1)}

print("Structural bonding: Passed")