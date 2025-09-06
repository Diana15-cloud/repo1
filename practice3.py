# # Задача №1
# # Пользователь вводит чило, обозначающее текущее время.
# # Нужно определить, какое время суток в данный момент.

# var = int(input("Введите текущее время в часах (1 - 24) -> "))

# if(var<=1 and var>24):
#     if(var >= 6 and var < 12):
#         print("Сейчас утро")
#     elif(var >= 12 and var < 18):
#         print("Сейчас день")
#     elif(var >= 18 and var < 24):
#         print("Сейчас вечер")
#     else:
#         print("Сейчас ночь")
# else:
#     print("Некорректный ввод")

#Задача №2
#Пользователь вводит произвольное число
#Нужно определить, число больше 100 или меньше 50

number = int(input("Введите число от 1 до 150 -> "))

poltos = 50
sotka = 100

if(number < poltos):
    print(f"Chislo {number} menshe {poltos}")
elif(number > sotka):
    print(f"Chislo {number} bolshe {sotka}")
elif(number > poltos and number < sotka):
    print(f"Chislo {number} bolshe {poltos} and menshe {sotka}")
elif(number == poltos):
    print(f"Chislo ravno {poltos}")
else:
    print(f"Chislo ravno {sotka}")

    