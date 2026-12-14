# Прогрессия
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
    progression(name)


def progression_generator():
    operator_pool = {
        '+': operator.add,
        '-': operator.sub,
    }
    # Выбор из пула операторов, фиксируем оператор один раз на прогрессию
    op_symbol = random.choice(list(operator_pool.keys()))
    op_func = operator_pool[op_symbol]
    # Генерация основных элементов прогрессии: длина, начальный элемент, изменитель
    l_of_progression = random.randint(5, 10)
    progression_list = [random.randint(1, 100)]
    element_changer = random.randint(1, 5)

    # Генерируем оставшиеся элементы, за вычетом первого
    for i in range(l_of_progression - 1):
        next_element = op_func(progression_list[i], element_changer)
        progression_list.append(next_element)
    return progression_list


def progression(name):
    starting_string = 'What number is missing in the progression?'
    print(starting_string)
    wins = 0
    while wins < number_of_rounds(starting_string):
        progression = progression_generator()
        missing_index = random.randint(0, len(progression) - 1)
        right_answer = str(progression[missing_index])
        progression[missing_index] = '..'
        print('Question: ' + ' '.join(map(str, progression)))
        user_answer = ask_user_answer()
        if user_answer == right_answer:
            print('Correct!')
            wins += 1
        else:
            print(f"'{user_answer}' is the wrong answer ;(. The correct answer was '{right_answer}'.\n"
                  f"Let's try again, {name}!")
            return
    congratulations(name)
