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
    first_operand = random.randint(0, 100)
    second_operand = random.randint(0, 100)
    op_sym = random.choice(list(operator_pool.keys()))
    expression = f'{first_operand} {op_sym} {second_operand}'
    question = (f'Question: {expression}')
    right_answer = str(operator_pool[op_sym](first_operand, second_operand))
    return question, right_answer
