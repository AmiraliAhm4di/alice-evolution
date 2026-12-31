from enum import Enum
import math
import random

class ParticleType(Enum):
    A = "A"
    B = "B"
    C = "C"
    D = "D"

class ParticleState(Enum):
    NORMAL = "normal"
    EXCITED = "excited"

class Particle:
    def __init__(self, id, kind, state, x, y):
        if not isinstance(kind, ParticleType):
            raise TypeError("invalid type")

        if not isinstance(state, ParticleState):
            raise TypeError("invalid state")

        self.id = id
        self.kind = kind
        self.state = state

        self.x = x
        self.y = y

    def move(self, dx, dy):
        self.x += dx
        self.y += dy

    def brownian_move(self, dt, diffusion=20.0, rng=random):
        displacement = math.sqrt(2 * diffusion * dt)
        self.move(
            rng.gauss(0, displacement),
            rng.gauss(0, displacement)
        )


    def boundaries(self, width, height, radius):
        self.x = max(radius, min(self.x, width - radius))
        self.y = max(radius, min(self.y, height - radius))

def distance(p1, p2):
    return math.hypot(p2.x - p1.x, p2.y - p1.y)

def overlap(p1, p2, radius):
    if distance(p1, p2) < (radius * 2):
        return True
    else:
        return False

def correcting(p1, p2, radius, rng=random):
    dx = p2.x - p1.x
    dy = p2.y - p1.y
    d = math.hypot(dx, dy)

    if d >= 2 * radius:
        return

    if d > 0:
        nx = dx / d
        ny = dy / d
    else:
        nx = 1.0 if p1.id < p2.id else -1.0
        ny = 0.0

    correction = (2 * radius - d) / 2

    p1.move(-nx * correction, -ny * correction)
    p2.move(nx * correction, ny * correction)