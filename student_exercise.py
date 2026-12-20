class Human:
    counter = 0

    def __init__(self, name, age, height, weight):
        self.name = name
        self.age = age
        self.height = height
        self.weight = weight
        Human.counter += 1

    def die(self):
        Human.counter -= 1

    def get_age(self):
        return ("The " + self.name + "'s age is " + str(self.age))



class Student(Human):
    def __init__(self, name, age, height, weight, grade_level, grades=None):
        super().__init__(name, age, height, weight)
        
        self.grade_level = grade_level         
        self.grades = grades if grades is not None else []  

    def add_grade(self, grade):
        self.grades.append(grade)

    def calculate_gpa(self):
        if len(self.grades) == 0:
            return 0
        return sum(self.grades) / len(self.grades)

    def get_info(self):
        return (f"Name: {self.name}, Age: {self.age}, "
                f"Grade Level: {self.grade_level}, "
                f"GPA: {self.calculate_gpa():.2f}")


student1 = Student(name="Ali", age=17, height=175, weight=68, grade_level=11)

student1.add_grade(18.5)
student1.add_grade(19)
student1.add_grade(17)


print(student1.get_age())        
print("GPA (معدل):", student1.calculate_gpa())  
print(student1.get_info())       