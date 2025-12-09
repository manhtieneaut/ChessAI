"""
AI module for chess game - handles computer move selection
"""
import random
from models import Move


# Piece values for evaluation
PIECE_SCORE = {"K": 0, "Q": 10, "R": 5, "B": 3, "N": 3, "p": 1}
CHECKMATE = 1000
STALEMATE = 0
DEPTH = 2


def find_random_move(valid_moves):
    """Find a random valid move"""
    if not valid_moves:
        return None
    return valid_moves[random.randint(0, len(valid_moves) - 1)]


def find_best_move(game_state, valid_moves):
    """Find the best move using minimax algorithm with alpha-beta pruning"""
    if not valid_moves:
        return None
    
    random.shuffle(valid_moves)
    max_score = -CHECKMATE
    best_move = None
    
    for move in valid_moves:
        temp_gs = game_state.clone()  # Create a copy of the game state
        temp_gs.makeMove(move, True)  # Make move on the copy
        next_moves = temp_gs.getValidMoves()  # Get next moves from the copy
        
        score = -find_move_negamax_alphabeta(
            temp_gs,
            next_moves,
            DEPTH - 1,
            -CHECKMATE,
            CHECKMATE,
            1 if temp_gs.whiteToMove else -1
        )
        
        if score > max_score:
            max_score = score
            best_move = move
    
    return best_move


def find_move_negamax_alphabeta(gs, valid_moves, depth, alpha, beta, turn_multiplier):
    """Negamax algorithm with alpha-beta pruning"""
    if depth == 0:
        return turn_multiplier * score_board(gs)
    
    max_score = -CHECKMATE
    for move in valid_moves:
        gs.makeMove(move, True)
        next_moves = gs.getValidMoves()
        score = -find_move_negamax_alphabeta(
            gs,
            next_moves,
            depth - 1,
            -beta,
            -alpha,
            -turn_multiplier
        )
        max_score = max(max_score, score)
        alpha = max(alpha, score)
        gs.undoMove()
        
        if alpha >= beta:
            break
    
    return max_score


def score_board(gs):
    """Evaluate the board position"""
    if gs.checkmate:
        if gs.whiteToMove:
            return -CHECKMATE
        else:
            return CHECKMATE
    elif gs.stalemate:
        return STALEMATE
    
    score = 0
    for row in gs.board:
        for square in row:
            if square[0] == 'w':
                score += PIECE_SCORE[square[1]]
            elif square[0] == 'b':
                score -= PIECE_SCORE[square[1]]
    
    return score

