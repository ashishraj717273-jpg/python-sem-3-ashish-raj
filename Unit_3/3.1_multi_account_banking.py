# Name        : Ashish Raj
# Roll Number : Ru-26-02874
# Unit        : 3
# Question    : 3.1

class BankAccount:

    total_accounts = 0
    bank_interest_rate = 4.0

    def __init__(self, account_number, holder_name, initial_balance=0.0):
        account_number = account_number.strip().upper()
        holder_name = holder_name.strip()
        if not self.validate_account_number(account_number):
            raise ValueError("Account number must be 'ACC' followed by 6 to 10 digits.")
        if not holder_name:
            raise ValueError("Account holder name cannot be empty.")
        if initial_balance < 0:
            raise ValueError("Initial balance cannot be negative.")

        self._account_number = account_number
        self.holder_name = holder_name
        self.__balance = float(initial_balance)
        self.transaction_history = []
        BankAccount.total_accounts += 1
        self._record("ACCOUNT OPENED", initial_balance, "Initial deposit")

    @property
    def account_number(self):
        return self._account_number

    @property
    def balance(self):
        return self.__balance

    @staticmethod
    def validate_account_number(account_number):
        text = str(account_number).strip().upper()
        if not text.startswith("ACC"):
            return False
        digits = text[3:]
        return digits.isdigit() and 6 <= len(digits) <= 10

    @classmethod
    def update_interest_rate(cls, new_rate):
        if new_rate < 0 or new_rate > 100:
            raise ValueError("Interest rate must be between 0 and 100.")
        cls.bank_interest_rate = float(new_rate)

    @classmethod
    def get_total_accounts(cls):
        return cls.total_accounts

    def _record(self, transaction_type, amount, note=""):
        self.transaction_history.append(
            {
                "reference": len(self.transaction_history) + 1,
                "type": transaction_type,
                "amount": round(float(amount), 2),
                "balance": round(self.__balance, 2),
                "note": note,
            }
        )

    def deposit(self, amount, note="Deposit"):
        if amount <= 0:
            raise ValueError("Deposit amount must be greater than zero.")
        self.__balance += float(amount)
        self._record("DEPOSIT", amount, note)
        return self.__balance

    def withdraw(self, amount, note="Withdrawal"):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be greater than zero.")
        if amount > self.__balance:
            raise ValueError(
                f"Overdraft protection: available balance is Rs. {self.__balance:,.2f}."
            )
        self.__balance -= float(amount)
        self._record("WITHDRAWAL", -amount, note)
        return self.__balance

    def transfer(self, target, amount):
        if not isinstance(target, BankAccount):
            raise TypeError("Transfer target must be a BankAccount object.")
        if target is self:
            raise ValueError("Cannot transfer to the same account.")
        self.withdraw(amount, f"Transfer to {target.account_number}")
        target.deposit(amount, f"Transfer from {self.account_number}")

    def apply_monthly_interest(self):
        monthly_interest = self.__balance * BankAccount.bank_interest_rate / 100 / 12
        if monthly_interest > 0:
            self.deposit(monthly_interest, "Monthly interest credit")
        return monthly_interest

    def show_transaction_history(self):
        print(f"\nTransaction history for {self.account_number} - {self.holder_name}")
        print(f"{'Ref':<6}{'Type':<16}{'Amount':>12}{'Balance':>12}  Note")
        print("-" * 88)
        for entry in self.transaction_history:
            print(
                f"{entry['reference']:<6}{entry['type']:<16}"
                f"{entry['amount']:>12.2f}{entry['balance']:>12.2f}  {entry['note']}"
            )
        print("-" * 88)

    def __str__(self):
        return (
            f"{self.account_number} | {self.holder_name:<20} | "
            f"Balance: Rs. {self.__balance:,.2f}"
        )

def parse_amount(raw):
    cleaned = raw.strip().replace(",", "")
    if not cleaned or len(cleaned) > 15:
        return None
    whole, dot, fraction = cleaned.partition(".")
    if dot == "":
        if not whole.isdigit():
            return None
        return float(whole)
    if "." in fraction:
        return None
    if not whole and not fraction:
        return None
    if whole and not whole.isdigit():
        return None
    if fraction and not fraction.isdigit():
        return None
    return float(cleaned)

def read_amount(prompt, allow_zero=False, maximum=None):
    while True:
        amount = parse_amount(input(prompt))
        if amount is None:
            print("Please enter a valid numeric amount.")
            continue
        if amount == 0 and not allow_zero:
            print("Enter a positive amount.")
            continue
        if maximum is not None and amount > maximum:
            print(f"Amount must be between 0 and {maximum:g}.")
            continue
        return amount

def find_account(accounts, prompt):
    account_number = input(prompt).strip().upper()
    account = accounts.get(account_number)
    if account is None:
        print("Account not found.")
    return account

def create_account(accounts):
    account_number = input("New account number (ACC + 6-10 digits): ").strip().upper()
    if not BankAccount.validate_account_number(account_number):
        print("Invalid account number format.")
        return
    if account_number in accounts:
        print("An account with that number already exists.")
        return

    holder_name = input("Account holder name: ").strip()
    if not holder_name:
        print("Account holder name cannot be empty.")
        return
    initial_balance = read_amount("Initial deposit: ", allow_zero=True)
    account = BankAccount(account_number, holder_name, initial_balance)
    accounts[account.account_number] = account
    print(f"Account created: {account}")

def list_accounts(accounts):
    if not accounts:
        print("\nNo accounts have been created yet.")
        return
    print("\nAll bank accounts:")
    print("-" * 64)
    for account in accounts.values():
        print(account)
    print("-" * 64)

def show_bank_statistics(accounts):
    total_balance = 0.0
    for account in accounts.values():
        total_balance += account.balance
    print("\nBank statistics")
    print(f"  Total accounts      : {BankAccount.get_total_accounts()}")
    print(f"  Bank interest rate  : {BankAccount.bank_interest_rate:.2f}% per annum")
    print(f"  Total deposits held : Rs. {total_balance:,.2f}")

def print_menu():
    print(
        """
================ MULTI-ACCOUNT BANK ================
1. Create account
2. List accounts
3. View account details and history
4. Deposit money
5. Withdraw money
6. Transfer money
7. Update bank interest rate
8. Apply monthly interest
9. Show bank statistics
0. Exit
====================================================
"""
    )

def interactive_menu():
    accounts = {}
    while True:
        print_menu()
        choice = input("Choose an option: ").strip()
        if choice == "1":
            create_account(accounts)
        elif choice == "2":
            list_accounts(accounts)
        elif choice == "3":
            account = find_account(accounts, "Account number: ")
            if account:
                print(f"\n{account}")
                print(f"Annual interest rate: {BankAccount.bank_interest_rate:.2f}%")
                account.show_transaction_history()
        elif choice == "4":
            account = find_account(accounts, "Account number: ")
            if account:
                amount = read_amount("Deposit amount: ")
                account.deposit(amount)
                print(f"Deposit successful. New balance: Rs. {account.balance:,.2f}")
        elif choice == "5":
            account = find_account(accounts, "Account number: ")
            if account:
                amount = read_amount("Withdrawal amount: ")
                if amount > account.balance:
                    print(
                        f"Overdraft protection: available balance is "
                        f"Rs. {account.balance:,.2f}."
                    )
                else:
                    account.withdraw(amount)
                    print(f"Withdrawal successful. New balance: Rs. {account.balance:,.2f}")
        elif choice == "6":
            source = find_account(accounts, "Source account number: ")
            if source:
                target = find_account(accounts, "Target account number: ")
                if target:
                    if source is target:
                        print("Cannot transfer to the same account.")
                        continue
                    amount = read_amount("Transfer amount: ")
                    if amount > source.balance:
                        print(
                            f"Overdraft protection: available balance is "
                            f"Rs. {source.balance:,.2f}."
                        )
                    else:
                        source.transfer(target, amount)
                        print(
                            f"Transfer successful. {source.account_number} balance: "
                            f"Rs. {source.balance:,.2f}; {target.account_number} balance: "
                            f"Rs. {target.balance:,.2f}"
                        )
        elif choice == "7":
            new_rate = read_amount(
                "New annual interest rate (%) from 0 to 100: ",
                allow_zero=True,
                maximum=100,
            )
            BankAccount.update_interest_rate(new_rate)
            print(f"Interest rate updated to {BankAccount.bank_interest_rate:.2f}%.")
        elif choice == "8":
            account = find_account(accounts, "Account number: ")
            if account:
                interest = account.apply_monthly_interest()
                print(
                    f"Monthly interest credited: Rs. {interest:,.2f}. "
                    f"New balance: Rs. {account.balance:,.2f}"
                )
        elif choice == "9":
            show_bank_statistics(accounts)
        elif choice == "0":
            print("Thank you for banking with us. Goodbye!")
            break
        else:
            print("Invalid choice. Enter a number from 0 to 9.")

def main():
    interactive_menu()

if __name__ == "__main__":
    main()
