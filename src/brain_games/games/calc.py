# ИГРА "КАЛЬКУЛЯТОР"
import operator
import random

DESCRIPTION = 'What is the result of the expression?'


def calculator():
    operator_pool = {
        '+': operator.add,
        '-': operator.sub,
        '*': operator.mul,
    }
    # мин. и макс. для операндов
    MIN, MAX = 1, 100
    first_oper, second_oper = [random.randint(MIN, MAX) for _ in range(2)]
    op_sym = random.choice(list(operator_pool.keys()))
    expression = f'{first_oper} {op_sym} {second_oper}'
    question = (f'Question: {expression}')
    right_answer = str(operator_pool[op_sym](first_oper, second_oper))
    return question, right_answer
