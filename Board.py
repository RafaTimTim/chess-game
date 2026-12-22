from Pieces import *

class Board:
    def __init__(self):
        self.grid = [[None for _ in range(8)] for _ in range(8)]
        self.setup()
    
    def setup(self):
        self.grid[6] = [Pawn("white", "p") for _ in range(8)]
        self.grid[1] = [Pawn("black", "p") for _ in range(8)]
        self.grid[7] = [Rook("white", "r"), 
                        Knight("white", "kn"), 
                        Bishop("white", "b"), 
                        Queen("white", "q"), 
                        King("white", "k"), 
                        Bishop("white", "b"), 
                        Knight("white", "kn"), 
                        Rook("white", "r")]
        self.grid[0] = [Rook("black", "r"), 
                        Knight("black", "kn"), 
                        Bishop("black", "b"), 
                        Queen("black", "q"), 
                        King("black", "k"), 
                        Bishop("black", "b"), 
                        Knight("black", "kn"), 
                        Rook("black", "r")]

    def move_piece(self, start, end):
        o_x, o_y = start
        f_x, f_y = end

        piece_in_final_square = self.grid[f_y][f_x]

        self.grid[o_y][o_x], self.grid[f_y][f_x] = None, self.grid[o_y][o_x]

        return (piece_in_final_square != None)