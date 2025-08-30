bill_amount = float(input("Enter bill amount ="))

if bill_amount >= 50000:
    discount = 30
elif bill_amount>=40000 and bill_amount<=49999:
    discount = 25
elif bill_amount>=30000 and bill_amount<=39999:
    discount = 20
elif bill_amount>=20000 and bill_amount<=29999:
    discount = 10
else:
    discount = 0


print(f"You got {discount}% discount")

final_bill = bill_amount - (bill_amount*discount/100)
print(f"Your final bill is {final_bill}")