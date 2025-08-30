from random import randint


class Bank:
    def __init__(self) -> None:
        self.account = randint(100000, 999999)
        self.full_name = input("Enter full name = ")
        self.phone_number = int(input("Enter phone no = "))
        self.balance = 0

    def show_info(self) -> None:
        print(f"Your account no is {self.account}")
        print(f"Your name is {self.full_name}")
        print(f"Your bank balance is {self.balance}")
        print(f"Your phone no is {self.phone_number} \n")

    def show_balance(self) -> None:

        print(f"Current balance is {self.balance}")

    def withdraw(self) -> None:
        amount = int(input("Enter amount to withdraw = "))

        if amount > self.balance:
            print("Insufficient balance !")
        else:
            self.balance -= amount

    def deposit(self) -> None:
        amount = int(input("Enter amount to deposit = "))
        self.balance += amount


my_bank = []


def check_account_exists(account_no):
    global my_bank

    for obj in my_bank:
        if obj.account == account_no:
            return obj
    return None


while True:

    print("1. Create account")
    print("2. Show account details")
    print("3. Deposit amount")
    print("4. Withdraw amount")
    print("5. Transfer")
    print("6. Exit")

    choice = int(input("Select activity = "))

    if choice == 1:

        obj = Bank()
        my_bank.append(obj)
    elif choice == 2:

        if len(my_bank) == 0:
            print("No accounts have been created yet !")
        else:
            for account in my_bank:
                account.show_info()

    elif choice == 3:

        if len(my_bank) == 0:
            print("No accounts have been created yet !")
        else:
            account_no = int(input("Enter account no to deposit ="))
            for obj in my_bank:
                if obj.account == account_no:
                    obj.deposit()
                    break
    elif choice == 4:
        if len(my_bank) == 0:
            print("No accounts have been created yet !")
        else:
            account_no = int(input("Enter account no to withdraw ="))
            for obj in my_bank:
                if obj.account == account_no:
                    obj.withdraw()
                    break
    elif choice == 5:
        from_account_no = int(
            input("Enter account no from which you want to transfer = ")
        )
        to_account_no = int(input("Enter account no to which you want to transfer = "))

        from_account_obj = check_account_exists(from_account_no)
        to_account_obj = check_account_exists(to_account_no)

        if from_account_obj != None and to_account_obj != None:
            transfer_amount = int(input("ENter transfer amount = "))
            if from_account_obj.balance < transfer_amount:
                print("Insufficient balance !")
            else:
                from_account_obj.balance -= transfer_amount
                to_account_obj.balance += transfer_amount
        else:
            print("Account does not exists !")
    elif choice == 6:
        break
    else:
        print("Invalid Choice")
