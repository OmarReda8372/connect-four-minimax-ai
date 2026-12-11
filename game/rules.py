from game import board as B

class Game:
    def __init__(self):
        self.reset()

    def reset(self):
        self.board = B.create_board()
        self.turn = 1
        self.winner = 0
        self.over = False
        self.moves = 0
        self.last = None
        self.last_player = 0

    def play(self, col):
        if self.over or not B.is_valid(self.board, col):
            return False
        player = self.turn
        row = B.drop_disc(self.board, col, player)
        self.last = (row, col)
        self.last_player = player
        self.moves += 1
        if B.wins_from(self.board, row, col, player):
            self.winner = player
            self.over = True
        elif B.is_full(self.board):
            self.over = True
        else:
            self.turn = 3 - player
        return True