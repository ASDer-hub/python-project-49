# ИГРА "НОД"
import random

DESCRIPTION = 'Find the greatest common divisor of given numbers.'


# Получалка правильного ответа для "НОДа"
def get_right_answer(a, b):
    for i in range((min(a, b)), 0, -1):
        if a % i == 0 and b % i == 0:
            return i


# Сама игра "НОД"
def gcd():
    first_number = random.randint(1, 100)
    second_number = random.randint(1, 100)
    expression = f'{first_number} {second_number}'
    question = (f'Question: {expression}')
    right_answer = str(get_right_answer(first_number, second_number))
    return question, right_answer
