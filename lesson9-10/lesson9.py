import os

def task1(fileName):
    with open(fileName,'a+', encoding='utf-8') as file1:
       for i in range(1,5):
        file1.write("Новая строка! \n")

        file1.seek(0)

        print(file1.read())
def task2(a,b,operation, fileName):
    with open(fileName, 'w+', encoding='utf-8') as file2:
        if operation == '+':
            file2.write(f"Результат операции {a} {operation} {b}: {a+b}")
        elif operation == '-':
            file2.write(f"Результат операции {a} {operation} {b}: {a-b}")
        elif operation == '*':
            file2.write(f"Результат операции {a} {operation} {b}: {a*b}")
        elif operation == '/':
            file2.write(f"Результат операции {a} {operation} {b}: {a/b}")
        else:
            print("Введена некорректная операция!")

def main():
    task1('lesson9-10/task1.txt')

    a = float(input("Введите число 1 -> "))
    b = float(input("Введите число 2 -> "))
    operation = input("Введите операцию (+,-,*,/) ->")

    cataloglist = os.listdir()
    print(cataloglist)

    for item in cataloglist:
        if item == 'lesson7-8':
            path = item

    path = path + '/math.txt'

    task2(a,b,operation,path)

if __name__ == "__main__":
    main()