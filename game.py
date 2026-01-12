import random
import sys

class ScoreBoard:  #Класс для отслеживания, отображения и сохранения счета игры
    def __init__(self):
        self.user_wins = 0
        self.computer_wins = 0
        self.draws = 0

    def update_score(self, result): # Функция обновления счетчиков на основе результата раунда
        if result == "Вы победили!":
            self.user_wins += 1
        elif result == "Компьютер победил!":
            self.computer_wins += 1
        else:
            self.draws += 1

    def display_score(self): # Функция вывода текущего счета
        print(f"--- ТЕКУЩИЙ СЧЕТ ---")
        print(f"Игрок: {self.user_wins} | Компьютер: {self.computer_wins} | Ничьи: {self.draws}")
        print("--------------------")

    def save_to_file(self): # Функция сохранения результатов в файл results.txt
        try:
            with open("/Users/alexanderskiba/Documents/Python/Git/rock_paper_scissors/results.txt", "a", encoding="utf-8") as file:
                file.write(f"Игра завершена. Игрок: {self.user_wins}, Компьютер: {self.computer_wins}, Ничьи: {self.draws}\n")
            print("Результаты успешно сохранены в файл results.txt")
        except Exception as e:
            print(f"Ошибка при сохранении файла: {e}")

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
    scoreboard = ScoreBoard()

    while True:
        user_choice = get_user_choice()
        comp_choice = get_comp_choice()
        print(f"\nВаш выбор: {user_choice}")
        print(f"Выбор компьютера: {comp_choice}")
        result = winner(user_choice, comp_choice)
        print(f"Результат: {result}\n")

        # Обновление и показ счета
        scoreboard.update_score(result)
        scoreboard.display_score()
        
        # Возможность продолжить игру
        play_again = input("Хотите сыграть еще раз? (да/нет): ").lower()
        if play_again != 'да':
            # Перед выходом сохраняем результат
            scoreboard.save_to_file()
            print("Игра завершена. До свидания!")
            break

if __name__ == "__main__":
    play_game()