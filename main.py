from account import Account
from bank_manager import BankManager
from file_handler import save_accounts, load_accounts

manager = BankManager()

while True:
    print("\n========== BANK MANAGEMENT SYSTEM ==========")
    print("1. Create Account")
    print("2. Search Account")
    print("3. Display Accounts")
    print("4. Deposit Money")
    print("5. Withdraw Money")
    print("6. Delete Account")
    print("7. Save Accounts")
    print("8. Load Accounts")
    print("9. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            account_number = int(input("Enter Account Number: "))
            account_holder = input("Enter Account Holder Name: ")
            balance = float(input("Enter Initial Balance: "))

            account = Account(account_number, account_holder, balance)
            manager.create_account(account)

            print("Account created successfully!")

        elif choice == 2:
            account_number = int(input("Enter Account Number: "))

            account = manager.search_account(account_number)

            if account:
                account.display()
            else:
                print("Account not found.")

        elif choice == 3:
            manager.display_accounts()

        elif choice == 4:
            account_number = int(input("Enter Account Number: "))
            amount = float(input("Enter Amount to Deposit: "))

            manager.deposit_money(account_number, amount)

            print("Amount deposited successfully!")

        elif choice == 5:
            account_number = int(input("Enter Account Number: "))
            amount = float(input("Enter Amount to Withdraw: "))

            manager.withdraw_money(account_number, amount)

            print("Amount withdrawn successfully!")

        elif choice == 6:
            account_number = int(input("Enter Account Number: "))

            manager.delete_account(account_number)

            print("Account deleted successfully!")

        elif choice == 7:
            save_accounts("accounts", manager.accounts)

            print("Accounts saved successfully!")

        elif choice == 8:
            manager.accounts = load_accounts("accounts")

            print("Accounts loaded successfully!")

        elif choice == 9:
            print("Thank you for using Bank Management System.")
            break

        else:
            print("Invalid choice. Please try again.")

    except Exception as e:
        print(f"Error: {e}")