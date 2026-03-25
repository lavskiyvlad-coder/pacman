import pygame
from settings import TILE, WIDTH, HEIGHT

class Ghost:
    def __init__(self, x, y, color, gtype):
        self.x = x
        self.y = y
        self.start = pygame.Vector2(x, y)

        self.color = color
        self.type = gtype

        self.dir = pygame.Vector2(1, 0)
        self.speed = 2

        self.mode = "chase"
        self.frightened = False
        self.dead = False

    def opposite(self, d):
        return pygame.Vector2(-d.x, -d.y)

    def get_tile(self):
        return int(self.x // TILE), int(self.y // TILE)

    def target(self, player, blinky):
        if self.frightened:
            return None

        if self.dead:
            return pygame.Vector2(280, 300)

        if self.mode == "scatter":
            return {
                "blinky": pygame.Vector2(WIDTH, 0),
                "pinky": pygame.Vector2(0, 0),
                "inky": pygame.Vector2(WIDTH, HEIGHT),
                "clyde": pygame.Vector2(0, HEIGHT),
            }[self.type]

        px, py = player.x, player.y
        dx, dy = player.dir.x, player.dir.y

        if self.type == "blinky":
            return pygame.Vector2(px, py)

        if self.type == "pinky":
            return pygame.Vector2(px + dx*80 - 20, py + dy*80)

        if self.type == "inky":
            vec = pygame.Vector2(px + dx*40, py + dy*40)
            return vec * 2 - pygame.Vector2(blinky.x, blinky.y)

        if self.type == "clyde":
            dist = pygame.Vector2(px-self.x, py-self.y).length()
            if dist < 100:
                return pygame.Vector2(0, HEIGHT)
            return pygame.Vector2(px, py)

    def move(self, game_map, player, blinky):
        directions = [
            pygame.Vector2(1,0),
            pygame.Vector2(-1,0),
            pygame.Vector2(0,1),
            pygame.Vector2(0,-1),
        ]

        target = self.target(player, blinky)

        best = None
        min_dist = float("inf")

        for d in directions:
            if d == self.opposite(self.dir):
                continue

            nx = self.x + d.x * self.speed
            ny = self.y + d.y * self.speed

            if self.wall(nx, ny, game_map):
                continue

            dist = 0 if self.frightened else (
                (target.x-nx)**2 + (target.y-ny)**2 if target else 0
            )

            if dist < min_dist:
                min_dist = dist
                best = d

        if best:
            self.dir = best

        self.x += self.dir.x * self.speed
        self.y += self.dir.y * self.speed

        if self.x < 0: self.x = WIDTH
        if self.x > WIDTH: self.x = 0

    def wall(self, x, y, game_map):
        gx = int(x // TILE)
        gy = int(y // TILE)

        if gy < 0 or gy >= len(game_map):
            return True
        if gx < 0 or gx >= len(game_map[0]):
            return True

        return game_map[gy][gx] == "#"

    def draw(self, screen):
        if self.dead:
            color = (200,200,200)
        elif self.frightened:
            color = (0,0,255)
        else:
            color = self.color

        pygame.draw.circle(screen, color, (int(self.x), int(self.y)), TILE//2-2)

    def reset(self):
        self.x, self.y = self.start.x, self.start.y
        self.dead = False
        self.frightened = False