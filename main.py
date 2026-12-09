print("TEST STARTED")
from bank import Bank

bank = Bank()

while True:

    print("\n==== BANKING MANAGEMENT SYSTEM ====")
    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Check Balance")
    print("5. View Account Details")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        name = input("Enter Name: ")
        number = input("Enter Account Number: ")
        balance = float(input("Enter Initial Balance: "))

        bank.create_account(name, number, balance)

    elif choice in ["2", "3", "4", "5"]:

        number = input("Enter Account Number: ")
        account = bank.find_account(number)

        if account is None:
            print("Account Not Found")

        elif choice == "2":
            amount = float(input("Enter Deposit Amount: "))
            account.deposit(amount)

        elif choice == "3":
            amount = float(input("Enter Withdraw Amount: "))
            account.withdraw(amount)

        elif choice == "4":
            account.check_balance()

        elif choice == "5":
            account.display_details()

    elif choice == "6":
        print("Thank you for using our bank")
        break

    else:
        print("Invalid choice!")