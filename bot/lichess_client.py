import berserk
import os
from dotenv import load_dotenv
import asyncio
import chess


class LichessClient:
    def __init__(self, engine, db):
        load_dotenv()

        token = os.getenv("LICHESS_TOKEN")

        session = berserk.TokenSession(token)

        self.client = berserk.Client(session=session)

        self.engine = engine
        self.db = db

    async def run(self):
        print("Bot iniciado...")

        while True:
            try:
                for event in self.client.bots.stream_incoming_events():

                    if event["type"] == "challenge":
                        challenge_id = event["challenge"]["id"]

                        print(f"Aceptando reto {challenge_id}")

                        self.client.bots.accept_challenge(challenge_id)

                    elif event["type"] == "gameStart":
                        game_id = event["game"]["id"]

                        print(f"Partida iniciada {game_id}")

                        await self.play_game(game_id)

            except Exception as e:
                print("Error:", e)

                await asyncio.sleep(5)

    async def play_game(self, game_id):
        board = chess.Board()

        game_stream = self.client.bots.stream_game_state(game_id)

        for state in game_stream:

            if state["type"] == "gameFull":
                moves = state["state"]["moves"]

            elif state["type"] == "gameState":
                moves = state["moves"]

            else:
                continue

            if moves:
                board = chess.Board()

                for move in moves.split():
                    board.push_uci(move)

            is_my_turn = (
                (board.turn == chess.WHITE and state.get("white", {}).get("id") == self.client.account.get()["id"])
                or
                (board.turn == chess.BLACK and state.get("black", {}).get("id") == self.client.account.get()["id"])
            )

            if is_my_turn:
                move = self.engine.get_move(moves)

                self.client.bots.make_move(game_id, move)

                print("Move:", move)

        self.db.save_game(moves)