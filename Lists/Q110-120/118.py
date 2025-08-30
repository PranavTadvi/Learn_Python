my_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 13, 14, 15, 16, 17]
result = []


for num in range(0, len(my_list)):

    factors = 0

    for i in range(1, num + 1):

        if num % i == 0:
            factors += 1
    if factors == 2:
        print(num)

# for num in my_list:

#     factors = 0

#     for i in range(1, num + 1):

#         if num % i == 0:
#             factors += 1
#     if factors == 2:
#         print(num)
