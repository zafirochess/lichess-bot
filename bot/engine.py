import chess
import chess.engine
import os


class ChessEngine:
    def __init__(self):
        stockfish_path = os.getenv("STOCKFISH_PATH", "/usr/games/stockfish")

        self.engine = chess.engine.SimpleEngine.popen_uci(stockfish_path)

    def get_move(self, moves: str) -> str:
        board = chess.Board()

        if moves:
            for move in moves.split():
                board.push_uci(move)

        result = self.engine.play(board, chess.engine.Limit(time=0.1))

        return result.move.uci()