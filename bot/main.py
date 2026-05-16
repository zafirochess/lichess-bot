import asyncio

from lichess_client import LichessClient
from engine import ChessEngine
from db import Database


async def main():
    db = Database()

    engine = ChessEngine()

    client = LichessClient(engine, db)

    await client.run()


if __name__ == "__main__":
    asyncio.run(main())