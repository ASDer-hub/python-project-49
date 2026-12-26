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
    l_of_progression = random.randint(5, 10)
    progression_list = [random.randint(1, 100)]
    element_changer = random.randint(1, 5)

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
