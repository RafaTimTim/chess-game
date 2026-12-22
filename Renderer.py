import pygame
WIDTH = 640
HEIGHT = 640
FPS = 60

TILE_SIZE = WIDTH // 8

colors = ((192, 192, 192), (0, 102, 0)) # white, dark_green

def create_image(screen, linha, coluna, image_name):
    image = pygame.image.load(f"Assets\{image_name}.png")
    image = pygame.transform.scale(image, (TILE_SIZE, TILE_SIZE))
    screen.blit(image, (coluna * TILE_SIZE, linha * TILE_SIZE))

def create_promotion_rect(screen, pawn_coords):
    if pawn_coords[1] == 0:
        pygame.draw.rect(
            screen, 
            (128, 128, 128), # Grey
            pygame.Rect(pawn_coords[0] * TILE_SIZE, 
                        pawn_coords[1] * TILE_SIZE, 
                        TILE_SIZE, 
                        TILE_SIZE * 4)
        )
        pygame.draw.rect(
            screen, 
            (224, 224, 224), # Light grey 
            pygame.Rect(pawn_coords[0] * TILE_SIZE + 3, 
                        pawn_coords[1] * TILE_SIZE + 3, 
                        TILE_SIZE - 6, 
                        TILE_SIZE * 4 - 6)
        )
    elif pawn_coords[1] == 7:
        pygame.draw.rect(
            screen, 
            (128, 128, 128), # Grey
            pygame.Rect(pawn_coords[0] * TILE_SIZE, 
                        (pawn_coords[1] - 3) * TILE_SIZE, 
                        TILE_SIZE, 
                        TILE_SIZE * 4)
        )
        pygame.draw.rect(
            screen, 
            (224, 224, 224), # Light grey 
            pygame.Rect(pawn_coords[0] * TILE_SIZE + 3, 
                        (pawn_coords[1] - 3) * TILE_SIZE + 3, 
                        TILE_SIZE - 6, 
                        TILE_SIZE * 4 - 6)
        )

def create_promotion_pieces(screen, pawn_coords, promotion_color):
    promotion_pieces_list = ("q", "kn", "r", "b") # Queen, Knight, Rook, Bishop
    for square_offset in range(4):
        piece_type = promotion_pieces_list[square_offset]
        if promotion_color == "black":
            square_offset *= -1
        linha = pawn_coords[1] + square_offset
        coluna = pawn_coords[0]
        create_image(screen, linha, coluna, f"{promotion_color}_{piece_type}")

def draw_board(screen, board, piece_clicked, legal_moves, piece_clicked_color, 
               is_pawn_promoting, promotion_coords, game_ended, winner):
    screen.fill("black") # Good practice
    for linha in range(8):
        for coluna in range(8):
            # Background
            square_color = colors[(linha + coluna) % 2]
            pygame.draw.rect(
                screen, 
                square_color, 
                pygame.Rect(coluna * TILE_SIZE, linha * TILE_SIZE, TILE_SIZE, TILE_SIZE)
            )
            if (piece_clicked != None
                and coluna == (piece_clicked[0]) 
                and linha == (piece_clicked[1])):

                if board.grid[linha][coluna] != None:
                    pygame.draw.rect(
                    screen, 
                    (255, 255, 102), 
                    pygame.Rect(coluna * TILE_SIZE, linha * TILE_SIZE, TILE_SIZE, TILE_SIZE)
                    )

            # Pieces images
            piece_in_square = board.grid[linha][coluna]
            if piece_in_square != None:
                piece_color = piece_in_square.color
                piece_type = piece_in_square.type
                create_image(screen, linha, coluna, f"{piece_color}_{piece_type}")
            
            if (legal_moves != None and (coluna, linha) in legal_moves):
                if piece_in_square == None:
                    create_image(screen, linha, coluna, "legal_move_visual")
                else:
                    if piece_in_square.color != piece_clicked_color:
                        create_image(screen, linha, coluna, "legal_capture_visual")

    # Game final status (Win or Draw)
    if (game_ended == True):
        message = ""
        match winner:
            case 1:
                message = "WHITE WINS"
            case 2:
                message = "BLACK WINS"
            case 3:
                message = "DRAW"
        pygame.font.init()

        font = pygame.font.Font(None, 115) # None -> Default font

        text_black = font.render(message, True, (0, 0, 0))
        text_white = font.render(message, True, (255, 255, 255))

        rect = text_white.get_rect(center=(WIDTH//2, HEIGHT//2))

        # Outline
        for dx, dy in [(-3,0), (3,0), (0,-3), (0,3),
                    (-3,-3), (-3,3), (3,-3), (3,3)]:
            screen.blit(text_black, rect.move(dx, dy))

        screen.blit(text_white, rect)

    # Pawn promotion interface
    if is_pawn_promoting == True:
        create_promotion_rect(screen, promotion_coords)
        pawn_promoting = board.grid[promotion_coords[1]][promotion_coords[0]]
        promotion_color = pawn_promoting.color 
        create_promotion_pieces(screen, promotion_coords, promotion_color)

    pygame.display.flip()