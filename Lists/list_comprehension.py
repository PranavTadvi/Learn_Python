# my_list = [i for i in range(1, 21)]
# my_list = ["Even" if i % 2 == 0 else "Odd" for i in range(1, 21)]
my_list = [i for i in range(1, 21) if i % 2 == 0]

print(my_list, end=" ")
