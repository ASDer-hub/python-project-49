# Простые числа
from brain_games import cli
from brain_games.scripts.brain_engine import prime
from brain_games.scripts.brain_games import greetings


def main():
    greetings()
    name = cli.welcome_user()
    prime(name)
