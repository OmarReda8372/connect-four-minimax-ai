import math
import random
from config import LEVEL_DEPTH
from game import board as B
from ai import minimax as M

def choose_move(state, level=3):
    b = [row[:] for row in state.board]
    me = state.turn
    moves = B.valid_moves(b)

    if level <= 1:
        return random.choice(moves)

    # threat check قبل البحث
    col = M.find_winning_move(b, me)
    if col is not None:
        return col
    col = M.find_winning_move(b, 3 - me)
    if col is not None:
        return col

    depth = LEVEL_DEPTH.get(level, 4)
    _, col = M.minimax(b, depth, -math.inf, math.inf, True, me)
    return col