# handles piece creation/logic
class Piece:
    def __init__(self, colour):
        self.colour = colour
        self.has_moved = False
    
    def get_colour(self):
        return self.colour
    
    def get_type(self):
        return self.type
    
    # overridden by subclasses
    def get_legal_moves(self, board, row, col):
        return []

# subclasses for each piece type
class Pawn(Piece):
    def __init__(self, colour):
        super().__init__(colour)
        self.type = "pawn"
    
    def get_legal_moves(self, board, r, c):
        moves = []

        if self.colour == "w":
            direction = -1
            start_row = 6
        else:
            direction = 1
            start_row = 1
        
        # one square forward move
        front_r = r + direction
        front_c = c

        if (0 <= front_r < 8 and 0 <= front_c < 8) and (board.get_piece(front_r, front_c) is None):
            moves.append((front_r, front_c))
        
            # two square move from starting move
            if r == start_row:
                two_r = r + 2 * direction
                mid_r = r + direction   # the square in between

                if (0 <= two_r < 8 and 
                    board.get_piece(mid_r, c) is None and
                    board.get_piece(two_r, c) is None):
                    moves.append((two_r, c))
            
        capture_offsets = [(direction, 1), (direction, -1)]

        for dr, dc in capture_offsets:
            new_r = r + dr
            new_c = c + dc

            if (0 <= new_r < 8 and 0 <= new_c < 8):
                piece_there = board.get_piece(new_r, new_c)
                
                if (piece_there is not None) and (piece_there.colour != self.colour):
                    moves.append((new_r, new_c))
        
        return moves

class Rook(Piece):
    def __init__(self, colour):
        super().__init__(colour)
        self.type = "rook"
    
    def get_legal_moves(self, board, r, c):
        moves = []
        directions= [
            (1,0), # up
            (-1,0), # down
            (0,1), # right
            (0,-1) # left
        ]

        for dr, dc in directions:
            step = 1

            while True:
                new_r = r + dr * step
                new_c = c + dc * step

                # stop if we go off the board
                if not (0 <= new_r < 8 and 0 <= new_c < 8):
                    break

                piece_there = board.get_piece(new_r, new_c)

                if piece_there is None:
                    # empty square -> we can move there
                    moves.append((new_r, new_c))
                elif piece_there.colour != self.colour:
                    moves.append((new_r, new_c))
                    break
                else:
                    # friendly piece -> block move
                    break
                step += 1
        return moves


class Knight(Piece):
    def __init__(self, colour):
        super().__init__(colour)
        self.type = "knight"
    
    def get_legal_moves(self, board, r, c):
        moves = []

        offsets = [
            (2, 1), (2, -1),
            (-2, 1), (-2, -1),
            (1, 2), (1, -2),
            (-1, 2), (-1, -2)
        ]

        for dr, dc in offsets:
            new_r = r + dr
            new_c = c + dc

            # stop if we go off the board
            if not (0 <= new_r < 8 and 0 <= new_c < 8):
                continue

            piece_there = board.get_piece(new_r, new_c)

            if piece_there is None:
                    # empty square -> we can move there
                    moves.append((new_r, new_c))
            elif piece_there.colour != self.colour:
                moves.append((new_r, new_c))
                continue
            else:
                # friendly piece -> block move
                continue
    
        return moves

class Bishop(Piece):
    def __init__(self, colour):
        super().__init__(colour)
        self.type = "bishop"
    
    def get_legal_moves(self, board, r, c):
        moves = []

        directions = [
            (1, 1), # down + right
            (1, -1), # down + left
            (-1, 1), # up + right
            (-1, -1) # up + left
        ]

        for dr, dc in directions:
            step = 1

            while True:
                new_r = r + dr * step
                new_c = c + dc * step

                # stop if we go off the board
                if not (0 <= new_r < 8 and 0 <= new_c < 8):
                    break

                piece_there = board.get_piece(new_r, new_c)

                if piece_there is None:
                    # empty square -> we can move there
                    moves.append((new_r, new_c))
                elif piece_there.colour != self.colour:
                    moves.append((new_r, new_c))
                    break
                else:
                    # friendly piece -> block move
                    break
                step += 1
        return moves

class Queen(Piece):
    def __init__(self, colour):
        super().__init__(colour)
        self.type = "queen"
    
    def get_legal_moves(self, board, r, c):
        moves = []

        directions = [
            (1,0), (-1,0), (0,1), (0,-1), # rook directions
            (1,1), (-1,1), (1,-1), (-1,-1) # bishop directions
        ]

        for dr, dc in directions:
            step = 1

            while True:
                new_r = r + dr * step
                new_c = c + dc * step

                # stop if we go off the board
                if not (0 <= new_r < 8 and 0 <= new_c < 8):
                    break

                piece_there = board.get_piece(new_r, new_c)

                if piece_there is None:
                    # empty square -> we can move there
                    moves.append((new_r, new_c))
                elif piece_there.colour != self.colour:
                    moves.append((new_r, new_c))
                    break
                else:
                    # friendly piece -> block move
                    break
                step += 1
        return moves

class King(Piece):
    def __init__(self, colour):
        super().__init__(colour)
        self.type = "king"
    
    def get_legal_moves(self, board, r, c):
        moves = []

        directions = [
            (1, 0), (-1, 0), (0, 1), (0, -1),
            (1, 1), (1, -1), (-1, 1), (-1, -1)
        ]

        for dr, dc in directions:
            new_r = r + dr
            new_c = c + dc

            # stop if we go off the board
            if not (0 <= new_r < 8 and 0 <= new_c < 8):
                continue

            piece_there = board.get_piece(new_r, new_c)

            if piece_there is None:
                # empty square -> we can move there
                moves.append((new_r, new_c))
            elif piece_there.colour != self.colour:
                moves.append((new_r, new_c))
                continue
            else:
                # friendly piece -> block move
                continue
        return moves



    
