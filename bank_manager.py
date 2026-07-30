from account import Account 
from exceptions import InvalidAmountError , InsufficientBalanceError

class BankManager:
    def __init__(self):
       self.accounts = []

    def create_account(self, account):
        if not isinstance(account, Account):
            raise TypeError("Only account objects can be added.")
        if not self.search_account(account.account_number):
            self.accounts.append(account)
        else:
            raise ValueError("Account already exists.")
                                
                    
    def search_account(self, account_number):
        for account in self.accounts:
            if account.account_number == account_number:
                return account
        return None
    

    def display_accounts(self):
        if not self.accounts:
            print("No accounts found")
            return
        for account in self.accounts:
            account.display()

    def deposit_money(self, account_number, amount):
        account = self.search_account(account_number)
        if not account:
            raise ValueError("Account doesn't exist")
        if amount <= 0:
            raise InvalidAmountError("Amount must be greater than 0")
        account.balance += amount

    def withdraw_money(self, account_number, amount):
        account = self.search_account(account_number)
        if not account:
            raise ValueError("Account doesn't exist")
        if amount <= 0:
            raise InvalidAmountError("Amount must be greater than 0")
        if amount > account.balance:
            raise InsufficientBalanceError("insufficient balance")
        account.balance -= amount

    def delete_account(self, account_number):
        account = self.search_account(account_number)
        if not account:
             raise ValueError("Account doesn't exist")
        self.accounts.remove(account)
        








                                     
            
                  
                 






