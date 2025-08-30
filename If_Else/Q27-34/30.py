num = int(input("Enter num = "))

last_digit= num%10
if last_digit == 0:
    print(f"{last_digit} is not divisible by 5")
elif last_digit%5 == 0:
    print(f"The last digit of {num} is = {last_digit}")
    print(f"Yes {last_digit} is divisible by 5")
else:
    print("No")