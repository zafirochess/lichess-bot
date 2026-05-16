import os

class Database:
    def __init__(self):
        os.makedirs("data", exist_ok=True)
        self.path = "data/games.pgn"

    def save_game(self, moves):
        with open(self.path, "a") as f:
            f.write(moves + "\n")