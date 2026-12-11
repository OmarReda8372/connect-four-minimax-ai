from config import ROWS, COLS
from game import board as B

def score_window(cells, me):
    opp = 3 - me
    m = cells.count(me)
    o = cells.count(opp)
    e = cells.count(0)
    s = 0
    if m == 3 and e == 1:
        s += 100
    elif m == 2 and e == 2:
        s += 10
    elif m == 1 and e == 3:
        s += 1
    if o == 3 and e == 1:
        s -= 80
    elif o == 2 and e == 2:
        s -= 8
    return s

def evaluate(b, me):
    s = 3 * sum(1 for r in range(ROWS) if b[r][COLS // 2] == me)  # بونص العمود الأوسط
    for w in B.WINDOWS:
        s += score_window([b[r][c] for r, c in w], me)
    return s