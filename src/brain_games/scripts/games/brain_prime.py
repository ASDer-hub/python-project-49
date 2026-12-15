# Простые числа
import random

from brain_games import cli
from brain_games.scripts.brain_games import (
    ask_user_answer,
    congratulations,
    number_of_rounds,
)


def main():
    name = cli.welcome_user()
    prime(name)


def prime_check(target_number):
    if target_number < 2:
        return False
    status = True
    for i in range(2, target_number):
        if target_number % i == 0:
            status = False
            break
    return status


def prime(name):
    starting_string = 'Answer "yes" if given number is prime. Otherwise answer "no".'
    print(starting_string)
    wins = 0
    while wins < number_of_rounds(starting_string):
        number = random.randint(0, 100)
        print('Question: ' + str(number))
        right_answer = 'yes' if prime_check(number) else 'no'
        user_answer = ask_user_answer()
        if user_answer == str(right_answer):
            print('Correct!')
            wins += 1
        else:
            print(f"'{user_answer}' is the wrong answer ;(. The correct answer was '{right_answer}'.\n"
                  f"Let's try again, {name}!")
            return
    congratulations(name)
