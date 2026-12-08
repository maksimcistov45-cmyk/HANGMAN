import os
import random

def clear():
    os.system("clear")

def game():
    word = random.choice(["тест", "кот", "питон", "вайб", "код"])
    word_secure = ["_"] * len(word)
    counter = 6
    used = []

    while counter > 0 and "_" in word_secure:
        clear()
        print(f"Осталось {counter} попыток.")
        print(' '.join(word_secure))
        letter = input("Введите букву: ").lower()

        if letter in used:
            print("Уже было")
            input("Enter...")
            continue
        used.append(letter)

        if letter in word:
            for i in range(len(word)):
                if word[i] == letter:
                    word_secure[i] = letter
        else:
            counter -= 1

    clear()
    if "_" not in word_secure:
        print(f"Победа! Загаданное слово: {word}")
    else:
        print("Вас вздёрнули на рее!")

game()