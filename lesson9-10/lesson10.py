class student:
    name = ""
    number = ""
    age = 0

    def __init__(self,name1,number1,age1):
        self.name = name1
        self.number = number1
        self.age = age1

    def setAttr(self, Name1, number1, age1):
        self.name = name1
        self.number = number1
        self.age = age1

    def setAttr(self, newName, newNumber, newAge):
        self.name = newName
        self.number = newNumber
        self.age = newAge

    def getName(self):
        return self.name

    def getNumber(self):
        return self.number

    def getAge(self):
        return self.age

    def printAllInfo(self):
        print(f"Имя: {self.name}, \nНомер: {self.number}, \nВозраст: {self.age}")
    
    def saveToFile(self, fileName):
        try:
            with open(fileName, 'w', encoding='utf-8') as file:
                file.write(f"Имя : {self.name}\n")
                file.write(f"Номер : {self.number}\n")
                file.write(f"Возраст : {self.age}\n")
        finally:
            print(f"Информация успешно сохранена в файл {fileName}!")

    @staticmethod
    def readFromFile(fileName):
        try:
            with open(fileName, 'r', encoding='utf-8') as file:
                fileData = file.read()
                return fileData
        except FileNotFoundError:
            return f"Файл {fileName} не найден!"

def task1():
    Ivan = student("Ivan", 123, 18)
    Ivan.printAllInfo()
    
    Ivan.setAttr("Олег", 400, 23)
    Ivan.printAllInfo()
    print()

    Sveta = student("Sveta", 890, 20)
    Sveta.printAllInfo()

    Sveta.setAttr("Елена", 88, 13)
    Sveta.printAllInfo()
    print()
def task2():
    Ivan = student("Николай", 11, 20)
    Ivan.saveToFile("lesson9-10/student_info.txt")


def main():
    task2()

if __name__ == "__main__":
    main()