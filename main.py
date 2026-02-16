from unicodedata import name

class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecture(self, lecturer, course, grade):
        if isinstance(lecturer, Lecturer) and course in self.courses_in_progress and course in lecturer.courses_attached:
            if 1 <= grade <=10:
                if course in lecturer.grades:
                    lecturer.grades[course].append(grade)
                else:
                    lecturer.grades[course] = [grade]
                return None
            return 'Ошибка'
        else:
            return 'Ошибка'

    def _get_average_hw(self):
        if not self.grades:
            return 0.0

        total_grades = []
        for grades_list in self.grades.values():
            total_grades.extend(grades_list)

        if not total_grades:
            return 0.0

        return sum(total_grades) / len(total_grades)

    def __str__(self):
        average_hw = self._get_average_hw()
        courses_in_progress = ', '.join(self.courses_in_progress)
        finished_courses = ', '.join(self.finished_courses)

        return (f'Имя: {self.name}\n'
                f'Фамилия: {self.surname}\n'
                f'Средняя оценка за домашние задания: {average_hw}\n'
                f'Курсы в процессе изучения: {courses_in_progress}\n'
                f'Завершенные курсы: {finished_courses}')

    def __lt__(self, other):
        if isinstance(other, Student):
            return self._get_average_hw() < other._get_average_hw()
        else:
            raise TypeError('Сравнение разных типов не поддерживается')

    def __eq__(self, other):
        if isinstance(other, Student):
            return self._get_average_hw() == other._get_average_hw()
        else:
            raise TypeError('Сравнение разных типов не поддерживается')

    def __le__(self, other):
        if isinstance(other, Student):
            return self._get_average_hw() <= other._get_average_hw()
        else:
            raise TypeError('Сравнение разных типов не поддерживается')

    def __ne__(self, other):
        if isinstance(other, Student):
            return self._get_average_hw() != other._get_average_hw()
        else:
            raise TypeError('Сравнение разных типов не поддерживается')

    def __gt__(self, other):
        if isinstance(other, Student):
            return self._get_average_hw() > other._get_average_hw()
        else:
            raise TypeError('Сравнение разных типов не поддерживается')

    def __ge__(self, other):
        if isinstance(other, Student):
            return self._get_average_hw() >= other._get_average_hw()
        else:
            raise TypeError('Сравнение разных типов не поддерживается')


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def _get_average_grade(self):
        if not self.grades:
            return 0.0

        total_grades = []
        for grades_list in self.grades.values():
            total_grades.extend(grades_list)

        if not total_grades:
            return 0.0

        return sum(total_grades) / len(total_grades)

    def __str__(self):
        average_grade = self._get_average_grade()
        return (f'Имя: {self.name}\n'
                f'Фамилия: {self.surname}\n'
                f'Средняя оценка за лекции: {average_grade}')

    def __lt__(self, other):
        if isinstance(other, Lecturer):
            return self._get_average_grade() < other._get_average_grade()
        else:
            raise TypeError('Сравнение разных типов не поддерживается')

    def __eq__(self, other):
        if isinstance(other, Lecturer):
            return self._get_average_grade() == other._get_average_grade()
        else:
            raise TypeError('Сравнение разных типов не поддерживается')

    def __le__(self, other):
        if isinstance(other, Lecturer):
            return self._get_average_grade() <= other._get_average_grade()
        else:
            raise TypeError('Сравнение разных типов не поддерживается')

    def __ne__(self, other):
        if isinstance(other, Lecturer):
            return self._get_average_grade() != other._get_average_grade()
        else:
            raise TypeError('Сравнение разных типов не поддерживается')

    def __gt__(self, other):
        if isinstance(other, Lecturer):
            return self._get_average_grade() > other._get_average_grade()
        else:
            raise TypeError('Сравнение разных типов не поддерживается')

    def __ge__(self, other):
        if isinstance(other, Lecturer):
            return self._get_average_grade() >= other._get_average_grade()
        else:
            raise TypeError('Сравнение разных типов не поддерживается')


class Reviewer(Mentor):
    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course].append(grade)
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'

    def __str__(self):
        return (f'Имя: {self.name}\n'
                f'Фамилия: {self.surname}')

# Создаю студентов
student1 = Student('Ольга', 'Алёхина', 'Ж')
student2 = Student('Иван', 'Смирнов', 'М')

# Создаю лекторов
lecturer1 = Lecturer('Иван', 'Иванов')
lecturer2 = Lecturer('Мария', 'Петрова')

# Создаю проверяющих
reviewer1 = Reviewer('Пётр', 'Петров')
reviewer2 = Reviewer('Анна', 'Сидорова')

# Добавляю курсы
student1.courses_in_progress += ['Python']
student2.courses_in_progress += ['Python']

lecturer1.courses_attached += ['Python']
lecturer2.courses_attached += ['Python']

reviewer1.courses_attached += ['Python']
reviewer2.courses_attached += ['Python']

# Добавляю оценки студентам
reviewer1.rate_hw(student1, 'Python', 9)
reviewer1.rate_hw(student2, 'Python', 7)
reviewer2.rate_hw(student1, 'Python', 10)

# Добавляю оценки лекторам
student1.rate_lecture(lecturer1, 'Python', 8)
student2.rate_lecture(lecturer1, 'Python', 9)
student1.rate_lecture(lecturer2, 'Python', 10)

# Проверяю вывод
print(student1)
print()
print(lecturer1)
print()
print(reviewer1)

# Проверяю сравнение
print(student1 > student2)
print(lecturer1 > lecturer2)

# Средняя оценка студентов
def average_student_grade(students_list, course_name):
    total_grades = []
    for student in students_list:
        if course_name in student.grades:
            total_grades.extend(student.grades[course_name])
    if not total_grades:
        return 0.0
    return round(sum(total_grades) / len(total_grades), 2)

# Средняя оценка лекторов
def average_lecturer_grade(lecturers_list, course_name):
    total_grades = []
    for lecturer in lecturers_list:
        if course_name in lecturer.grades:
            total_grades.extend(lecturer.grades[course_name])
    if not total_grades:
        return 0.0
    return round(sum(total_grades) / len(total_grades), 2)

print(f"Средняя оценка студентов по Python: {average_student_grade([student1, student2], 'Python')}")
print(f"Средняя оценка лекторов по Python: {average_lecturer_grade([lecturer1, lecturer2], 'Python')}")
