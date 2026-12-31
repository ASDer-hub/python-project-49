# ИГРА "НОД"
import random

DESCRIPTION = 'Find the greatest common divisor of given numbers.'


# Получалка правильного ответа для "НОДа"
def get_right_answer(first_num, second_num):
    for i in range((min(first_num, second_num)), 0, -1):
        if first_num % i == 0 and second_num % i == 0:
            return i


# Сама игра "НОД"
def gcd():
    # границы допустимых значений
    MIN, MAX = 1, 100
    first_number, second_number = [random.randint(MIN, MAX) for _ in range(2)]
    expression = f'{first_number} {second_number}'
    question = (f'Question: {expression}')
    right_answer = str(get_right_answer(first_number, second_number))
    return question, right_answer
