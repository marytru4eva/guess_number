import random


def guess_the_number():
    number = random.randint(1, 100)
    print("Угадай число от 1 до 100!")

    while True:
        try:
            guess = int(input("Твое предположение: "))
            if guess < number:
                print("Больше!")
            elif guess > number:
                print("Меньше!")
            else:
                print("Поздравляю! Ты угадал!")
                break
        except ValueError:
            print("Введи число!")


if __name__ == "__main__":
    guess_the_number()
# This is a simple guess the number game
