from bank import Bank

bank = Bank()


def read_positive_or_float(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid number! Please enter numeric digits only.")


while True:

    print("\n==== BANKING MANAGEMENT SYSTEM ====")
    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Check Balance")
    print("5. View Account Details")
    print("6. Exit")
    print("7. Transfer Money")
    print("8. View Transaction History")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        name = input("Enter Name: ").strip()
        number = input("Enter Account Number: ").strip()

        if not name or not number:
            print("Name and Account Number cannot be empty.")
            continue

        balance = read_positive_or_float("Enter Initial Balance: ")
        bank.create_account(name, number, balance)

    elif choice in ["2", "3", "4", "5", "8"]:
        number = input("Enter Account Number: ").strip()
        account = bank.find_account(number)

        if account is None:
            print("Account Not Found")

        elif choice == "2":
            amount = read_positive_or_float("Enter Deposit Amount: ")
            if account.deposit(amount):
                bank.save_data()

        elif choice == "3":
            amount = read_positive_or_float("Enter Withdraw Amount: ")
            if account.withdraw(amount):
                bank.save_data()

        elif choice == "4":
            account.check_balance()

        elif choice == "5":
            account.display_details()

        elif choice == "8":
            account.print_transactions()

    elif choice == "7":
        sender_no = input("Enter Sender Account Number: ").strip()
        receiver_no = input("Enter Receiver Account Number: ").strip()
        amount = read_positive_or_float("Enter Transfer Amount: ")
        bank.transfer_money(sender_no, receiver_no, amount)

    elif choice == "6":
        bank.save_data()
        print("Thank you for using our bank")
        break

    else:
        print("Invalid choice!")