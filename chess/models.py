"""
Chess game models: Move and CastleRights classes
"""


class CastleRights:
    """Represents castling rights for both players"""
    def __init__(self, wks, bks, wqs, bqs):
        self.wks = wks  # White king side
        self.bks = bks  # Black king side
        self.wqs = wqs  # White queen side
        self.bqs = bqs  # Black queen side


class Move:
    """Represents a chess move"""
    # Maps for converting between chess notation and board coordinates
    ranksToRows = {"1": 7, "2": 6, "3": 5, "4": 4, "5": 3, "6": 2, "7": 1, "8": 0}
    rowsToRanks = {v: k for k, v in ranksToRows.items()}
    filesToCols = {"a": 0, "b": 1, "c": 2, "d": 3, "e": 4, "f": 5, "g": 6, "h": 7}
    colsToFiles = {v: k for k, v in filesToCols.items()}

    def __init__(self, startSq, endSq, board, isEnpassantMove=False, isCastleMove=False):
        self.startRow = startSq[0]
        self.startCol = startSq[1]
        self.endRow = endSq[0]
        self.endCol = endSq[1]
        self.pieceMoved = board[self.startRow][self.startCol]
        self.pieceCaptured = board[self.endRow][self.endCol]
        
        # Pawn promotion
        self.isPawnPromotion = (
            (self.pieceMoved == 'wp' and self.endRow == 0) or
            (self.pieceMoved == 'bp' and self.endRow == 7)
        )

        # En passant move
        self.isEnpassantMove = isEnpassantMove
        if self.isEnpassantMove:
            # If white piece, captured piece is black pawn and vice versa
            if self.pieceMoved[0] == 'w':
                self.pieceCaptured = 'bp'
            else:
                self.pieceCaptured = 'wp'

        # Castle move
        self.isCastleMove = isCastleMove

        # Unique move ID for comparison
        self.moveID = (
            self.startRow * 1000 +
            self.startCol * 100 +
            self.endRow * 10 +
            self.endCol
        )

    def __eq__(self, other):
        """Compare two moves"""
        if isinstance(other, Move):
            return self.moveID == other.moveID
        return False

    def getChessNotation(self):
        """Get chess notation for the move (e.g., 'e2e4')"""
        return (
            self.getRankFile(self.startRow, self.startCol) +
            self.getRankFile(self.endRow, self.endCol)
        )

    def getRankFile(self, r, c):
        """Convert row and column to chess notation (e.g., 'e2')"""
        return self.colsToFiles[c] + self.rowsToRanks[r]

