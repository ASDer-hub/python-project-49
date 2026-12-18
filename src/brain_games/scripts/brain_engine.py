# Движок "Игр Разума"
import operator
import random

import prompt

# Количество раундов
number_of_rounds = 3


# Согласие с верным ответом
def win():
    print('Correct!')


# Поражение
def lose(name, wrong_answer, correct_answer):
    print(
        f"'{wrong_answer}' is the wrong answer ;(. The correct answer was '{correct_answer}'.\n"
        f"Let's try again, {name}!")


# Поздравление с победой
def congratulations(name):
    print(f'Congratulations, {name}!')


# Извлечение ответа пользователя
def ask_user_answer():
    answer = prompt.string('Your answer: ')
    return answer


# ИГРА "ЧЁТНОСТЬ"
def even_number(name):
    starting_string = 'Answer "yes" if the number is even, otherwise answer "no".'
    print(starting_string)
    wins = 0
    while wins < number_of_rounds:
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


# ИГРА "КАЛЬКУЛЯТОР"
def calculator(name):
    starting_string = 'What is the result of the expression?'
    print(starting_string)
    wins = 0
    operator_pool = {
        '+': operator.add,
        '-': operator.sub,
        '*': operator.mul,
    }
    while wins < number_of_rounds:
        first_operand = random.randint(0, 100)
        second_operand = random.randint(0, 100)
        op_sym = random.choice(list(operator_pool.keys()))
        expression = f'{first_operand} {op_sym} {second_operand}'
        print(f'Question: {expression}')
        right_answer = operator_pool[op_sym](first_operand, second_operand)
        user_answer = ask_user_answer()
        if user_answer == str(right_answer):
            win()
            wins += 1
        else:
            lose(name, user_answer, right_answer)
            return
    congratulations(name)


# ИГРА "НОД"

# Получалка правильного ответа для "НОДа"
def get_right_answer(a, b):
    for i in range((min(a, b)), 0, -1):
        if a % i == 0 and b % i == 0:
            return i


# Сама игра "НОД"
def gcd(name):
    starting_string = 'Find the greatest common divisor of given numbers.'
    print(starting_string)
    wins = 0
    while wins < number_of_rounds:
        first_number = random.randint(1, 100)   # ноль делится на любое число, начать с 1
        second_number = random.randint(1, 100)  # аналогично
        expression = f'{first_number} {second_number}'
        print(f'Question: {expression}')
        right_answer = get_right_answer(first_number, second_number)
        user_answer = ask_user_answer()
        if user_answer == str(right_answer):
            win()
            wins += 1
        else:
            lose(name, user_answer, right_answer)
            return
    congratulations(name)


# ПРОГРЕССИЯ
# Генератор прогрессий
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


# Собственно, сама игра "Прогрессия"
# Переименовал функцию в progression_game, так как линтер ругался на совпадение с именем переменной внутри неё
def progression_game(name):
    starting_string = 'What number is missing in the progression?'
    print(starting_string)
    wins = 0
    while wins < number_of_rounds:
        progression = progression_generator()
        missing_index = random.randint(0, len(progression) - 1)
        right_answer = str(progression[missing_index])
        progression[missing_index] = '..'
        print(f"Question: {' '.join(map(str, progression))}")
        user_answer = ask_user_answer()
        if user_answer == right_answer:
            win()
            wins += 1
        else:
            lose(name, user_answer, right_answer)
            return
    congratulations(name)


# ПРОСТЫЕ ЧИСЛА
# Проверка на статус простого числа
def prime_check(target_number):
    if target_number < 2:
        return False
    status = True
    for i in range(2, target_number // 2 + 1):
        if target_number % i == 0:
            status = False
            break
    return status


# Сама игрушка "Простые числа"
def prime(name):
    starting_string = 'Answer "yes" if given number is prime. Otherwise answer "no".'
    print(starting_string)
    wins = 0
    while wins < number_of_rounds:
        number = random.randint(0, 100)
        print(f'Question: {number!s}')
        right_answer = 'yes' if prime_check(number) else 'no'
        user_answer = ask_user_answer()
        if user_answer == str(right_answer):
            win()
            wins += 1
        else:
            lose(name, user_answer, right_answer)
            return
    congratulations(name)
