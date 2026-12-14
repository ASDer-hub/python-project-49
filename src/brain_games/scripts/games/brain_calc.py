# калькулятор
import operator
import random

from brain_games import cli
from brain_games.scripts.brain_games import (
    ask_user_answer,
    congratulations,
    number_of_rounds,
)


def main():
    name = cli.welcome_user()
    calculator(name)


def calculator(name):
    starting_string = 'What is the result of the expression?'
    print(starting_string)
    wins = 0
    operator_pool = {
        '+': operator.add,
        '-': operator.sub,
        '*': operator.mul,
    }
    while wins < number_of_rounds(starting_string):
        first_operand = random.randint(0, 100)
        second_operand = random.randint(0, 100)
        op_sym = random.choice(list(operator_pool.keys()))
        expression = f'{first_operand} {op_sym} {second_operand}'
        print('Question: ' + expression)
        right_answer = operator_pool[op_sym](first_operand, second_operand)
        user_answer = ask_user_answer()
        if user_answer == str(right_answer):
            print('Correct!')
            wins += 1
        else:
            print(f"'{user_answer}' is the wrong answer ;(. The correct answer was '{right_answer}'.\n"
                  f"Let's try again, {name}!")
            return
    congratulations(name)
