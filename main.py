import pygame
import sys
import random
from astar import astar

pygame.init()

WIDTH = 600
HEIGHT = 600
CELL = 30

GRID_WIDTH = WIDTH // CELL
GRID_HEIGHT = HEIGHT // CELL

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Farm Rescue - Final Stable Version")

clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 24)

time_limit = 30


def manhattan(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def generate_obstacles(farmer, sheep, wolf):
    obstacles = set()

    # Natural obstacle clusters
    for _ in range(18):
        cx = random.randint(2, GRID_WIDTH - 3)
        cy = random.randint(2, GRID_HEIGHT - 3)

        for dx in range(-1, 2):
            for dy in range(-1, 2):
                pos = (cx + dx, cy + dy)
                if 0 <= pos[0] < GRID_WIDTH and 0 <= pos[1] < GRID_HEIGHT:
                    obstacles.add(pos)

    obstacles.discard(farmer)
    obstacles.discard(sheep)
    obstacles.discard(wolf)

    return obstacles


def reset_game():
    while True:  # keep generating until map is solvable

        farmer = (1, 1)

        sheep = (random.randint(3, GRID_WIDTH - 4),
                 random.randint(3, GRID_HEIGHT - 4))

        wolf = (random.randint(3, GRID_WIDTH - 4),
                random.randint(3, GRID_HEIGHT - 4))

        # Ensure wolf not unfairly close
        while (wolf == farmer or
               wolf == sheep or
               manhattan(wolf, sheep) < 10 or
               manhattan(wolf, farmer) < 6):
            wolf = (random.randint(3, GRID_WIDTH - 4),
                    random.randint(3, GRID_HEIGHT - 4))

        obstacles = generate_obstacles(farmer, sheep, wolf)

        # Validate path exists from farmer to sheep
        test_path = astar(farmer, sheep, GRID_WIDTH, GRID_HEIGHT, obstacles)

        if test_path:
            break  # valid map

    score = 100
    rescued = False
    game_over = False

    start_ticks = pygame.time.get_ticks()
    end_ticks = None

    hint_path = []
    show_hint = False

    return farmer, sheep, wolf, obstacles, score, rescued, game_over, start_ticks, end_ticks, hint_path, show_hint


farmer, sheep, wolf, obstacles, score, rescued, game_over, start_ticks, end_ticks, hint_path, show_hint = reset_game()

wolf_move_counter = 0


def get_neighbors(pos):
    x, y = pos
    return [
        (x + 1, y),
        (x - 1, y),
        (x, y + 1),
        (x, y - 1)
    ]


def draw(time_left):
    screen.fill((60, 170, 60))

    # Obstacles
    for obs in obstacles:
        pygame.draw.rect(screen, (110, 70, 30),
                         (obs[0] * CELL, obs[1] * CELL, CELL, CELL))

    # Dynamic Hint Path
    if show_hint:
        for step in hint_path:
            pygame.draw.rect(screen, (0, 0, 255),
                             (step[0] * CELL, step[1] * CELL, CELL, CELL))

    # Sheep
    pygame.draw.rect(screen, (255, 255, 255),
                     (sheep[0] * CELL, sheep[1] * CELL, CELL, CELL))

    # Farmer
    pygame.draw.rect(screen, (255, 255, 0),
                     (farmer[0] * CELL, farmer[1] * CELL, CELL, CELL))

    # Wolf
    pygame.draw.rect(screen, (200, 0, 0),
                     (wolf[0] * CELL, wolf[1] * CELL, CELL, CELL))

    screen.blit(font.render(f"Time Left: {time_left}", True, (0, 0, 0)), (10, 10))
    screen.blit(font.render(f"Score: {score}", True, (0, 0, 0)), (10, 40))
    screen.blit(font.render("Press H for Hint (A*)", True, (0, 0, 0)), (10, 70))
    screen.blit(font.render("Press R to Restart", True, (0, 0, 0)), (10, 100))

    if game_over:
        if rescued:
            message = "You Rescued the Sheep!"
        else:
            message = "Wolf Reached First! You Lost!"

        text_surface = font.render(message, True, (0, 0, 0))
        screen.blit(text_surface, (WIDTH // 2 - 170, HEIGHT // 2))

    pygame.display.update()


while True:

    # Timer
    if game_over and end_ticks:
        seconds_passed = (end_ticks - start_ticks) // 1000
    else:
        seconds_passed = (pygame.time.get_ticks() - start_ticks) // 1000

    time_left = max(0, time_limit - seconds_passed)

    if time_left == 0 and not game_over:
        game_over = True
        end_ticks = pygame.time.get_ticks()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_r:
                farmer, sheep, wolf, obstacles, score, rescued, game_over, start_ticks, end_ticks, hint_path, show_hint = reset_game()
                wolf_move_counter = 0

            if not game_over:

                if event.key == pygame.K_h:
                    show_hint = True
                    score -= 5

                x, y = farmer
                new_pos = farmer

                if event.key == pygame.K_UP:
                    new_pos = (x, y - 1)
                elif event.key == pygame.K_DOWN:
                    new_pos = (x, y + 1)
                elif event.key == pygame.K_LEFT:
                    new_pos = (x - 1, y)
                elif event.key == pygame.K_RIGHT:
                    new_pos = (x + 1, y)

                if (0 <= new_pos[0] < GRID_WIDTH and
                        0 <= new_pos[1] < GRID_HEIGHT and
                        new_pos not in obstacles):
                    farmer = new_pos
                    score -= 1

    # Always recalc hint dynamically
    if show_hint and not game_over:
        hint_path = astar(farmer, sheep, GRID_WIDTH, GRID_HEIGHT, obstacles)

    # Balanced Wolf AI
    if not game_over:
        wolf_move_counter += 1

        if wolf_move_counter % 7 == 0:
            path = astar(wolf, sheep, GRID_WIDTH, GRID_HEIGHT, obstacles)

            if path and random.random() < 0.7:
                wolf = path[0]
            else:
                neighbors = get_neighbors(wolf)
                valid = [n for n in neighbors if 0 <= n[0] < GRID_WIDTH and
                         0 <= n[1] < GRID_HEIGHT and n not in obstacles]
                if valid:
                    wolf = random.choice(valid)

    if farmer == sheep and not game_over:
        rescued = True
        score += 100
        game_over = True
        end_ticks = pygame.time.get_ticks()

    if wolf == sheep and not game_over:
        game_over = True
        end_ticks = pygame.time.get_ticks()

    draw(time_left)
    clock.tick(10)
