class StudentRecord:
    def __init__(self, student_name):
        self.student_name = student_name
        self._grades = []  # Private attribute

    def add_grade(self, grade):
        self._grades.append(grade)

    def get_grades(self):
        return self._grades

record = StudentRecord("Juan")
record.add_grade(92)
record.add_grade(88)
record.add_grade(95)
print(f"{record.student_name}'s Grades:", record.get_grades())