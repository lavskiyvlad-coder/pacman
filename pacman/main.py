import pygame
import math
from settings import *
from map import MAP
from player import Player
from ghost import Ghost
from utils import draw_map

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 24)

def new_game():
    game_map = [list(row) for row in MAP]

    player = Player(100, 100)

    ghosts = [
        Ghost(200,200,RED,"blinky"),
        Ghost(240,200,PINK,"pinky"),
        Ghost(280,200,CYAN,"inky"),
        Ghost(320,200,ORANGE,"clyde"),
    ]

    return player, ghosts, game_map

player, ghosts, game_map = new_game()

mode_times = [
    ("scatter", 420),
    ("chase", 1200),
    ("scatter", 420),
    ("chase", 1200),
    ("scatter", 300),
    ("chase", 999999)
]

mode_index = 0
mode_timer = 0

def update_mode():
    global mode_index, mode_timer

    mode_timer += 1
    mode, duration = mode_times[mode_index]

    if mode_timer > duration:
        mode_timer = 0
        mode_index = min(mode_index + 1, len(mode_times)-1)

    return mode_times[mode_index][0]

def eat():
    gx = int(player.x//TILE)
    gy = int(player.y//TILE)

    # 🔥 FIX IndexError
    if gy < 0 or gy >= len(game_map):
        return
    if gx < 0 or gx >= len(game_map[0]):
        return

    if game_map[gy][gx] == ".":
        game_map[gy][gx] = " "
        player.score += 10

    elif game_map[gy][gx] == "o":
        game_map[gy][gx] = " "
        player.score += 50
        player.powered = True
        player.power_timer = 300

def collisions():
    global game_over

    for g in ghosts:
        dist = math.hypot(player.x-g.x, player.y-g.y)

        if dist < TILE//2:
            if player.powered and not g.dead:
                g.dead = True
                player.score += 200
            elif not g.dead:
                player.lives -= 1
                player.reset_position()
                for gh in ghosts:
                    gh.reset()

                if player.lives <= 0:
                    game_over = True

def draw_ui():
    screen.blit(font.render(f"Score: {player.score}", True, WHITE),(WIDTH-150,10))
    screen.blit(font.render(f"Lives: {player.lives}", True, WHITE),(10,10))

def game_over_screen():
    screen.blit(font.render("GAME OVER", True, RED),(200,250))
    screen.blit(font.render("Press R", True, WHITE),(220,300))

game_over = False
running = True

while running:
    screen.fill(BLACK)

    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    if not game_over:
        if keys[pygame.K_LEFT]: player.dir = pygame.Vector2(-1,0)
        if keys[pygame.K_RIGHT]: player.dir = pygame.Vector2(1,0)
        if keys[pygame.K_UP]: player.dir = pygame.Vector2(0,-1)
        if keys[pygame.K_DOWN]: player.dir = pygame.Vector2(0,1)

        player.move(game_map)
        player.update()
        eat()

        mode = update_mode()

        blinky = ghosts[0]
        for g in ghosts:
            g.mode = mode
            g.frightened = player.powered
            g.move(game_map, player, blinky)

        collisions()

    else:
        if keys[pygame.K_r]:
            player, ghosts, game_map = new_game()
            game_over = False

    draw_map(screen, game_map)
    player.draw(screen)

    for g in ghosts:
        g.draw(screen)

    draw_ui()

    if game_over:
        game_over_screen()

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()