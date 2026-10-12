# Открытие файла, режимы открытия: w (write) - запись, r (read) - чтение, a (append) - дозапись в конец файла

f = open('file.txt', 'w')
f.write('qwerty\n')
f.write('zxcvb\n')

# Управляющие последовательности - символы, манипулирующие внешним видом текста:
# \<символ(ы)>
# \n - перевод строки
# \t - TAB
# \' - '
# \" - "
# \\ - \

s = 'O\'Reily — "Some title"'
path = "C:\\Windows"

# raw-строки - интерпретация управляющих последовательностей отключена
path  = r"C:\new_folder\time.txt"
print(path)

# работа с файлом:


f = open("file.txt", 'w') # файл очищен
>>> f.write('text')
4
>>> f.writelines(['t1\n', 't2\n', 't3\n'])
>>> f.close() # Фактическая запись в файл производится только на этом моменте
>>> f = open("file.txt", 'r')
>>> f.read() # читает всё - плохо
'textt1\nt2\nt3\n'
>>> f.read()
''
>>> f.close()
>>> f = open("file.txt")
>>> f.read(1) # читает немного - лучше
't'
>>> f.read(2)
'ex'
>>> f.read(3)
'tt1'
>>> f.seek(0) # Сброс "курсора" в позицию 0
0
>>> f.read()
'textt1\nt2\nt3\n'
>>> f.seek(0)
0
>>> f.readline() # читает 1 строку в т.ч. \n - лучше
'textt1\n'
>>> f.readline()
't2\n'
>>> f.seek(0)
0
>>> f.readlines() # читает всё - плохо
['textt1\n', 't2\n', 't3\n']


with open('file.txt') as f:
    for line in f: # наилучший способ чтения файла
        print(line)
        
# Для запуска важно значение CWD - curent working directory - та папка, в которой стоит консоль при запуске скрипта
        
# Задача: дан файл с вещ числами через запятую
# Нужно: в тот же файл вывести строку с квадратами этих чисел

with open('file.txt', 'r') as f:
    line = f.readline().rstrip()
l = line.split(',')
print(l)
l = [float(el) for el in l]
print(l)
l = [el ** 2 for el in l]
print(l)
l = [str(el) for el in l]
print(l)
s = ','.join(l)
with open('file.txt', 'a') as f:
    f.write(s)


x = 132
y = 1.598
z = False

# Хотим строку следующего вида:
#                                x                        y                    z
#                                ↓                        ↓                    ↓
# "В первой переменной значение 132, во второй значение 1.598, а в третьей — False"

s = 'В первой переменной значение ' + str(x) + ', во второй значение ' + str(y) + ', а в третьей — ' + str(z)
print(s)

s = f'В первой переменной значение {x}, во второй значение {y}, а в третьей — {z}'
print(s)

