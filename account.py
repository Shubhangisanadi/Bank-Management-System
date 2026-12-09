from transaction import Transaction


class Account:

    def __init__(self, name, account_number, balance, transactions=None):
        self.name = name
        self.account_number = account_number
        if balance < 0:
            print("Initial balance cannot be negative. Setting balance to 0.")
            self.balance = 0
        else:
            self.balance = balance

        self.transactions = list(transactions) if transactions else []
        if not transactions and self.balance > 0:
            self.transactions.append(
                Transaction("Initial Deposit", self.balance, "Account opened")
            )

    def display_details(self):
        print("Account Holder:", self.name)
        print("Account Number:", self.account_number)
        print("Balance:", self.balance)

    def deposit(self, amount):
        if amount <= 0:
            print("Amount must be greater than 0.")
            return False

        self.balance += amount
        self.transactions.append(Transaction("Deposit", amount))
        print("Amount deposited successfully!")
        return True

    def withdraw(self, amount):
        if amount <= 0:
            print("Amount must be greater than 0.")
            return False

        if amount <= self.balance:
            self.balance -= amount
            self.transactions.append(Transaction("Withdraw", amount))
            print("Amount withdrawn successfully")
            return True
        else:
            print("Insufficient balance")
            return False

    def transfer(self, receiver_account, amount):
        if amount <= 0:
            print("Transfer amount must be greater than 0.")
            return False

        if amount > self.balance:
            print("Insufficient balance for transfer.")
            return False

        self.balance -= amount
        receiver_account.balance += amount
        self.transactions.append(
            Transaction("Transfer Out", amount, f"To {receiver_account.account_number}")
        )
        receiver_account.transactions.append(
            Transaction("Transfer In", amount, f"From {self.account_number}")
        )
        print("Amount transferred successfully!")
        return True

    def check_balance(self):
        print("Current Balance:", self.balance)

    def print_transactions(self):
        if not self.transactions:
            print("No transactions found.")
            return

        print(f"--- Transactions for {self.account_number} ---")
        for txn in self.transactions:
            print(txn)