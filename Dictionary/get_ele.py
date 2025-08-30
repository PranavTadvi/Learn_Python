my_dict = {"name": "PT", "age": 24, "gender": "Male"}


# key = input("Enter a key = ")


# if my_dict.get(key):
#     result = my_dict.get(key)
#     print(result)
# else:
#     print("Does not exists")

# my_dict["age"] = 26

my_dict.update({"marks": 67, "address": "Guj"})

print(my_dict)

# del my_dict["marks"]

# my_dict.pop()
my_dict.popitem()
print(my_dict)
