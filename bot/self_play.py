import random

def self_play(engine):
    games = []

    for _ in range(10):
        board = []
        for _ in range(40):
            move = random.choice(["e4", "d4", "Nf3"])
            board.append(move)
        games.append(board)

    return games