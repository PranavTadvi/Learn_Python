my_str = "Hello world"


# 1st
# new_str_list = my_str.split()

# result_list = []

# for i in range(len(new_str_list) - 1, -1, -1):

#     result_list.append(new_str_list[i])

# final_res = " ".join(result_list)
# print(final_res)


# 2nd

words = my_str.split()

words = words[::-1]

result = " ".join(words)

print(result)
