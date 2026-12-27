import pygame
import sys 

from simulation import WORLD_HEIGHT, WORLD_WIDTH, particles, PARTICLE_RADIUS, PARTICLE_COUNT, simulation_step
from particles import Particle, ParticleType, ParticleState


pygame.init()

screen = pygame.display.set_mode((WORLD_WIDTH, WORLD_HEIGHT))
screen.fill((113, 121, 126))
pygame.display.set_caption("Alice 0.1.0")

pygame.display.flip()

clock = pygame.time.Clock()

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    simulation_step(particles, WORLD_WIDTH, WORLD_HEIGHT, PARTICLE_RADIUS)
    screen.fill((20, 30, 45))
    for p in particles:
        if p.kind == ParticleType.A:
            color = (190, 35, 65)
        elif p.kind == ParticleType.B:
            color = (45, 90, 210)
        elif p.kind == ParticleType.C:
            color = (20, 155, 105)
        elif p.kind == ParticleType.D:
            color = (235, 175, 35)
        pygame.draw.circle(screen, color, (int(p.x), int(p.y)), PARTICLE_RADIUS)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()

