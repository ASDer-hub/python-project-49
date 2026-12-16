# Калькулятор
from brain_games import cli
from brain_games.scripts.brain_engine import calculator
from brain_games.scripts.brain_games import greetings


def main():
    greetings()
    name = cli.welcome_user()
    calculator(name)
