with open('matrix1.txt', 'r') as f:
    mat1 =[]
    for line in f:
        m1 = line.split()
        m1 = [float(k) for k in m1]
        mat1.append(m1)
with open('matrix2.txt', 'r') as h:
    mat2 =[]
    for line in h:
        m2 = line.split()
        m2 = [float(k) for k in m2]
        mat2.append(m2)
mat3 = []

for i in range(len(mat1)):
    st = []
    for j in range(len(mat1[0])):
        st.append(mat1[i][j] + mat2[i][j])
    mat3.append(st)

with open('matrix3.txt', 'a') as f:
    for row in mat3:
        p = [str(r)for r in row]
        p = ' '.join(p)
        f.write(p + '\n')
        
        
class Student:
    def initialize(self, name, grade, marks):
        self.name = name
        self.grade = grade
        self.marks = marks
    def get_av_marks(self):
        return sum(self.marks) / len(self.marks)
        
        
# Ввести данные о студентах из файла students.txt и создать на их основе переменные класса Student (список)
# Вывести таблицу студентов в формате:
# Имя   Курс    Средняя оценка

with open('students.txt', 'r') as f:
    student = Student()
    for line in f:
        st = [el for el in line.split('; ')]
        marks = [int(el) for el in st[-1].split(', ')]
        name = st[0]
        grade = st[1]
        student.initialize(name, grade, marks)
        avg_marks = student.get_av_marks()
        print(f'{student.name}\t{student.grade}\t{avg_marks}')
        
        
        
        


        
        

        
        
        