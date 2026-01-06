import sys
import pygame
import numpy as np
import random 

pygame.init()

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
GRAY = (200, 200, 200)

# Properties and sizes
WIDTH, HEIGHT = 300, 300
LINE_WIDTH = 5
BOARD_ROWS, BOARD_COLS = 3, 3
SQUARE_SIZE = WIDTH // BOARD_COLS
CIRCLE_RADIUS = SQUARE_SIZE // 3
CIRCLE_WIDTH = 15
CROSS_WIDTH = 25

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Tic Tac Toe Game')
screen.fill(BLACK)
board = np.zeros((BOARD_ROWS, BOARD_COLS))

# --- Menu and Difficulty Variables ---
game_state = "MENU" 
ai_depth = 9        
font = pygame.font.SysFont("Arial", 25, bold=True)

def draw_menu():
    screen.fill(BLACK)
    
#Buttons radius
    buttons = [
        {"rect": pygame.Rect(50, 40, 200, 50), "color": GREEN, "text": "EASY"},
        {"rect": pygame.Rect(50, 115, 200, 50), "color": GRAY, "text": "MEDIUM"},
        {"rect": pygame.Rect(50, 190, 200, 50), "color": RED, "text": "HARD"}
    ]
    
    rects = []
    for btn in buttons:
        pygame.draw.rect(screen, btn["color"], btn["rect"])
        pygame.draw.line(screen, WHITE, btn["rect"].topleft, btn["rect"].topright, 4)
        pygame.draw.line(screen, WHITE, btn["rect"].topleft, btn["rect"].bottomleft, 4)
        pygame.draw.line(screen, (50, 50, 50), btn["rect"].bottomleft, btn["rect"].bottomright, 4)
        pygame.draw.line(screen, (50, 50, 50), btn["rect"].topright, btn["rect"].bottomright, 4)
        text_surf = font.render(btn["text"], True, BLACK)
        text_rect = text_surf.get_rect(center=btn["rect"].center)
        screen.blit(text_surf, text_rect)
        rects.append(btn["rect"])
        
    return rects[0], rects[1], rects[2]

def draw_lines(color=WHITE):
    for row in range(1, BOARD_ROWS):
        pygame.draw.line(screen, color, (0, row * SQUARE_SIZE), (WIDTH, row * SQUARE_SIZE), LINE_WIDTH)
        pygame.draw.line(screen, color, (row * SQUARE_SIZE, 0), (row * SQUARE_SIZE, HEIGHT), LINE_WIDTH)


def draw_figures():
    for row in range(BOARD_ROWS):
        for col in range(BOARD_COLS):
            center_x = int(col * SQUARE_SIZE + SQUARE_SIZE // 2)
            center_y = int(row * SQUARE_SIZE + SQUARE_SIZE // 2)

            if board[row][col] == 1: 
                r = CIRCLE_RADIUS
                s = 10 
                for x in range(-r, r + 1, s):
                    for y in range(-r, r + 1, s):                    
                        if x**2 + y**2 <= r**2 and x**2 + y**2 >= (r-20)**2:
                            pixel_rect = pygame.Rect(center_x + x, center_y + y, s, s)
                            pygame.draw.rect(screen, GREEN, pixel_rect)
                            
                            if x < -10 and y < -10: 
                                pygame.draw.rect(screen, WHITE, pixel_rect)

            elif board[row][col] == 2: 
                s = 20
                pixels = [
                    (center_x-s, center_y-s), (center_x+s, center_y-s),
                    (center_x, center_y),
                    (center_x-s, center_y+s), (center_x+s, center_y+s)
                ]
                for p in pixels:
                    pixel_rect = pygame.Rect(p[0]-s//2, p[1]-s//2, s, s)
                    pygame.draw.rect(screen, RED, pixel_rect)
                    pygame.draw.rect(screen, WHITE, pixel_rect, 2)
def mark_square(row, col, player):
    board[row][col] = player

def available_square(row, col):
    return board[row][col] == 0

def is_board_full(check_board):
    for row in range(BOARD_ROWS):
        for col in range(BOARD_COLS):
            if check_board[row][col] == 0:
                return False
    return True

def check_win(player, check_board=board):
    for col in range(BOARD_COLS):
        if check_board[0][col] == player and check_board[1][col] == player and check_board[2][col] == player:
            return True
    for row in range(BOARD_ROWS):
        if check_board[row][0] == player and check_board[row][1] == player and check_board[row][2] == player:
            return True
    if check_board[0][0] == player and check_board[1][1] == player and check_board[2][2] == player:
        return True
    if check_board[2][0] == player and check_board[1][1] == player and check_board[0][2] == player:
        return True
    return False

# Minimax algorithm
def minimax(check_board, depth, is_maximizing, max_d):
    if check_win(2, check_board):
        return 10 - depth #AI wins faster
    if check_win(1, check_board):
        return depth - 10 #AI loses slower
    if is_board_full(check_board) or depth == max_d: 
        return 0

    if is_maximizing:
        best_score = -float('inf')
        for row in range(BOARD_ROWS):
            for col in range(BOARD_COLS):
                if check_board[row][col] == 0:
                    check_board[row][col] = 2
                    score = minimax(check_board, depth + 1, False, max_d)
                    check_board[row][col] = 0
                    best_score = max(score, best_score)
        return best_score
    else:
        best_score = float('inf')
        for row in range(BOARD_ROWS):
            for col in range(BOARD_COLS):
                if check_board[row][col] == 0:
                    check_board[row][col] = 1
                    score = minimax(check_board, depth + 1, True, max_d)
                    check_board[row][col] = 0
                    best_score = min(score, best_score)
        return best_score
    
def ai_move():
    # Easy level: Pure random moves
    if ai_depth == 1:
        available_moves = []
        for r in range(BOARD_ROWS):
            for c in range(BOARD_COLS):
                if board[r][c] == 0:
                    available_moves.append((r, c))
        if available_moves:
            move = random.choice(available_moves)
            mark_square(move[0], move[1], 2)
            return True
        return False

    # Medium level: Uses Minimax but only looks 1 step ahead (Short-sighted)
    elif ai_depth == 2:
        m_depth = 1 
    
    # Hard level: Full Minimax (Perfect play)
    else:
        m_depth = 9 

    # Minimax for Medium and Hard
    best_score = -float('inf')
    move = (-1, -1)
    for row in range(BOARD_ROWS):
        for col in range(BOARD_COLS):
            if board[row][col] == 0:
                board[row][col] = 2
                score = minimax(board, 0, False, m_depth)
                board[row][col] = 0
                if score > best_score:
                    best_score = score
                    move = (row, col)
    if move != (-1, -1):
        mark_square(move[0], move[1], 2)
        return True
    return False


def restart():
    global game_state, game_over, player
    board.fill(0)            
    game_over = False       
    game_state = "MENU"      
    player = 1               
    screen.fill(BLACK)      
    pygame.display.set_caption('Tic Tac Toe Game')

#main loop
player = 1
game_over = False
while True:
    if game_state == "MENU":
        e_rect, m_rect, h_rect = draw_menu()
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
            
        if event.type == pygame.MOUSEBUTTONDOWN:
            if game_state == "MENU":
                if e_rect.collidepoint(event.pos):
                    ai_depth = 1 # Easy
                    game_state = "PLAYING"
                    screen.fill(BLACK)
                    draw_lines()
                elif m_rect.collidepoint(event.pos):
                    ai_depth = 2 # Medium
                    game_state = "PLAYING"
                    screen.fill(BLACK)
                    draw_lines()
                elif h_rect.collidepoint(event.pos):
                    ai_depth = 9 # Hard
                    game_state = "PLAYING"
                    screen.fill(BLACK)
                    draw_lines()

            elif not game_over:
                mouseX = event.pos[0] 
                mouseY = event.pos[1]
                clicked_row = int(mouseY // SQUARE_SIZE)
                clicked_col = int(mouseX // SQUARE_SIZE)

                if available_square(clicked_row, clicked_col):
                    mark_square(clicked_row, clicked_col, player)
                    if check_win(player, board):
                        game_over = True
                    player = 2
                    draw_figures()

    if game_state == "PLAYING":
        if player == 2 and not game_over:
            if ai_move():
                if check_win(2, board):
                    game_over = True
                player = 1

        if check_win(1):
            draw_figures()
            draw_lines(GREEN)
            pygame.display.set_caption('Player 1 wins!')
        elif check_win(2):
            draw_figures()
            draw_lines(RED)
            pygame.display.set_caption('Player 2 wins!')
        elif is_board_full(board):
            draw_figures()
            draw_lines(GRAY)
            pygame.display.set_caption('Draw!')
        else:
            draw_figures()
            draw_lines()

        keys = pygame.key.get_pressed()
        if keys[pygame.K_r]:
            restart()
            

    pygame.display.update()