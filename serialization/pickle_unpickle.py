import pickle


class Student:
    def __init__(self, name, age) -> None:

        self.name = name
        self.age = age


s = Student("PT", 19)
f = open("name.txt", "wb")
pickle.dump(s, f)
f.close()


print(s.name)
print(s.age)
