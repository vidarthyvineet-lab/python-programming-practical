# Name: VINEET VIDYARTHI
# ERP / Roll Number: 11679
# Section: 3A
# Unit: 3 - Object-Oriented Programming in Python
# Question Number: 3.1

import re


class BankAccount:
    total_accounts = 0
    interest_rate = 0.04

    def __init__(self, account_number, holder_name, opening_balance=0.0):
        if not self.validate_account_number(account_number):
            raise ValueError("Account number must contain exactly 8 digits.")
        if opening_balance < 0:
            raise ValueError("Opening balance cannot be negative.")
        self._account_number = account_number  # protected attribute
        self.holder_name = holder_name
        self.__balance = float(opening_balance)  # private balance
        self.transaction_history = []
        BankAccount.total_accounts += 1
        self.transaction_history.append(f"Account opened with Rs. {self.__balance:.2f}")

    @staticmethod
    def validate_account_number(account_number):
        return bool(re.fullmatch(r"\d{8}", str(account_number)))

    @classmethod
    def update_interest_rate(cls, new_rate):
        if not 0 <= new_rate <= 1:
            raise ValueError("Interest rate must be between 0 and 1.")
        cls.interest_rate = new_rate

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.__balance += amount
        self.transaction_history.append(f"Deposit: +Rs. {amount:.2f}")
        return self.__balance

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self.__balance:  # overdraft protection
            raise ValueError("Insufficient funds. Overdraft is not allowed.")
        self.__balance -= amount
        self.transaction_history.append(f"Withdrawal: -Rs. {amount:.2f}")
        return self.__balance

    def transfer(self, target_account, amount):
        if target_account is self:
            raise ValueError("Cannot transfer to the same account.")
        self.withdraw(amount)
        target_account.deposit(amount)
        self.transaction_history.append(f"Transfer to {target_account._account_number}: Rs. {amount:.2f}")
        target_account.transaction_history.append(f"Transfer from {self._account_number}: +Rs. {amount:.2f}")

    def apply_interest(self):
        interest = self.__balance * self.interest_rate
        self.__balance += interest
        self.transaction_history.append(f"Interest credited: +Rs. {interest:.2f}")
        return interest

    def get_balance(self):
        return self.__balance

    def display(self):
        print(f"{self._account_number} | {self.holder_name} | Balance: Rs. {self.__balance:.2f}")


def main():
    accounts = {}
    print("MULTI-ACCOUNT BANKING APPLICATION")
    # Two initial accounts make transfer testing straightforward.
    for data in [("10000001", "Vineet", 5000), ("10000002", "Aarav", 2500)]:
        accounts[data[0]] = BankAccount(*data)

    while True:
        print("\n1. Create account  2. List accounts  3. Deposit  4. Withdraw")
        print("5. Transfer  6. Transaction history  7. Update interest rate  8. Apply interest  0. Exit")
        choice = input("Choose: ").strip()
        try:
            if choice == "1":
                number = input("New 8-digit account number: ").strip()
                if number in accounts:
                    print("Account already exists.")
                    continue
                name = input("Account holder name: ").strip() or "New Customer"
                opening = float(input("Opening balance: "))
                accounts[number] = BankAccount(number, name, opening)
                print("Account created successfully.")
            elif choice == "2":
                for account in accounts.values():
                    account.display()
                print("Total accounts:", BankAccount.total_accounts)
            elif choice in {"3", "4", "8"}:
                number = input("Account number: ").strip()
                account = accounts[number]
                if choice == "3":
                    account.deposit(float(input("Deposit amount: ")))
                    print("Deposit successful. Balance:", account.get_balance())
                elif choice == "4":
                    account.withdraw(float(input("Withdrawal amount: ")))
                    print("Withdrawal successful. Balance:", account.get_balance())
                else:
                    print(f"Interest credited: Rs. {account.apply_interest():.2f}")
            elif choice == "5":
                source = accounts[input("From account: ").strip()]
                target = accounts[input("To account: ").strip()]
                amount = float(input("Transfer amount: "))
                source.transfer(target, amount)
                print("Transfer successful.")
            elif choice == "6":
                account = accounts[input("Account number: ").strip()]
                print("\n".join(account.transaction_history))
            elif choice == "7":
                rate = float(input("New annual interest rate in percent (e.g. 5 for 5%): ")) / 100
                BankAccount.update_interest_rate(rate)
                print(f"Interest rate updated to {BankAccount.interest_rate * 100:.2f}%.")
            elif choice == "0":
                print("Thank you for using the banking application.")
                break
            else:
                print("Invalid choice.")
        except KeyError:
            print("Account number not found.")
        except ValueError as error:
            print("Operation failed:", error)


if __name__ == "__main__":
    main()
