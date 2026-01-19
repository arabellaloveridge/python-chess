# handles board creation
from pieces import Pawn, Rook, Knight, Bishop, Queen, King

class Board:
    def __init__(self):
        # 8x8 board filled with None
        self.grid = [[None for _ in range(8)] for _ in range(8)]

    def create_starting_position(self):
        # Pawns
        for c in range(8):
            self.grid[1][c] = Pawn("b")
            self.grid[6][c] = Pawn("w")

        # Rooks
        self.grid[0][0] = Rook("b")
        self.grid[0][7] = Rook("b")
        self.grid[7][0] = Rook("w")
        self.grid[7][7] = Rook("w")

        # Knights
        self.grid[0][1] = Knight("b")
        self.grid[0][6] = Knight("b")
        self.grid[7][1] = Knight("w")
        self.grid[7][6] = Knight("w")

        # Bishops
        self.grid[0][2] = Bishop("b")
        self.grid[0][5] = Bishop("b")
        self.grid[7][2] = Bishop("w")
        self.grid[7][5] = Bishop("w")

        #Queens
        self.grid[0][3] = Queen("b")
        self.grid[7][3] = Queen("w")

        #Kings
        self.grid[0][4] = King("b")
        self.grid[7][4] = King("w")
    
    def get_piece(self, r, c):
        if 0 <= r < 8 and 0 <= c < 8: # if piece is on board
            return self.grid[r][c] # return location

    def set_piece(self, r, c, piece):
        if 0 <= r < 8 and 0 <= c < 8: # if piece on board...
            self.grid[r][c] = piece # set piece in location
    
    def remove_piece(self, r, c):
        piece = self.grid[r][c] # locate piece
        self.grid[r][c] = None # remove
        return piece # return empty space
    
    def move_piece(self, r1, c1, r2, c2):
        piece = self.get_piece(r1, c1) # find piece in original square
        self.set_piece(r2, c2, piece) # move piece to new square
        self.set_piece(r1, c1, None) # remove data from prev square
        if piece:
            piece.has_moved = True
        return piece


