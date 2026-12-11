import os
import sys
import csv
import random
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from game.rules import Game
from game import board as B
from ai.interface import choose_move

N = 10  # عدد الألعاب لكل مستوى

def play(level, ai_first):
    g = Game()
    ai_p = 1 if ai_first else 2
    while not g.over:
        if g.turn == ai_p:
            col = choose_move(g, level)
        else:
            col = random.choice(B.valid_moves(g.board))
        g.play(col)
    if g.winner == ai_p:
        return "win"
    return "draw" if g.winner == 0 else "loss"

rows = []
for level in (2, 3, 4):
    res = [play(level, i % 2 == 0) for i in range(N)]
    row = [level, res.count("win"), res.count("draw"), res.count("loss"),
           f"{100 * res.count('win') / N:.0f}%"]
    rows.append(row)
    print("Level", level, row[1:])

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "results", "win_rate.csv")
with open(out, "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["level", "wins", "draws", "losses", "win_rate"])
    w.writerows(rows)