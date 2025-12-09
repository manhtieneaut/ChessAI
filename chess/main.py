"""
Main entry point for the Chess game
"""
import pygame as p
import ChessEngine
from models import Move
import ai
import ui
import constants


def main():
    """Main game loop"""
    p.init()
    screen = p.display.set_mode((constants.WIDTH, constants.HEIGHT))
    clock = p.time.Clock()
    screen.fill(constants.WHITE)
    
    # Initialize game state
    gs = ChessEngine.GameState()
    valid_moves = gs.getValidMoves()
    move_made = False
    animate = False
    
    # Initialize UI
    renderer = ui.UIRenderer()
    
    # Game state variables
    running = True
    sq_selected = ()  # Selected square (row, col)
    player_clicks = []  # List of player clicks
    game_over = False
    player_one = True  # Player one is human
    player_two = False  # Player two (AI or human)
    show_menu = True
    
    # Control buttons
    reset_button_rect = p.Rect(10, 10, 100, 30)
    undo_button_rect = p.Rect(120, 10, 100, 30)
    
    while running:
        if show_menu:
            renderer.draw_menu(screen)
            for event in p.event.get():
                if event.type == p.QUIT:
                    running = False
                elif event.type == p.MOUSEBUTTONDOWN:
                    location = p.mouse.get_pos()
                    if constants.WIDTH // 2 - 100 <= location[0] <= constants.WIDTH // 2 + 100:
                        if constants.HEIGHT // 2 - 60 <= location[1] <= constants.HEIGHT // 2 - 30:
                            show_menu = False  # Start game (vs AI)
                        elif constants.HEIGHT // 2 <= location[1] <= constants.HEIGHT // 2 + 30:
                            show_menu = False  # Two players
                            player_two = True  # Set player two as human
                        elif constants.HEIGHT // 2 + 60 <= location[1] <= constants.HEIGHT // 2 + 90:
                            running = False  # Exit
        else:
            human_turn = (
                (gs.whiteToMove and player_one) or
                (not gs.whiteToMove and player_two)
            )
            
            # Event loop
            for event in p.event.get():
                if event.type == p.QUIT:
                    # Reset to menu
                    gs = ChessEngine.GameState()
                    valid_moves = gs.getValidMoves()
                    sq_selected = ()
                    player_clicks = []
                    move_made = False
                    animate = False
                    show_menu = True
                    player_two = False
                    game_over = False
                
                elif event.type == p.MOUSEBUTTONDOWN:
                    location = p.mouse.get_pos()
                    
                    # Check button clicks
                    if reset_button_rect.collidepoint(location):
                        gs = ChessEngine.GameState()
                        valid_moves = gs.getValidMoves()
                        sq_selected = ()
                        player_clicks = []
                        move_made = False
                        animate = False
                        game_over = False
                    
                    elif undo_button_rect.collidepoint(location):
                        gs.undoMove()
                        move_made = True
                        animate = False
                        game_over = False
                    
                    elif not game_over and human_turn:
                        # Calculate board coordinates
                        col = location[0] // constants.SQ_SIZE
                        row = (location[1] - constants.BAR_HEIGHT) // constants.SQ_SIZE
                        
                        if sq_selected == (row, col):
                            # Deselect if same square clicked
                            sq_selected = ()
                            player_clicks = []
                        else:
                            sq_selected = (row, col)
                            player_clicks.append(sq_selected)
                        
                        if len(player_clicks) == 2:
                            # Try to make the move
                            move = Move(
                                player_clicks[0],
                                player_clicks[1],
                                gs.board
                            )
                            print(move.getChessNotation())
                            
                            for i, valid_move in enumerate(valid_moves):
                                if move == valid_move:
                                    gs.makeMove(valid_move, False)
                                    move_made = True
                                    animate = True
                                    sq_selected = ()
                                    player_clicks = []
                                    break
                            
                            if not move_made:
                                player_clicks = [sq_selected]
                
                elif event.type == p.KEYDOWN:
                    if event.key == p.K_z:  # Undo move
                        gs.undoMove()
                        move_made = True
                        animate = False
                        game_over = False
                    
                    if event.key == p.K_r:  # Reset game
                        gs = ChessEngine.GameState()
                        valid_moves = gs.getValidMoves()
                        sq_selected = ()
                        player_clicks = []
                        move_made = False
                        animate = False
                        game_over = False
            
            # AI move
            if not game_over and not human_turn:
                ai_move = ai.find_best_move(gs, valid_moves)
                if ai_move is None:
                    ai_move = ai.find_random_move(valid_moves)
                
                if ai_move:
                    gs.makeMove(ai_move, False)
                    move_made = True
                    animate = True
            
            # Update game state after move
            if move_made:
                if animate:
                    renderer.animate_move(
                        gs.moveLog[-1],
                        screen,
                        gs.board,
                        clock
                    )
                valid_moves = gs.getValidMoves()
                move_made = False
                animate = False
            
            # Draw game
            renderer.draw_game_state(screen, gs, valid_moves, sq_selected)
            
            # Check game over conditions
            if gs.checkmate:
                game_over = True
                if gs.whiteToMove:
                    renderer.draw_text(screen, 'Black wins by checkmate')
                else:
                    renderer.draw_text(screen, 'White wins by checkmate')
            elif gs.stalemate:
                game_over = True
                renderer.draw_text(screen, 'Stalemate')
            
            # Draw control bar
            renderer.draw_control_bar(screen, reset_button_rect, undo_button_rect)
            
            clock.tick(constants.MAX_FPS)
            p.display.flip()


if __name__ == "__main__":
    main()
