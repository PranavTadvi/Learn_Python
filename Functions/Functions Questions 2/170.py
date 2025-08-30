def sum_n_avg(my_list):
    sum = 0
    avg = 0
    for num in range(0, len(my_list)):
        sum = sum + my_list[num]

    avg = sum / len(my_list)
    print(f"Sum = {sum} and Avg = {avg}")


sum_n_avg([2, 3, 4, 5, 6, 7])
