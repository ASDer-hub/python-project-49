# ИГРА "ПРОГРЕССИЯ"
import operator
import random

DESCRIPTION = 'What number is missing in the progression?'


# Генератор прогрессий
def progression_generator():
    operator_pool = {
        '+': operator.add,
        '-': operator.sub,
    }
    # Выбор из пула операторов, фиксируем оператор один раз на прогрессию
    op_symbol = random.choice(list(operator_pool.keys()))
    op_func = operator_pool[op_symbol]
    # Генерация основных элементов прогрессии:
    # длина, начальный элемент, изменитель
    MAX_LENGTH = 10  # достаточно верхней границы, меньше 5 неинтересно
    MAX_CHANGE = 5  # максимальная величина "изменителя" чисел
    MIN_NUMBER = 1  # минимальный начальный член прогрессии
    MAX_NUMBER = 100  # максимальный начальный член прогрессии
    l_of_progression = random.randint(5, MAX_LENGTH)
    progression_list = [random.randint(MIN_NUMBER, MAX_NUMBER)]
    element_changer = random.randint(1, MAX_CHANGE)

    # Генерируем оставшиеся элементы, за вычетом первого
    for i in range(l_of_progression - 1):
        next_element = op_func(progression_list[i], element_changer)
        progression_list.append(next_element)
    return progression_list


# Собственно, сама игра "Прогрессия"
def progression_game():
    progression = progression_generator()
    missing_index = random.randint(0, len(progression) - 1)
    right_answer = str(progression[missing_index])
    progression[missing_index] = '..'
    question = (f"Question: {' '.join(map(str, progression))}")
    return question, right_answer
