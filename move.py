# move.py
class Move:
    def __init__(self, r1, c1, r2, c2):
        self.r1 = r1
        self.c1 = c1
        self.r2 = r2
        self.c2 = c2
        self.moved_piece = None
        self.captured_piece = None
    
    def __repr__(self):
        return f"Move(({self.r1},{self.c1}) -> ({self.r2},{self.c2}))"
