import math
from game import board as B
from ai.evaluation import evaluate

WIN = 1_000_000

def find_winning_move(b, player):
    for col in B.valid_moves(b):
        row = B.drop_disc(b, col, player)
        won = B.wins_from(b, row, col, player)
        B.undo_disc(b, col)
        if won:
            return col
    return None

def minimax(b, depth, alpha, beta, maximizing, me):
    moves = B.valid_moves(b)
    if not moves:
        return 0, None
    if depth == 0:
        return evaluate(b, me), None

    player = me if maximizing else 3 - me
    best_col = moves[0]
    best = -math.inf if maximizing else math.inf

    for col in moves:
        row = B.drop_disc(b, col, player)
        if B.wins_from(b, row, col, player):
            val = (WIN + depth) if maximizing else -(WIN + depth)
        else:
            val, _ = minimax(b, depth - 1, alpha, beta, not maximizing, me)
        B.undo_disc(b, col)

        if maximizing:
            if val > best:
                best, best_col = val, col
            alpha = max(alpha, best)
        else:
            if val < best:
                best, best_col = val, col
            beta = min(beta, best)
        if alpha >= beta:
            break  # alpha-beta pruning
    return best, best_col