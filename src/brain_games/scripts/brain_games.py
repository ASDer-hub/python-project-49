# Здесь хранятся общие функции для всего проекта и первая точка входа с чисто приветствием
import prompt

from brain_games.cli import welcome_user


# Функция приветствия
def greetings():
    print("Welcome to the Brain Games!")


# Функция поздравления с победой
def congratulations(name):
    print(f'Congratulations, {name}!')


# Функция извлечения ответа пользователя
def ask_user_answer():
    answer = prompt.string('Your answer: ')
    return answer


# Функция, определяющая максимальное количество раундов исходя из содержания в переменной starting_string
# создана для отработки match / case, возможного изменения числа раундов в зависимости от типа игры
def number_of_rounds(quest):
    wins = 0
    match quest:
        case 'Answer "yes" if the number is even, otherwise answer "no".':
            wins = 3
        case 'What is the result of the expression?':
            wins = 3
        case 'Find the greatest common divisor of given numbers.':
            wins = 3
        case 'What number is missing in the progression?':
            wins = 3
        case 'Answer "yes" if given number is prime. Otherwise answer "no".':
            wins = 3
    return wins


def main():
    greetings()
    welcome_user()
