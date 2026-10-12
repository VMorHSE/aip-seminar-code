# Открытие файла, w - (write) - запись, r (read) - чтение, a (append) - дозапись в конец

f = open('file.txt', 'w')

f.write('Первая строка\n')
f.write('Вторая строка\n')
f.close() # Закрытие файла, отображение изменений


f = open('file.txt', 'r')
s = f.read() # Читать всё (плохо)
s = f.readline() # Читать одну строку (лучше)
s = f.readlines() # Читать все строки в виде списка (плохо)
s = f.read(4) # Читать 4 символа (лучше)

# Управляющие последовательности
# Обозначют "непечатные символы" - какие-то манипуляции с текстом, которые не имеют представления в виде символов
# \<один символ>
# \n — перевод строки
# \t — TAB
# \' — '
# \" — "
# \\ — \

print('O\'Reily — "Some title"')
print('\\\\\n\t\'')

with open('file.txt', 'r') as f:
    # Обход файла как последовательности строк (идеально)
    for string in f:
       print(string)
       
# То, где Python ищет файл зависит от CWD - curent working directory - та папка, в которой стоит консоль в момент запуска

# raw-строки
path  = r'C:\new_folder\type.txt'
print(path)

# Задача: прочитать ряд чисел и вывести в файл тот же ряд делённый на сумму ряда


l_res_str = []
with open('file.txt', 'r') as f:
    t = f.readline()
    
    l_str = t.split(",")
    print(l_str)
    
    l = [int(n) for n in l_str]
    print(l)
    
    l_res = [n / sum(l) for n in l]
    print(l_res)
    
    l_res_str = [str(n) for n in l_res]
    

res = ",".join(l_res_str)

with open('file.txt', 'a') as f:
    f.write(res)
    
print(res)

x = 12
y = 2.5
z = True

# Хотим получить точно такую строку:
# "Длина равна 12, ширина равна 2.5, цвет True"

s = 'Длина равна ' + str(x) + ', ширина равна ' + str(y) + ', цвет ' + str(z)
print(s)

s = f'Длина равна {x}, ширина равна {y}, цвет {z}'

print(s)

 