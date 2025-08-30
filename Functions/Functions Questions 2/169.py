def find_prime(num):
    factors = 0

    for i in range(1, num + 1):

        if num % i == 0:
            factors = factors + 1
    if factors == 2:
        print("Yes, Prime num")
    else:
        print("Not a prime num")


find_prime(7)
