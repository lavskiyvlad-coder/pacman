import pygame
import math
from settings import TILE, YELLOW, BLACK, WIDTH

class Player:
    def __init__(self, x, y):
        self.start_x = x
        self.start_y = y

        self.x = x
        self.y = y

        self.dir = pygame.Vector2(1, 0)
        self.speed = 2
        self.radius = TILE // 2 - 2

        self.powered = False
        self.power_timer = 0

        self.score = 0
        self.lives = 3

        self.anim_timer = 0
        self.mouth_angle = 0

    def move(self, game_map):
        nx = self.x + self.dir.x * self.speed
        ny = self.y + self.dir.y * self.speed

        if not self.wall(nx, ny, game_map):
            self.x, self.y = nx, ny

        # тунелі
        if self.x < 0:
            self.x = WIDTH
        elif self.x > WIDTH:
            self.x = 0

    def wall(self, x, y, game_map):
        gx = int(x // TILE)
        gy = int(y // TILE)

        if gy < 0 or gy >= len(game_map):
            return True
        if gx < 0 or gx >= len(game_map[0]):
            return True

        return game_map[gy][gx] == "#"

    def update(self):
        if self.powered:
            self.power_timer -= 1
            if self.power_timer <= 0:
                self.powered = False

        # плавна анімація рота
        self.anim_timer += 1
        self.mouth_angle = abs(math.sin(self.anim_timer * 0.2)) * 0.5

    def draw(self, screen):
        angle = math.atan2(self.dir.y, self.dir.x)

        start_angle = angle + self.mouth_angle
        end_angle = angle - self.mouth_angle

        rect = pygame.Rect(
            self.x - self.radius,
            self.y - self.radius,
            self.radius * 2,
            self.radius * 2
        )

        pygame.draw.arc(screen, YELLOW, rect, start_angle, end_angle, self.radius)
        pygame.draw.circle(screen, YELLOW, (int(self.x), int(self.y)), self.radius, 2)

    def reset_position(self):
        self.x = self.start_x
        self.y = self.start_y
        self.dir = pygame.Vector2(1, 0)