with open('data.txt') as f:
	l = []
	for st in f:
		l.append([int(u) for u in st.split(',')])
	for j in range(len(l[0])):
		sm = 0
		for i in range(len(l)):
			sm += l[i][j]
		print(sm/len(l), end = ' ')

class Student:
	def initialize(self, name, age, marks):
		self.name = name
		self.age = age
		self.marks = marks
		
	def get_num_bad(self):
		return sum([mark < 4 for mark in self.marks])
	
	
# Есть класс студента с методом подсчёта кол-ва неуд оценок
# В файле students.txt описан ряд студентов
# Нужно: вывести в файл students_table.txt таблицу формата:
# Имя	Возраст	Кол-во неуд оценок
res = []
with open('students.txt', 'r') as f:
	
	for st in f:
		student = st.split(':')
		name_st = student[0]
		age_st = student[1]
		marks_st = student[2]
		marks_st1 = marks_st.split(',')
		marks_st2 = [int(x) for x in marks_st1]
		x = Student()
		x.initialize(name_st, age_st, marks_st2)
		res.append(x)
		
with open ('students_table.txt', 'w') as f:
	for n in res:
		f.write(f'{n.name}\t{n.age}\t{n.get_num_bad()}\n')
		

# В файлах vector1.vec и vector2.vec записаны чиловые векторы (числа через пробел)
# Вывести в консоль скалярное произведение этих векторов

with open("vector1.vec") as vec1, open("vector2.vec") as vec2:
	vec1_cords = [float(cordinate) for cordinate in vec1.read().split(" ")]
	vec2_cords = [float(cordinate) for cordinate in vec2.read().split(" ")]
	
	res = 0
	
	for i in range(len(vec1_cords)):
		mult = vec1_cords[i] * vec2_cords[i]
		res += mult
	
print(res)
	
		
		





		