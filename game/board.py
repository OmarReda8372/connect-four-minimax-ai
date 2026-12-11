from config import ROWS, COLS

def create_board():
    return [[0] * COLS for _ in range(ROWS)]

def _build_windows():
    wins = []
    for r in range(ROWS):
        for c in range(COLS):
            for dr, dc in ((0, 1), (1, 0), (1, 1), (1, -1)):
                er, ec = r + 3 * dr, c + 3 * dc
                if 0 <= er < ROWS and 0 <= ec < COLS:
                    wins.append([(r + i * dr, c + i * dc) for i in range(4)])
    return wins

WINDOWS = _build_windows()  # 69 خط، بيتولدوا مرة واحدة بس

def is_valid(b, col):
    return 0 <= col < COLS and b[0][col] == 0

def valid_moves(b):
    # الوسط الأول (move ordering)
    cols = sorted(range(COLS), key=lambda c: abs(c - COLS // 2))
    return [c for c in cols if b[0][c] == 0]

def drop_disc(b, col, player):
    for r in range(ROWS - 1, -1, -1):
        if b[r][col] == 0:
            b[r][col] = player
            return r
    return -1

def undo_disc(b, col):
    for r in range(ROWS):
        if b[r][col] != 0:
            b[r][col] = 0
            return

def wins_from(b, row, col, player):
    for dr, dc in ((0, 1), (1, 0), (1, 1), (1, -1)):
        n = 1
        for s in (1, -1):
            r, c = row + dr * s, col + dc * s
            while 0 <= r < ROWS and 0 <= c < COLS and b[r][c] == player:
                n += 1
                r += dr * s
                c += dc * s
        if n >= 4:
            return True
    return False

def is_full(b):
    return all(b[0][c] != 0 for c in range(COLS))