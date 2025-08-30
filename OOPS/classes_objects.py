class Student:
    def __init__(self):
        self.name = input("Enter name = ")
        self.roll_num = int(input("Enter Roll No = "))
        self.age = int(input("Enter age = "))
        self.gender = input("Enter gender = ")

    def info(self):
        print(f"Name= {self.name}")
        print(f"Roll No= {self.roll_num}")
        print(f"Age= {self.age}")


s1 = Student()
s1.info()
