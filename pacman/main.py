import pygame
from settings import *
from maze import maze
from entities import Player, Ghost

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

player = Player(1, 1)

ghosts = [
    Ghost(10,10,(255,0,0)),
    Ghost(10,9,(255,100,255)),
    Ghost(9,10,(0,255,255)),
    Ghost(11,10,(255,150,0))
]

score = 0
power_timer = 0
frame = 0

def draw_maze():
    for y, row in enumerate(maze):
        for x, cell in enumerate(row):
            if cell == "1":
                pygame.draw.rect(screen, (0,0,255), (x*TILE,y*TILE,TILE,TILE))
            elif cell == "0":
                pygame.draw.circle(screen, (255,255,255),
                                   (x*TILE+TILE//2, y*TILE+TILE//2), 3)
            elif cell == "2":
                pygame.draw.circle(screen, (255,255,255),
                                   (x*TILE+TILE//2, y*TILE+TILE//2), 6)

def eat():
    global score, power_timer
    row = maze[player.y]

    if row[player.x] == "0":
        maze[player.y] = row[:player.x] + " " + row[player.x+1:]
        score += 10

    elif row[player.x] == "2":
        maze[player.y] = row[:player.x] + " " + row[player.x+1:]
        score += 50
        power_timer = POWER_TIME
        for g in ghosts:
            g.frightened = True

running = True
while running:
    screen.fill((0,0,0))
    frame += 1

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT: player.set_dir(-1,0)
            if event.key == pygame.K_RIGHT: player.set_dir(1,0)
            if event.key == pygame.K_UP: player.set_dir(0,-1)
            if event.key == pygame.K_DOWN: player.set_dir(0,1)

    player.move(maze)
    eat()

    # режим страха
    if power_timer > 0:
        power_timer -= 1
    else:
        for g in ghosts:
            g.frightened = False

    for g in ghosts:
        g.move(maze, player, power_timer > 0)

    draw_maze()
    player.draw(screen, TILE, frame)

    for g in ghosts:
        g.draw(screen, TILE)

        if g.x == player.x and g.y == player.y:
            if g.frightened:
                score += 200
                g.x, g.y = 10,10
            else:
                print("GAME OVER")
                running = False

    pygame.display.update()
    clock.tick(FPS)

pygame.quit()