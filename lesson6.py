#Задача №1
#вывести на экран таблицу умножения до 50

def table():
    list = [1,2,3,4,5,6,7,8,9]

    total = 0

    for item in list:
        for element in list:
            total = item * element
            if total <= 50:
                print(f"{item} * {element} = {total}")
        print()

#Задача №2
#Найти все числа в каждом подсписке, удолетвряющие условия:
#1. Все чётные числа
#2. Все нечётные числа
#3. Числа, которые нацело делятся на определённые числа

def sublist():
    listik = [
        [1,2,3,4,5],
        [2,6,4,5,],
        [5,6,777,8],
        [5,6,7,8]
    ]
    while True:
        choice = input('Выберите условие -> ')

        if (choice == '1'):
            for item in listik:
                for number in item:
                    if number % 2 == 0:
                        print(number)
        elif (choice == '2'):
            for item in listik:
                for number in item:
                    if number % 2 != 0:
                        print(number)

        elif (choice == '3'):
            num = int(input('Введите целое число -> '))
            count = 0

            for item in listik:
                for number in item:
                    if number % num == 0:
                        print(number)

            if count == 0:
                print(f"Числа, которое нацело делится на {num} нет в списке!")
        else:
            print('Неверное условие!')   
        if (choice == 'q'):
            print('Выход из программы')  
            break        
                
def main():
    sublist()
if __name__ == "__main__":
    main()
    