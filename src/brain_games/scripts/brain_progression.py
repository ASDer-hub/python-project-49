# Прогрессия
from brain_games.brain_engine import play
from brain_games.games import GAMES


def main():
    description, game = GAMES['progression']
    play(description, game)