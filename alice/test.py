
from unittest.mock import Mock
from simulation import initializing_particles, break_bonds, distance
from particles import Particle, ParticleState, ParticleType
from simulation import get_phase
from simulation import can_form_temporary_bond

import random
from simulation import form_temporary_bonds

a = Particle(0, ParticleType.A, ParticleState.NORMAL, 20, 20)
b = Particle(1, ParticleType.B, ParticleState.NORMAL, 30.5, 20)
c = Particle(2, ParticleType.A, ParticleState.NORMAL, 20, 31.5)
d = Particle(3, ParticleType.B, ParticleState.NORMAL, 30.5, 31.5)

particles = [a, b, c, d]
bonds = {(0, 1)}

for phase in ["capture", "release"]:
    temporary_bonds = set()
    rng = random.Random(50)

    for _ in range(100):
        form_temporary_bonds(
            particles, bonds, temporary_bonds,
            set(), phase, rng
        )

    print(phase, sorted(temporary_bonds))