from account import Account


class Bank:

    def __init__(self):
        self.accounts = []

    def create_account(self, name, account_number, balance):
        account = Account(name, account_number, balance)
        self.accounts.append(account)
        print("Account created successfully")

    def view_account(self):
        for account in self.accounts:
            account.display_details()
            print("___________________")

    def find_account(self, number):
        for account in self.accounts:
            if account.account_number == number:
                return account

        return None