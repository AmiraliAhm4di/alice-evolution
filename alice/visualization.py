import pygame

from particles import ParticleType
from simulation import (
    WORLD_HEIGHT, WORLD_WIDTH, PARTICLE_RADIUS, EXPERIMENT_STEPS,
    experiment, save_experiment, seed as DEFAULT_SEED
)

SCALE = 10


def draw_frame(screen, particles, bonds, temporary_bonds=()):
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
        pygame.draw.circle(
            screen,
            color,
            (int(p.x * SCALE), int(p.y * SCALE)),
            PARTICLE_RADIUS * SCALE
        )

    by_id = {p.id: p for p in particles}

    for a_id, b_id in sorted(bonds):
        a = by_id[a_id]
        b = by_id[b_id]

        pygame.draw.line(
            screen,
            (220, 220, 220),
            (int(a.x * SCALE), int(a.y * SCALE)),
            (int(b.x * SCALE), int(b.y * SCALE)),
            3
        )

    for a_id, b_id in sorted(temporary_bonds):
        a = by_id[a_id]
        b = by_id[b_id]
        start = pygame.Vector2(a.x, a.y) * SCALE
        end = pygame.Vector2(b.x, b.y) * SCALE

        for i in range(0, 20, 2):
            pygame.draw.line(
                screen,
                (95, 225, 240),
                start.lerp(end, i / 20),
                start.lerp(end, (i + 1) / 20),
                3
            )

    pygame.display.flip()


def run(seed=DEFAULT_SEED, steps=EXPERIMENT_STEPS):
    pygame.init()
    try:
        screen = pygame.display.set_mode((WORLD_WIDTH * SCALE, WORLD_HEIGHT * SCALE))
        pygame.display.set_caption("Alice 0.1.0")
        clock = pygame.time.Clock()

        def show_frame(particles, bonds, temporary_bonds):
            draw_frame(screen, particles, bonds, temporary_bonds)
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return False
            clock.tick(60)
            return True

        result = experiment(seed, steps, on_frame=show_frame, show_temporary=True)
        save_experiment(result)
        return result
    finally:
        pygame.quit()


if __name__ == "__main__":
    run()
