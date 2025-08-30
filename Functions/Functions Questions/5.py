def printAllPrimeNums(start_num, end_num):
    my_list = []
    for i in range(start_num, end_num):
        
        if i % 2 == 0:
            my_list.append(i)
    return my_list


res = printAllPrimeNums(1, 17)
print(res)
