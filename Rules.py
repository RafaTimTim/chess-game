def findKingCoords(board, color):
    for linha in range(8):
        for coluna in range(8):
            piece_in_square = board.grid[linha][coluna]
            if (piece_in_square != None and piece_in_square.type == "k" 
                and piece_in_square.color == color):
                return (coluna, linha)

def check_castle(board, piece_clicked, cursor_coords):
    piece = board.grid[cursor_coords[1]][cursor_coords[0]]
    if (piece.type == "k"):
        distance = cursor_coords[0] - piece_clicked[0]
        if abs(distance) == 2: # Castled, king moved 2 squares
            corner_rook_x = 0 if distance < 0 else 7
            place_rook_left_or_right = 1 if distance < 0 else -1 # 1 to place rook on the right, -1 to place on the left
            castled_rook = board.grid[cursor_coords[1]][corner_rook_x]
            castled_rook.moved = True
            board.grid[cursor_coords[1]][corner_rook_x] = None
            board.grid[cursor_coords[1]][cursor_coords[0] + place_rook_left_or_right] = castled_rook

def promote_pawn(board, cursor_coords, promotion_coords):
    from Pieces import Queen, Knight, Rook, Bishop
    distance_cursor_promotion = abs(cursor_coords[1] - promotion_coords[1])
    piece_promoted_color = "white" if promotion_coords[1] == 0 else "black"
    if (cursor_coords[0] == promotion_coords[0] and distance_cursor_promotion <= 3):
        promotion_square_chosen = distance_cursor_promotion
        piece_promoted = None
        match promotion_square_chosen:
            case 0:
                piece_promoted = Queen(f"{piece_promoted_color}", "q")
            case 1:
                piece_promoted = Knight(f"{piece_promoted_color}", "kn")
            case 2:
                piece_promoted = Rook(f"{piece_promoted_color}", "r")
            case 3: 
                piece_promoted = Bishop(f"{piece_promoted_color}", "b")

        board.grid[promotion_coords[1]][promotion_coords[0]] = piece_promoted
        return False
    return True

def check_en_passant(board, pawn_moved_coords):
    pawn_color = board.grid[pawn_moved_coords[1]][pawn_moved_coords[0]].color
    move_unit_direction = 1 if pawn_color == "white" else -1
    left_piece = None
    right_piece = None

    if (0 <= pawn_moved_coords[0] - 1 <= 7):
        left_piece = board.grid[pawn_moved_coords[1]][pawn_moved_coords[0] - 1]
    if (0 <= pawn_moved_coords[0] + 1 <= 7):
        right_piece = board.grid[pawn_moved_coords[1]][pawn_moved_coords[0] + 1]

    if (left_piece != None and left_piece.type == "p" and left_piece.color != pawn_color):
        left_piece.can_en_passant = True
        left_piece.en_passant_direction = (pawn_moved_coords[0], pawn_moved_coords[1] + move_unit_direction)
    if (right_piece != None and right_piece.type == "p" and right_piece.color != pawn_color):
        right_piece.can_en_passant = True
        right_piece.en_passant_direction = (pawn_moved_coords[0], pawn_moved_coords[1] + move_unit_direction)

def reset_en_passant(board, piece_moved_coords):
    piece_moved_color = board.grid[piece_moved_coords[1]][piece_moved_coords[0]].color
    for linha in range(8):
        for coluna in range(8):
            piece_in_square = board.grid[linha][coluna]
            if (piece_in_square != None and piece_in_square.type == "p" and 
                piece_in_square.color == piece_moved_color):
                piece_in_square.can_en_passant = False
                piece_in_square.en_passant_direction = ()

def checkKingDirectionsList(board, piece_clicked_coords, move_coords, king_coords, attackers_list, king_color):
    horizontal_vertical_directions = [
        (1, 0), (-1, 0),
        (0, 1), (0, -1)
    ]
    diagonal_directions = [
        (1,1), (1, -1),
        (-1, 1), (-1, -1)
    ]
    horse_moves = [
        (2, 1), (2, -1),
        (-2, 1), (-2, -1),
        (1, 2), (1, -2),
        (-1, 2), (-1, -2)
    ]
    pawn_moves = ([
        (1, -1), (-1, -1)
    ] if king_color == "white" else
    [
        (1, 1), (-1, 1)
    ])
    king_attacks = ([
        (1, -1), (1, 0), (1, 1),
        (0, 1), (0, -1),
        (-1, -1), (-1, 0), (-1, 1)
    ])
    
    directions_list = None
    distance_offsets = None

    if attackers_list == ("q", "r",):
        directions_list = horizontal_vertical_directions
        distance_offsets = list(range(1,8))
    elif attackers_list == ("q", "b",):
        directions_list = diagonal_directions
        distance_offsets = list(range(1,8))
    elif attackers_list == ("kn",):
        directions_list = horse_moves
        distance_offsets = [1]
    elif attackers_list == ("p",):
        directions_list = pawn_moves
        distance_offsets = [1]
    elif attackers_list == ("k",):
        directions_list = king_attacks
        distance_offsets = [1]

    for move_x, move_y in directions_list:
        for distance in distance_offsets:
            x = move_x * distance
            y = move_y * distance
            if (0 <= king_coords[0] + x <= 7 and 0 <= king_coords[1] + y <= 7): 
                #print(x, y, piece_clicked_coords)
                piece_in_square = board.grid[king_coords[1] + y][king_coords[0] + x]
                if (piece_in_square != None):
                    #print("1")
                    if ((king_coords[0] + x, king_coords[1] + y) == piece_clicked_coords):
                        #print("2")
                        continue
                    elif((king_coords[0] + x, king_coords[1] + y) == move_coords):
                        break 
                    elif (piece_in_square.color == king_color):
                        #print("3")
                        break
                    elif (piece_in_square.type in attackers_list):
                        #print(piece_in_square)
                        #print("4")
                        return False # Illegal move, king would be in check
                    else:
                        break
                else:
                    if (king_coords[0] + x == move_coords[0] and
                        king_coords[1] + y == move_coords[1]):
                        break
            else:
                #print("fora")
                break
    return True # Legal move, king would not be in check

def checkAllKingDirections(board, piece_clicked_coords, move_coords, king_coords, king_color):
    horizontal_vertical_checks = checkKingDirectionsList(board, piece_clicked_coords, move_coords, king_coords, 
                                                      ("q", "r",), king_color)
    diagonal_checks = checkKingDirectionsList(board, piece_clicked_coords, move_coords, king_coords, 
                                           ("q", "b",), king_color)
    knight_checks = checkKingDirectionsList(board, piece_clicked_coords, move_coords, king_coords, 
                                         ("kn",), king_color)
    pawn_checks = checkKingDirectionsList(board, piece_clicked_coords, move_coords, king_coords, 
                                     ("p",), king_color)
    king_checks = checkKingDirectionsList(board, piece_clicked_coords, move_coords, king_coords, 
                                     ("k",), king_color)
    return (horizontal_vertical_checks 
            and diagonal_checks 
            and knight_checks 
            and pawn_checks 
            and king_checks)

def checkKingAttacksAfterMove(board, piece_clicked_coords, move_coords, king_coords):
    king_color = board.grid[king_coords[1]][king_coords[0]].color
    if (board.grid[piece_clicked_coords[1]][piece_clicked_coords[0]].type == "k"):
        king_coords = move_coords
    #print(king_coords)

    return checkAllKingDirections(board, piece_clicked_coords, move_coords, king_coords, king_color)

def verifiy_legal_moves(board, piece_clicked_coords, legal_moves):
    piece_clicked = board.grid[piece_clicked_coords[1]][piece_clicked_coords[0]]
    piece_color = piece_clicked.color
    king_coords = findKingCoords(board, piece_color) # king_coords = (x, y)
    
    legal_moves_no_checks = legal_moves.copy()

    for move in legal_moves:
        #print(f"\nchecking move: {move}")
        is_legal = checkKingAttacksAfterMove(board, piece_clicked_coords, move, king_coords)
        #print(f"{move} is legal?: {is_legal}")
        if (is_legal == False):
            legal_moves_no_checks.remove(move)
            #print(f"Legal_moves: {legal_moves}")
    
    return legal_moves_no_checks

def checkMateAndStaleMate(board, white_turn):
    color_playing = "white" if white_turn == True else "black"
    for linha in range(8):
        for coluna in range(8):
            piece_in_square = board.grid[linha][coluna]
            if (piece_in_square != None and piece_in_square.color == color_playing):
                legal_moves = piece_in_square.get_possible_moves(board, (coluna, linha))
                legal_moves = verifiy_legal_moves(board, (coluna, linha), legal_moves)
                if (legal_moves != []):
                    return 0 # There are legal moves, no mate or stalemate
    
    king_coords = findKingCoords(board, color_playing)
    
    isKingInCheck = checkAllKingDirections(board, king_coords, king_coords, king_coords, color_playing)
    if (isKingInCheck == False):
        return 1 # Checkmate, king is in check, no legal moves
    else:
        return 2 # Stalemate, king not in check, no legal moves
