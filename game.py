import random
import sys

def get_comp_choice(): # Функция хода компьютера
    choices = ['камень', 'ножницы', 'бумага']
    return random.choice(choices) # cлучайный выбор из 'камень', 'ножницы', 'бумага'.

def get_user_choice(): # Функция хода пользователя
    while True:
        user_input = input("Введите ваш выбор (камень, ножницы, бумага) или 'выход' для завершения игры: ").lower()
        if user_input == 'выход':
            print("Игра завершена. До свидания!")
            sys.exit() # Выход из программы
        if user_input in ['камень', 'ножницы', 'бумага']:
            return user_input
        else:
            print("Некорректный ввод. Пожалуйста, введите 'камень', 'ножницы', 'бумага' или 'выход'.")

def winner(user_choice, comp_choice): # Функция определения победителя.

    if user_choice == comp_choice:
        return "Ничья!"
    
    # Правила победы
    winning_combinations = {
        'камень': 'ножницы',
        'ножницы': 'бумага',
        'бумага': 'камень'
    }

    if winning_combinations[user_choice] == comp_choice:
        return "Вы победили!"
    else:
        return "Компьютер победил!"

def play_game(): # Основной игровой цикл

    print("Добро пожаловать в игру Камень, ножницы, бумага!")
    while True:
        user_choice = get_user_choice()
        comp_choice = get_comp_choice()
        print(f"\nВаш выбор: {user_choice}")
        print(f"Выбор компьютера: {comp_choice}")
        result = winner(user_choice, comp_choice)
        print(f"Результат: {result}\n")
        
        # Возможность продолжить игру
        play_again = input("Хотите сыграть еще раз? (да/нет): ").lower()
        if play_again != 'да':
            print("Игра завершена. До свидания!")
            break

if __name__ == "__main__":
    play_game()