#Задача №1
#Найти среднее арифметическое всех элементов двумерной матрицы
def task1(matrix):
    average = 0
    count = 0 
    total = 0
    for list in matrix:
        for element in list:
            count += 1
            total += element
    return total / count

#Задача №2
#Найти в списке студента с наилучшей средней оценкой
def task2(name, marks):
    total = 0
    count = 0
    listik = []

    for list in marks:
        for mark in list:
            count += 1
            total += mark
        average = total / count
        listik.append(average)
    index = 0
    maxim = listik[index]  

    for element in listik:
        count += 0
        if element > maxim:
            maxim = element
            index = count
        else:
            continue

    student = name[index]

    return student, maxim

def main():
    matrix = [[1,2,3,4],[5,66,7,8],[5,88,7,9]]
    average = task1(matrix)
    print(int(average))

    name = ['Алина','Марк','Евгений']
    marks = [[5,5,4,5,5,4],[4,3,4,4,3],[2,2,5,4,5]]
    print(task2(name, marks))

if __name__ == "__main__":
    main()

#Задача №3
#Найти общие элементы в двух двумерных матрицах