 # стандартная инициализация
spisok = [1,2,3,4,78]
kortezh = ('1',2,4,89)
mnozhestvo = {12,14,888,0}

print(spisok,'\n',kortezh,'\n',mnozhestvo)
# print(spisok[1])
#print(kortezh[2])
#print(list(mnozhestvo[3])
spisok2 = [1,[1,2,3,4], mnozhestvo, spisok]
kortezh2 = tuple([34,17,set([12987,*kortezh])]),'symbol'
dict1 = {
    1:100,
    2:200,
    3: 300,
    4:"string",
    tuple(spisok): set(['строка','слово','python',1])

}
var = input('Введите значение')
dict1['ключ'] = var
print(dict1['ключ'])

dict1 = {
    123:67,
    'hellow world!':12
}

print(dict1['hellow world!'])

