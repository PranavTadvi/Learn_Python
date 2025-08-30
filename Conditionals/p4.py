maths=int(input("Enetr maths marks ="))
science=int(input("Enetr science marks ="))
english=int(input("Enetr english marks ="))
hindi=int(input("Enetr hindi marks ="))
history=int(input("Enetr history marks ="))

total = maths+science+english+hindi+history

percentage = (total/500)*100

print(f"Percentage scored = {percentage}")

if percentage>=91 and percentage<=100:
    print("A grade")
elif percentage>=81 and percentage<=90:
    print("B grade")
elif percentage >= 71 and percentage<= 80:
    print("C grade")
elif percentage >= 61 and percentage<= 70:
    print("D grade")
elif percentage >= 1 and percentage <= 60:
    print("Failed")
else:
    print("Invalid")
