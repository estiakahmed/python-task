class StudentDatabase:
    student_list=[]
    
    @classmethod
    def add_student(cls, student):
        cls.student_list.append(student)
        
        
class Student:
    def __init__(self, student_id, name, department, is_enrolled):
        self._student_id = student_id
        self._name = name
        self._department = department
        self._is_enrolled = is_enrolled
        
    def enroll_student(self):
        self._is_enrolled = True
            
    def drop_student(self):
        self._is_enrolled = False
            
    def view_student_info(self):
        print(f"name : {self._name}")
        print(f"Student id: {self._student_id}")
        print(f"Department: {self._department}")
        print(f"Enrollment Status: {self._is_enrolled}")
        

def menu_system(userinput):
    if userinput < 1 or userinput > 4:
        print('out of menu navigation system, please follow the menu system')
    else:
        if userinput == 1:
            for student in StudentDatabase.student_list:
                student.view_student_info()

        elif userinput == 2:
            print('Enter Student id: ')
            id = int(input())
            found = False
            for student in StudentDatabase.student_list:
                if student._student_id == id:
                    found = True
                    if student._is_enrolled:
                        print('Student already Enrolled')
                    else:
                        student.enroll_student()
                        print('Student Enrolled Successfully')
                    break
                    
            if not found:
                print("Invalid Student ID")
            

        elif userinput == 3:
            print('Enter Student id: ')
            id = int(input())
            found = False
            for student in StudentDatabase.student_list:
                if student._student_id == id:
                    found = True
                    if student._is_enrolled:
                        student.drop_student()
                        print('Student Drop Successfully')
                    else:
                        print('Student not enrolled')
                    break
            if not found:
                print("Invalid Student ID")

        elif userinput == 4:
            return


estiak = Student(1, 'Estiak', 'CSE', False)
asif = Student(2, 'Asif', 'BBA', False)
alif = Student(3, 'Alif', 'EEE', False)
StudentDatabase.add_student(estiak)
StudentDatabase.add_student(asif)
StudentDatabase.add_student(alif)


while True:
    print("1. View All Students")
    print("2. Enroll Student")
    print("3. Drop Student")
    print("4. Exit")
    
    user_input = int(input())
    
    if user_input == 4:
        break
    menu_system(user_input)
