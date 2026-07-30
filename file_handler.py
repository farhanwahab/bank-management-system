from account import Account


def save_accounts(filename, accounts):
    with open(f"{filename}.txt", "w") as file:
        for account in accounts:
            file.write(account.to_csv() + "\n")


def load_accounts(filename):
    accounts = []

    try:
        with open(f"{filename}.txt", "r") as file:
            for line in file:
                account_number, account_holder, balance = line.strip().split(",")

                accounts.append(
                    Account(
                        int(account_number),
                        account_holder,
                        int(balance)
                    )
                )

    except FileNotFoundError:
        return []

    return accounts
    