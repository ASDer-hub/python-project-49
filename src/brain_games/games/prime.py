# ИГРА "ПРОСТЫЕ ЧИСЛА"
import math
import random

DESCRIPTION = 'Answer "yes" if given number is prime. Otherwise answer "no".'


# Проверка на статус простого числа
# Оптимизирован prime_check: чётные числа - уже не простые (кроме 2),
# проверка до кв. корня
def prime_check(target_number):
    match target_number:
        case n if n < 2:
            return False
        case 2:
            return True
        case n if n % 2 == 0:
            return False
        case _:
            for i in range(3, math.isqrt(target_number) + 1, 2):
                if target_number % i == 0:
                    return False
            return True


# Сама игрушка "Простые числа"
def prime():
    number = random.randint(0, 100)
    question = f'Question: {number!s}'
    right_answer = 'yes' if prime_check(number) else 'no'
    return question, right_answer
