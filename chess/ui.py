"""
UI components for the Chess game
"""
import pygame as p
import constants
from models import Move


class UIRenderer:
    """Handles all UI rendering operations"""
    
    def __init__(self):
        self.images = {}
        self.load_images()
    
    def load_images(self):
        """Load chess piece images"""
        for piece in constants.PIECE_TYPES:
            self.images[piece] = p.transform.scale(
                p.image.load(f"{constants.IMAGES_DIR}/{piece}.png"),
                (constants.SQ_SIZE, constants.SQ_SIZE)
            )
    
    def draw_menu(self, screen):
        """Draw the main menu"""
        background = p.image.load(constants.BACKGROUND_IMAGE)
        background = p.transform.scale(background, (constants.WIDTH, constants.HEIGHT))
        screen.blit(background, (0, 0))

        start_button_rect = p.Rect(
            constants.WIDTH // 2 - 100,
            constants.HEIGHT // 2 - 60,
            200, 50
        )
        ai_button_rect = p.Rect(
            constants.WIDTH // 2 - 100,
            constants.HEIGHT // 2,
            200, 50
        )
        exit_button_rect = p.Rect(
            constants.WIDTH // 2 - 100,
            constants.HEIGHT // 2 + 60,
            200, 50
        )

        self.draw_button(screen, 'Start', start_button_rect)
        self.draw_button(screen, 'Two players', ai_button_rect)
        self.draw_button(screen, 'Exit', exit_button_rect)

        p.display.flip()
    
    def draw_button(self, screen, text, rect):
        """Draw a button on the screen"""
        font = p.font.SysFont(constants.FONT_NAME, constants.FONT_SIZE_SMALL, True, False)
        p.draw.rect(screen, constants.BLACK, rect, border_radius=5)
        p.draw.rect(screen, constants.WHITE, rect.inflate(-4, -4), border_radius=5)
        text_surf = font.render(text, True, constants.BLACK)
        text_rect = text_surf.get_rect(center=rect.center)
        screen.blit(text_surf, text_rect)
    
    def draw_game_state(self, screen, gs, valid_moves, sq_selected):
        """Draw the current game state"""
        self.draw_board(screen)
        self.highlight_squares(screen, gs, valid_moves, sq_selected)
        self.draw_pieces(screen, gs.board)
    
    def draw_board(self, screen):
        """Draw the chess board"""
        for r in range(constants.DIMENSION):
            for c in range(constants.DIMENSION):
                color = constants.BOARD_COLORS[(r + c) % 2]
                p.draw.rect(
                    screen,
                    color,
                    p.Rect(
                        c * constants.SQ_SIZE,
                        r * constants.SQ_SIZE + constants.BAR_HEIGHT,
                        constants.SQ_SIZE,
                        constants.SQ_SIZE
                    )
                )
    
    def draw_pieces(self, screen, board):
        """Draw chess pieces on the board"""
        for r in range(constants.DIMENSION):
            for c in range(constants.DIMENSION):
                piece = board[r][c]
                if piece != "--":
                    screen.blit(
                        self.images[piece],
                        p.Rect(
                            c * constants.SQ_SIZE,
                            r * constants.SQ_SIZE + constants.BAR_HEIGHT,
                            constants.SQ_SIZE,
                            constants.SQ_SIZE
                        )
                    )
    
    def highlight_squares(self, screen, gs, valid_moves, sq_selected):
        """Highlight selected square and possible moves"""
        if sq_selected != ():
            r, c = sq_selected
            if gs.board[r][c][0] == ('w' if gs.whiteToMove else 'b'):
                # Highlight selected square
                s = p.Surface((constants.SQ_SIZE, constants.SQ_SIZE))
                s.set_alpha(100)
                s.fill(constants.BLUE)
                screen.blit(
                    s,
                    (c * constants.SQ_SIZE, r * constants.SQ_SIZE + constants.BAR_HEIGHT)
                )
                # Highlight possible moves
                s.fill(constants.YELLOW)
                for move in valid_moves:
                    if move.startRow == r and move.startCol == c:
                        screen.blit(
                            s,
                            (
                                move.endCol * constants.SQ_SIZE,
                                move.endRow * constants.SQ_SIZE + constants.BAR_HEIGHT
                            )
                        )
    
    def animate_move(self, move, screen, board, clock):
        """Animate a chess move"""
        d_r = move.endRow - move.startRow
        d_c = move.endCol - move.startCol
        frames_per_square = 10
        frame_count = (abs(d_r) + abs(d_c)) * frames_per_square
        
        for frame in range(frame_count + 1):
            r = move.startRow + d_r * frame / frame_count
            c = move.startCol + d_c * frame / frame_count
            
            self.draw_board(screen)
            self.draw_pieces(screen, board)
            
            # Clear destination square
            color = constants.BOARD_COLORS[(move.endRow + move.endCol) % 2]
            end_square = p.Rect(
                move.endCol * constants.SQ_SIZE,
                move.endRow * constants.SQ_SIZE + constants.BAR_HEIGHT,
                constants.SQ_SIZE,
                constants.SQ_SIZE
            )
            p.draw.rect(screen, color, end_square)
            
            # Draw captured piece on destination (if any)
            if move.pieceCaptured != '--':
                screen.blit(self.images[move.pieceCaptured], end_square)
            
            # Draw moving piece
            screen.blit(
                self.images[move.pieceMoved],
                p.Rect(
                    c * constants.SQ_SIZE,
                    r * constants.SQ_SIZE + constants.BAR_HEIGHT,
                    constants.SQ_SIZE,
                    constants.SQ_SIZE
                )
            )
            p.display.flip()
            clock.tick(60)
    
    def draw_text(self, screen, text):
        """Draw text on the screen (e.g., game over message)"""
        font = p.font.SysFont(constants.FONT_NAME, constants.FONT_SIZE_LARGE, True, False)
        text_object = font.render(text, 0, constants.WHITE)
        text_location = p.Rect(0, 0, constants.WIDTH, constants.HEIGHT).move(
            constants.WIDTH / 2 - text_object.get_width() / 2,
            constants.HEIGHT / 2 - text_object.get_height() / 2
        )
        screen.blit(text_object, text_location)
        text_object = font.render(text, 0, constants.BLACK)
        screen.blit(text_object, text_location.move(2, 2))
    
    def draw_control_bar(self, screen, reset_rect, undo_rect):
        """Draw the control bar with buttons"""
        control_bar = p.Surface((constants.WIDTH, constants.BAR_HEIGHT))
        control_bar.fill(constants.GRAY)
        self.draw_button(control_bar, 'Reset', reset_rect)
        self.draw_button(control_bar, 'Undo', undo_rect)
        screen.blit(control_bar, (0, 0))

