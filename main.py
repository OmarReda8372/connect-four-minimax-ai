import sys
import pygame
from config import *
from game.rules import Game
from game import render
from ai.interface import choose_move

MODES = ["ai", "pvp", "spectator"]
MODE_NAMES = {"ai": "Human vs AI", "pvp": "Human vs Human", "spectator": "AI vs AI"}

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Connect Four - Minimax")
    clock = pygame.time.Clock()
    render.init()

    game = Game()
    S = {"mode": "ai", "level": 3, "human": 1, "anim": None, "t": 0}

    def restart():
        game.reset()
        S["anim"] = None
        S["t"] = pygame.time.get_ticks()

    def is_ai_turn():
        if game.over:
            return False
        if S["mode"] == "spectator":
            return True
        if S["mode"] == "ai":
            return game.turn != S["human"]
        return False

    def do_move(col):
        if game.play(col):
            row, c = game.last
            S["anim"] = {"row": row, "col": c, "player": game.last_player,
                         "y": TOP - 40, "v": 0}

    def message(thinking=False):
        if game.over:
            if game.winner == 0:
                return "Draw!"
            if S["mode"] == "ai":
                return "You win!" if game.winner == S["human"] else "AI wins!"
            return f"Player {game.winner} wins!"
        if thinking:
            return "AI thinking..."
        if S["mode"] == "ai":
            return "Your turn" if game.turn == S["human"] else "AI turn"
        return f"Player {game.turn} turn"

    def info():
        lv = "random" if S["level"] == 1 else str(S["level"])
        return f"{MODE_NAMES[S['mode']]} | Level {lv} | Moves {game.moves}"

    while True:
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if e.type == pygame.KEYDOWN:
                if e.key == pygame.K_r:
                    restart()
                elif e.key in (pygame.K_1, pygame.K_2, pygame.K_3, pygame.K_4):
                    S["level"] = e.key - pygame.K_0
                elif e.key == pygame.K_s:
                    S["human"] = 3 - S["human"]
                    restart()
                elif e.key == pygame.K_m:
                    S["mode"] = MODES[(MODES.index(S["mode"]) + 1) % len(MODES)]
                    restart()
            if (e.type == pygame.MOUSEBUTTONDOWN and e.button == 1
                    and S["anim"] is None and not game.over and not is_ai_turn()):
                col = e.pos[0] // CELL
                if 0 <= col < COLS:
                    do_move(col)

        now = pygame.time.get_ticks()
        if S["anim"] is None and is_ai_turn() and now - S["t"] > AI_DELAY_MS:
            render.draw(screen, game, None, message(True), info(), None)
            pygame.display.flip()
            do_move(choose_move(game, S["level"]))

        a = S["anim"]
        if a:
            a["v"] += GRAVITY
            a["y"] += a["v"]
            target = TOP + a["row"] * CELL + CELL // 2
            if a["y"] >= target:
                S["anim"] = None
                S["t"] = pygame.time.get_ticks()

        hover = None
        if not is_ai_turn() and not game.over:
            hover = max(0, min(COLS - 1, pygame.mouse.get_pos()[0] // CELL))
        render.draw(screen, game, hover, message(), info(), S["anim"])
        pygame.display.flip()
        clock.tick(FPS)

if __name__ == "__main__":
    main()