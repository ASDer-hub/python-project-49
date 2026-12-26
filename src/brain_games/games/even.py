# ИГРА "ЧЁТНОСТЬ"
import random

DESCRIPTION = 'Answer "yes" if the number is even, otherwise answer "no".'


def even_number():
    number = random.randint(0, 100)
    question = f'Question: {number}'
    right_answer = 'yes' if number % 2 == 0 else 'no'
    return question, right_answer
