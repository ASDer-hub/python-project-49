# ИГРА "ЧЁТНОСТЬ"
import random

DESCRIPTION = 'Answer "yes" if the number is even, otherwise answer "no".'


def even_number():
    # мин. и макс для чётности
    MIN_NUMBER = 0
    MAX_NUMBER = 100
    number = random.randint(MIN_NUMBER, MAX_NUMBER)
    question = f'Question: {number}'
    right_answer = 'yes' if number % 2 == 0 else 'no'
    return question, right_answer
