# НОД
import random

from brain_games import cli
from brain_games.scripts.brain_games import (
    ask_user_answer,
    congratulations,
    number_of_rounds,
)


def main():
    name = cli.welcome_user()
    gcd(name)


def get_right_answer(a, b):
    for i in range((min(a, b)), 0, -1):
        if a % i == 0 and b % i == 0:
            return i


def gcd(name):
    starting_string = 'Find the greatest common divisor of given numbers.'
    print(starting_string)
    wins = 0
    while wins < number_of_rounds(starting_string):
        first_number = random.randint(0, 100)
        second_number = random.randint(0, 100)
        expression = f'{first_number} {second_number}'
        print('Question: ' + expression)
        right_answer = get_right_answer(first_number, second_number)
        user_answer = ask_user_answer()
        if user_answer == str(right_answer):
            print('Correct!')
            wins += 1
        else:
            print(f"'{user_answer}' is the wrong answer ;(. The correct answer was '{right_answer}'.\n"
                  f"Let's try again, {name}!")
            return
    congratulations(name)
