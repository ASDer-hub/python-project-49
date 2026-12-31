# ДВИЖОК "Игр Разума"
import prompt

# Импорт доступных движку игр


# Приветствие
def greetings():
    print("Welcome to the Brain Games!")


# Запрос имени пользователя
def welcome_user():
    name = prompt.string('May I have your name? ')
    print(f"Hello, {name}!")
    return name


# Количество раундов
NUMBER_OF_ROUNDS = 3


# Согласие с верным ответом
def win():
    print('Correct!')


# Поражение
def lose(name, wrong_answer, correct_answer):
    print(
        f"'{wrong_answer}' is the wrong answer ;(. "
        f"The correct answer was '{correct_answer}'.\n"
        f"Let's try again, {name}!")


# Поздравление с победой
def congratulations(name):
    print(f'Congratulations, {name}!')


# Извлечение ответа пользователя
def ask_user_answer():
    answer = prompt.string('Your answer: ')
    return answer


# Основная функция движка
def play(starting_string, game_type):
    greetings()
    name = welcome_user()
    print(starting_string)
    i = 0
    while i < NUMBER_OF_ROUNDS:
        question, right_answer = game_type()
        print(question)
        user_answer = ask_user_answer()
        if user_answer == right_answer:
            win()
            i += 1
        else:
            lose(name, user_answer, right_answer)
            return
    congratulations(name)
