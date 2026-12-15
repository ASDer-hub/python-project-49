# чётность
import random

# import prompt
from brain_games import cli
from brain_games.scripts.brain_games import (
    ask_user_answer,
    congratulations,
    number_of_rounds,
)


def main():
    name = cli.welcome_user()
    even_number(name)


def win():
    print('Correct!')


def lose(name, wrong_answer, correct_answer):
    print(
        f"'{wrong_answer}' is the wrong answer ;(. The correct answer was '{correct_answer}'.\n"
        f"Let's try again, {name}!")


def even_number(name):
    starting_string = 'Answer "yes" if the number is even, otherwise answer "no".'
    print(starting_string)
    wins = 0
    while wins < number_of_rounds(starting_string):
        number = random.randint(0, 100)
        print(f'Question: {number}')
        right_answer = 'yes' if number % 2 == 0 else 'no'
        user_answer = ask_user_answer()
        if user_answer not in ('yes', 'no'):
            lose(name, user_answer, right_answer)
            return
        elif user_answer == 'yes' and number % 2 == 0:
            win()
            wins += 1
        elif user_answer == 'no' and number % 2 != 0:
            win()
            wins += 1
        else:
            lose(name, user_answer, right_answer)
            return
    congratulations(name)
