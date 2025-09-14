# Задача №1
# Написать игру "Угадай число" с подсказками
# Пользователь вводит число, пока не угадает загаданное


# import random

# secret_number = random.randint(1,50)
# guess = None
# attempts = 0

# while (guess != secret_number or attempts >= random.randint(5,10)):
#     guess = int(input("Введите загаданное число -> "))
#     attempts += 1 

#     if(attempts > 5):
#         break

#     if(attempts >= 100):
#         print("Вы проиграли!")
#         break

#     if(guess < secret_number): 
#         print("Загаданное число больше!")
#     elif(guess > secret_number):
#         print("Загаданное число меньше!")
#     else:
#         print(f"Вы отгадали число за {attempts} попыток")
#         print(f"Загаданное число -> {secret_number}")
#         break

# Задача №2
# Написать игру "Камень, ножницы, бумага"

import random

list = ['камень','ножницы','бумага']

while True:
    user_choice = input("Выберите камень,ножницы,бумага -> ")

    if(user_choice == "q"):
        print("Выход.")
        break

    comp_choise = random.choice(list)

    if(user_choice == comp_choise):
        print("Ничья!")
    elif(user_choice == 'бумага' and comp_choise == 'камень') or \
        (user_choice == 'камень' and comp_choise == 'ножницы') or \
        (user_choice == 'ножницы' and comp_choise == 'бумага'):
        print("Вы выиграли!")
    else:
        print("Вы проиграли!")

        