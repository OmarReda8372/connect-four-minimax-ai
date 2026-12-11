import pygame
from config import *
from game import board as B

_fonts = {}
COLORS = {1: P1, 2: P2}

def init():
    _fonts["big"] = pygame.font.SysFont("arial", 32, bold=True)
    _fonts["small"] = pygame.font.SysFont("arial", 18)

def cell_center(r, c):
    return c * CELL + CELL // 2, TOP + r * CELL + CELL // 2

def winning_cells(game):
    if not game.winner:
        return []
    for w in B.WINDOWS:
        if all(game.board[r][c] == game.winner for r, c in w):
            return w
    return []

def draw(screen, game, hover, message, info, anim=None):
    screen.fill(BG)

    t = _fonts["big"].render(message, True, TEXT)
    screen.blit(t, (WIDTH // 2 - t.get_width() // 2, 10))
    i = _fonts["small"].render(info, True, TEXT)
    screen.blit(i, (WIDTH // 2 - i.get_width() // 2, 55))

    if hover is not None and not game.over:
        pygame.draw.circle(screen, COLORS[game.turn],
                           (hover * CELL + CELL // 2, TOP - 45), 38)

    pygame.draw.rect(screen, BOARD, (0, TOP, WIDTH, ROWS * CELL))
    for r in range(ROWS):
        for c in range(COLS):
            v = game.board[r][c]
            if anim and (r, c) == (anim["row"], anim["col"]):
                v = 0
            x, y = cell_center(r, c)
            pygame.draw.circle(screen, EMPTY if v == 0 else COLORS[v], (x, y), 40)

    if anim:
        x = anim["col"] * CELL + CELL // 2
        pygame.draw.circle(screen, COLORS[anim["player"]], (x, int(anim["y"])), 40)
    else:
        for r, c in winning_cells(game):
            x, y = cell_center(r, c)
            pygame.draw.circle(screen, WIN, (x, y), 40, 5)

    hints = "R restart | 1-4 level | S swap side | M mode"
    h = _fonts["small"].render(hints, True, TEXT)
    screen.blit(h, (WIDTH // 2 - h.get_width() // 2, TOP + ROWS * CELL + 4))