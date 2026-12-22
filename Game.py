import pygame

from Board import Board
from Renderer import draw_board, WIDTH, HEIGHT, FPS
from Rules import *

pygame.init()
pygame.display.set_caption("Projeto de Xadrez")

board = Board()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
running = True

is_clicked = False
piece_clicked = None
was_captured = False
legal_moves = None
pawn_promoting = False
promotion_coords = ()
white_turn = True
game_ended = False
winner = 0 # 0: Game didn't end, 1: white wins, 2: black wins, 3: draw

def game_reset():
    board = Board()
    white_turn = True
    game_ended = False
    winner = 0

    return board, white_turn, game_ended, winner 

while running:
    clock.tick(FPS)

    # Events Handling 
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN and game_ended == False:
            cursor_coords = pygame.mouse.get_pos() # -> (x,y)
            
            x_coords = cursor_coords[0] // 80
            y_coords = cursor_coords[1] // 80
            cursor_coords = (x_coords, y_coords) # -> (col, row)
            
            if pawn_promoting == True: # Waits player to choose what to promote to after the pawn reaches the end
                pawn_promoting = promote_pawn(board, cursor_coords, promotion_coords)

            elif piece_clicked == None: # Selects the piece the player wants to move
                piece = board.grid[y_coords][x_coords]
                if piece != None:
                    if (piece.color == "white" and white_turn == True
                        or piece.color == "black" and white_turn == False):
                        piece_clicked = cursor_coords
                        legal_moves = piece.get_possible_moves(board, piece_clicked)
                        legal_moves = verifiy_legal_moves(board, piece_clicked, legal_moves)

            elif piece_clicked != cursor_coords: # Checks if the piece can be moved to where the player clicked
                piece = board.grid[piece_clicked[1]][piece_clicked[0]]

                if cursor_coords in legal_moves:
                    was_captured = board.move_piece(piece_clicked, cursor_coords) # Moves piece and checks if a piece was captured
                    check_castle(board, piece_clicked, cursor_coords) # Checks if it was a castle
                    reset_en_passant(board, cursor_coords)
                    
                    if piece.type == "p": # Checks if the pawn can promote
                        if (abs(piece_clicked[1] - cursor_coords[1]) == 2):
                            check_en_passant(board, cursor_coords) # Checks if lateral pawns can en passant
                        if (abs(piece_clicked[1] - cursor_coords[1]) == 1 and
                            abs(piece_clicked[0] - cursor_coords[0]) == 1 and
                            was_captured == False): # Runs if was en passant
                            en_passant_direction = cursor_coords[1] - piece_clicked[1]
                            board.grid[cursor_coords[1] - en_passant_direction][cursor_coords[0]] = None

                        if ((piece.color == "white" and cursor_coords[1] == 0) or
                            (piece.color == "black" and cursor_coords[1] == 7)):
                            pawn_promoting = True
                            promotion_coords = cursor_coords
                    
                    white_turn = not white_turn
                    piece.moved = True

                    boardStatus = checkMateAndStaleMate(board, white_turn)
                    match boardStatus:
                        case 1: # Checkmate
                            game_ended = True
                            winner = 1 if white_turn == False else 2 # 1: white wins, 2: black wins
                        case 2: # Stalemate
                            game_ended = True
                            winner = 3 # draw
                        
                piece_clicked = None # Resets
                legal_moves = None   # Resets
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_r:
            board, white_turn, game_ended, winner = game_reset()
    
    # Board drawing
    if piece_clicked == None: # No piece highlight
        draw_board(screen, board, piece_clicked, legal_moves, None, pawn_promoting, promotion_coords, game_ended, winner)
    else: # Highlights the clicked piece
        color = board.grid[piece_clicked[1]][piece_clicked[0]].color
        draw_board(screen, board, piece_clicked, legal_moves, color, pawn_promoting, promotion_coords, game_ended, winner)

pygame.quit()                        