import pygame
import sys
import numpy as np

ROWS, COLS = 6, 7
SQUARESIZE = 100
RADIUS = SQUARESIZE // 2 - 5
WIDTH = COLS * SQUARESIZE
HEIGHT = (ROWS + 1) * SQUARESIZE  # Extra row for input
SCREEN_SIZE = (WIDTH, HEIGHT)

BLUE = (0, 0, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
YELLOW = (255, 255, 0)
GREEN = (0, 255, 0)

pygame.init()
screen = pygame.display.set_mode(SCREEN_SIZE)
font = pygame.font.SysFont("monospace", 75)

def print_board(board):
    print(board) # board w/ first row at bottom

def check_win(board, piece):
    # Checking for wins...

    # Check horizontals
    for r in range(ROWS):
        for c in range(COLS - 3): # iterates over columns up to 4th column from right
            if all(board[r, c + i] == piece for i in range(4)): # checks all 4 cells are same piece
                return True
   
    # Check verticals
        for r in range(ROWS - 3):
            for c in range(COLS):
                if all(board[r + i, c] == piece for i in range(4)):
                    return True
    
    # Check + diag
        for r in range(ROWS - 3):
            for c in range(COLS - 3):
                if all(board[r + i, c + i] == piece for i in range(4)):
                    return True
    
    # Check - diag
    for r in range(3, ROWS):
        for c in range(COLS - 3):
            if all(board[r - i , c + i] == piece for i in range(4)):
                return True
    
    return False

def draw_board(board):
    screen.fill(BLACK) # Clear screen
    for r in range(ROWS):
        for c in range(COLS):
            pygame.draw.rect(screen, BLUE, (c * SQUARESIZE, r * SQUARESIZE, SQUARESIZE, SQUARESIZE))
            pygame.draw.circle(screen, BLACK, (c * SQUARESIZE + SQUARESIZE // 2, r * SQUARESIZE + SQUARESIZE // 2), RADIUS)
    
    for r in range(ROWS):
        for c in range(COLS):
            if board[r][c] == 1:
                pygame.draw.circle(screen, RED, (c * SQUARESIZE + SQUARESIZE // 2, (r+1) * SQUARESIZE - SQUARESIZE // 2), RADIUS)
            elif board[r][c] == 2:
                pygame.draw.circle(screen, YELLOW, (c * SQUARESIZE + SQUARESIZE // 2, (r+1) * SQUARESIZE - SQUARESIZE // 2), RADIUS)
    
    pygame.display.update()

def drop_piece(board, col, piece):
    for row in range(ROWS - 1, -1, -1):
        if board[row][col] == 0:
            board[row][col] = piece
            return True
    return False

board = np.zeros((ROWS, COLS), dtype=int)
draw_board(board)
turn = 1
game_over = False

while not game_over:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN:
            x_pos = event.pos[0]
            col = x_pos // SQUARESIZE

            if drop_piece(board, col, turn):
                print_board(board)
                draw_board(board) # Update pygame window

                if check_win(board, turn):
                    print(f"Player {turn} wins!")

                    # Display winner on pygame window
                    label = font.render(f"Player {turn} wins!", 1, GREEN)
                    screen.blit(label, (40, 10))
                    pygame.display.update()

                    pygame.time.delay(3000) # Wait for 3 seconds
                    game_over = True

                elif np.all(board != 0): # If no available moves
                    print("It's a draw!")

                    # Display draw message in Pygame
                    label = font.render("It's a draw!", True, GREEN) # Green text
                    text_rect = label.get_rect(center=(WIDTH // 2, SQUARESIZE // 2)) # Center text at top
                    screen.blit(label, text_rect) # Display centered text
                    
                    pygame.display.update()
                    pygame.time.delay(3000) # Wait for 3 seconds
                    game_over = True

                turn = 3 - turn  # Switch turns