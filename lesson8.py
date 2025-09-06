import random

def task1(matrix1,matrix2):
    currentium = 0
    result = []

    for sublist1 in matrix1:
        for item1 in sublist1:
            currentium = item1

            for sublist2 in matrix2:
                for item2 in sublist2:
                    if currentium == item2:
                        result.append(currentium)
                    else:
                        continue
    return result

def task2(letters):
    numbers = []
    result = []

    for i in range(1,10):
        numbers.append(random.randint(1,10))
    num = int(N / 2)

    for item in range(1, N + 1):
        result.append (str(random.choice(letters))+ str(random.choice(numbers)))

    return result

def main():
    matrix1 = [
        [1,2,3],
        [4,5,6],
        [7,8,9]
    ]
    matrix2 = [
        [1,4,5,6],
        [78,9,6,5],
        [6,4,5,8],
        [5,5,7,8]
    ],

    print(task1(matrix1,matrix2))

    letters = ['a','b','c','d',]

    N = int(input('Введите длину пароля -> '))
    print(task2(letters,N))

if __name__ == "__main__":
    main()
