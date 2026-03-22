import pygame
import random

def can_move(maze, x, y):
    if y < 0 or y >= len(maze):
        return False
    if x < 0 or x >= len(maze[0]):
        return False
    return maze[y][x] != "1"


class Player:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.dx = 0
        self.dy = 0
        self.next_dx = 0
        self.next_dy = 0

    def set_dir(self, dx, dy):
        self.next_dx = dx
        self.next_dy = dy

    def move(self, maze):
        # сначала пытаемся повернуть
        if can_move(maze, self.x + self.next_dx, self.y + self.next_dy):
            self.dx = self.next_dx
            self.dy = self.next_dy

        # потом двигаемся
        if can_move(maze, self.x + self.dx, self.y + self.dy):
            self.x += self.dx
            self.y += self.dy

        # телепорт X (как в оригинале)
        if self.x < 0:
            self.x = len(maze[0]) - 1
        elif self.x >= len(maze[0]):
            self.x = 0

    def draw(self, screen, TILE, frame):
        radius = TILE//2 - 2
        center = (self.x*TILE + TILE//2, self.y*TILE + TILE//2)

        if frame % 2 == 0:
            pygame.draw.circle(screen, (255,255,0), center, radius)
        else:
            pygame.draw.polygon(screen, (255,255,0), [
                center,
                (center[0]+radius, center[1]-radius),
                (center[0]+radius, center[1]+radius)
            ])


class Ghost:
    def __init__(self, x, y, color):
        self.x = x
        self.y = y
        self.color = color

    def move(self, maze, player, frightened):
        dirs = [(1,0), (-1,0), (0,1), (0,-1)]
        random.shuffle(dirs)

        best = None
        best_dist = -1 if frightened else 9999

        for dx, dy in dirs:
            nx = self.x + dx
            ny = self.y + dy

            if not can_move(maze, nx, ny):
                continue

            dist = abs(player.x - nx) + abs(player.y - ny)

            if frightened:
                if dist > best_dist:
                    best_dist = dist
                    best = (dx, dy)
            else:
                if dist < best_dist:
                    best_dist = dist
                    best = (dx, dy)

        if best:
            self.x += best[0]
            self.y += best[1]

    def draw(self, screen, TILE, frightened):
        color = (0,0,255) if frightened else self.color
        pygame.draw.rect(screen, color,
                         (self.x*TILE, self.y*TILE, TILE, TILE))