import random 
# Задача №1
# Через цикл for посчитать сумму всех чисел в определённом диапазоне

def sumator(start,end):
    start = int(input('Введите начало диапазона -> '))
    end = int(input('Введите конец диапазона -> '))

    if start >= end:
        step = -1
    else:
        step = 1
    
    sum = 0

    for item in range(start,end,step):
        sum += item

    print(sum)

def mediana():

    list = [1,2,3,4,5,6]

    for item in range(1,25):
        list.append(random.randint(1,1000))

    count = 0
    sum = 0
    mediana = 0

    for item in list:
        count += 1
        sum += item
    
    mediana = sum / count
    print(mediana)

def main():
        while True:
             task = input('Выберете номер задачи(1-2) -> ')

             if task == 'q':
                  print('Выход из программы')
                  break
             
             if task == '1':
                start = int(input('Введите начало диапазона -> '))
                end = int(input('Введите конец диапазона -> '))

                sumator(start,end)
             elif task == '2':
                mediana()
             else:
                print('Неверный набор!')

if __name__ == '__main__':
    main()