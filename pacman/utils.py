import pygame
from settings import TILE, BLUE, WHITE

def draw_map(screen, game_map):
    for y, row in enumerate(game_map):
        for x, char in enumerate(row):
            if char == "#":
                pygame.draw.rect(screen, BLUE, (x*TILE, y*TILE, TILE, TILE))
            elif char == ".":
                pygame.draw.circle(screen, WHITE, (x*TILE+10, y*TILE+10), 3)
            elif char == "o":
                pygame.draw.circle(screen, WHITE, (x*TILE+10, y*TILE+10), 6)