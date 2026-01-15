""""""''"""
student1_name = ("John")
student1_grade = ("1.25")
student1_program = ("BSME")

student2_name = ("Janelle")
student2_grade = ("1.50")
student2_program = ("BSCE")

student3_name = ("Hance")
student3_grade = ("1.75")
student3_program = ("BSapMath")


def print_student_info(name, grade, program):
    print(f"{name} grade: {grade} course: {program}")

#print_student_info(student1_name, student1_grade, student1_program)
#print_student_info(student2_name, student2_grade, student2_program)
#print_student_info(student3_name, student3_grade, student3_program)

"""""""""

class Student:
    DEFAULT_PROGRAM = "BSCE"

    def __init__(self, name, grade, program):
        self.name = name
        self.grade = grade
        self.program = program

    def print_student_info(self):
        print(f"{self.name} grade: {self.grade} course: {self.program}")

    @classmethod
    def create_default_student(cls, name, grade):
        print(f"{name} grade: {grade} course: {cls.DEFAULT_PROGRAM}")
        return cls(name, grade, cls.DEFAULT_PROGRAM)

    @staticmethod
    def is_grade_passing(grade):
        return grade <= 3.0

if __name__ == "__main__":
    student1 = Student("Neggy", "1.25", "BSIT")
    student1.print_student_info()
    if student1.is_grade_passing(student1.grade):
        print("Passed")
    else:
        print("Failed")

    student2 = Student.create_default_student("Blacky", "1.50", "BSCpE")
    student2.print_student_info()
    if student2.is_grade_passing(student2.grade):
        print("Passed")
    else:
        print("Failed")


    student3 = Student("Browny", "1.75", "BSECE")
    student3.print_student_info()
    if student3.is_grade_passing(student3.grade):
        print("Passed")
    else:
        print("Failed")