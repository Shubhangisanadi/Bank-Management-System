from account import Account
from storage import load_accounts, save_accounts


class Bank:

    def __init__(self):
        self.accounts = load_accounts()

    def save_data(self):
        save_accounts(self.accounts)

    def create_account(self, name, account_number, balance):
        if self.find_account(account_number) is not None:
            print("Account number already exists!")
            return False

        account = Account(name, account_number, balance)
        self.accounts.append(account)
        self.save_data()
        print("Account created successfully")
        return True

    def view_account(self):
        for account in self.accounts:
            account.display_details()
            print("___________________")

    def find_account(self, number):
        for account in self.accounts:
            if account.account_number == number:
                return account

        return None

    def transfer_money(self, sender_number, receiver_number, amount):
        if sender_number == receiver_number:
            print("Cannot transfer to the same account.")
            return False

        sender = self.find_account(sender_number)
        if sender is None:
            print("Sender Account Not Found")
            return False

        receiver = self.find_account(receiver_number)
        if receiver is None:
            print("Receiver Account Not Found")
            return False

        success = sender.transfer(receiver, amount)
        if success:
            self.save_data()
        return success