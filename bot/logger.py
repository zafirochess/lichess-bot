import logging

logging.basicConfig(
    filename="bot.log",
    level=logging.INFO
)

def log(msg):
    logging.info(msg)