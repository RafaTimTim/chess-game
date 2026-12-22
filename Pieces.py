from Rules import verifiy_legal_moves

class Piece:
    def __init__(self, color, type):
        self.color = color # White/Black
        self.type = type  # Pawn/Bishop/Knight/Rook/Queen/King
        self.moved = False # Moved or not (for pawns, rooks, kings)
        if self.type == "p":
            self.can_en_passant = False
            self.en_passant_direction = ()

    def get_directions_moves(self, board, pos, directions):
        moves = []

        for dx, dy in directions:
            for distance in range(1, 8):
                pos_x =  pos[0] + distance * dx
                pos_y = pos[1] + distance * dy
                if (0 <= pos_x <= 7 and 0 <= pos_y <= 7):
                    piece = board.grid[pos_y][pos_x]
                    if (piece == None):
                        moves.append((pos_x, pos_y))
                    else:
                        if (piece.color != self.color):
                            moves.append((pos_x, pos_y))
                        break
        return moves

class Pawn(Piece):
    def get_possible_moves(self, board, pos):
        moves = []
        capture_directions = [
            (1, 1), (-1, 1)
        ]
        max_distance = 2 if self.moved == False else 1

        for distance in range(1, max_distance + 1):
            if (self.color == "white"):
                distance *= -1

            piece = board.grid[pos[1] + distance][pos[0]]

            if (piece == None):
                moves.append((pos[0], pos[1] + distance))
            else:
                break

        for capture_x, capture_y in capture_directions:
            if (self.color == "white"):
                capture_y *= -1
            if (0 <= pos[0] + capture_x <= 7):
                piece = board.grid[pos[1] + capture_y][pos[0] + capture_x]
                if (piece != None and piece.color != self.color):
                    moves.append((pos[0] + capture_x, pos[1] + capture_y))

        if (self.en_passant_direction != ()):
            moves.append(self.en_passant_direction)
        
        return moves

class Knight(Piece):
    def get_possible_moves(self, board, pos):
        moves = []
        directions = [
            (2,1), (2,-1),
            (-2, 1), (-2, -1),
            (1, 2), (1, -2),
            (-1, 2), (-1, -2)
        ]
        for d in directions:
            if (0 <= pos[0] + d[0] <= 7 and 0 <= pos[1] + d[1] <= 7):
                x, y = d
                piece_in_square = board.grid[pos[1] + y][pos[0] + x]
                if (piece_in_square == None or piece_in_square.color != self.color):
                    moves.append((pos[0] + x, pos[1] + y))
        return moves

class Bishop(Piece):
    def get_possible_moves(self, board, pos): 
        directions = [
        (1, 1), (1, -1),
        (-1, 1), (-1, -1)
        ]

        return self.get_directions_moves(board, pos, directions)

class Rook(Piece):
    def get_possible_moves(self, board, pos):
        directions = [
        (0, 1), (0, -1),
        (1, 0), (-1, 0)
        ]

        return self.get_directions_moves(board, pos, directions)

        """
        moves = []

        for down_offset in range(-1, -8, -1):
            if (0 <= pos[1] + down_offset <= 7):
                piece = board.grid[pos[1] + down_offset][pos[0]]
                if (piece != None):
                    if (piece.color != self.color):
                        moves.append((pos[0], pos[1] + down_offset))
                    break
                else:
                    moves.append((pos[0], pos[1] + down_offset))
        for up_offset in range(1, 8):
            if (0 <= pos[1] + up_offset <= 7):
                piece = board.grid[pos[1] + up_offset][pos[0]]
                if (piece != None):
                    if (piece.color != self.color):
                        moves.append((pos[0], pos[1] + up_offset))
                    break
                else:
                    moves.append((pos[0], pos[1] + up_offset))
        for left_offset in range(-1, -8, -1):
            if (0 <= pos[0] + left_offset <= 7):
                piece = board.grid[pos[1]][pos[0] + left_offset]
                if (piece != None):
                    if (piece.color != self.color):
                        moves.append((pos[0] + left_offset, pos[1]))
                    break
                else:
                    moves.append((pos[0] + left_offset, pos[1]))
        for right_offset in range(1, 8):
            if (0 <= pos[0] + right_offset <= 7):
                piece = board.grid[pos[0]][pos[1] + right_offset]
                if (piece != None):
                    if (piece.color != self.color):
                        moves.append((pos[0] + right_offset, pos[1]))
                    break
                else:
                    moves.append((pos[0] + left_offset, pos[1]))
        return moves    
        """

class Queen(Piece):
    def get_possible_moves(self, board, pos):
        directions = [
        (1, 1), (1, -1),
        (-1, 1), (-1, -1),
        (0, 1), (0, -1),
        (1, 0), (-1, 0)
        ]

        return self.get_directions_moves(board, pos, directions)

class King(Piece):
    def get_possible_moves(self, board, pos):
        moves = []
        for x in range (-1, 2):
            for y in range (-1, 2):
                if x != y or x != 0:
                    if (0 <= pos[1] + y <= 7 and 0 <= pos[0] + x <= 7):
                        piece_in_square = board.grid[pos[1] + y][pos[0] + x]
                        if (piece_in_square == None or 
                         piece_in_square.color != self.color):
                            moves.append((pos[0] + x, pos[1] + y))

        directions = [(1, 0), (-1, 0)]
        if self.moved == False:
            for d in directions:
                legal_castle = False
                for distance in range(1, 5):
                    offset = pos[0] + distance * d[0]
                    if (0 <= offset <= 7):
                        piece_in_square = board.grid[pos[1]][offset]
                        if piece_in_square != None:
                            p_type = piece_in_square.type
                            if p_type == "r":
                                if piece_in_square.moved == False:
                                    legal_castle = True
                            break
                if legal_castle == True:
                    if d[0] > 0:
                        is_legal_move = verifiy_legal_moves(board, pos, [(pos[0] + 1, pos[1])])
                        if (is_legal_move != []): 
                            moves.append((pos[0] + 2, pos[1]))
                    else:
                        is_legal_move = verifiy_legal_moves(board, pos, [(pos[0] - 1, pos[1])])
                        if (is_legal_move != []): 
                            moves.append((pos[0] - 2, pos[1]))

        return moves