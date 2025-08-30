my_str = "hello world"

# 1st
# my_str_list = my_str.split()

# result = []

# for i in range(0, len(my_str_list)):

#     result.append(my_str_list[i].capitalize())

# my_final_str = " ".join(result)
# print(my_final_str)

# 2nd

words = my_str.split()

result = " ".join(i.capitalize() for i in words)

print(result)
