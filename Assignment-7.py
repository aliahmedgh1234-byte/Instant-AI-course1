from abc import ABC, abstractmethod

# ---------- Task 6: Abstract class ----------
class Account(ABC):
    @abstractmethod
    def deposit(self, amount):
        pass

    @abstractmethod
    def withdraw(self, amount):
        pass

    @abstractmethod
    def display_info(self):
        pass

# ---------- Task 1-5: BankAccount ----------
class BankAccount(Account):
    # Task 4: class attributes
    bank_name = "National Bank"
    total_accounts = 0

    def __init__(self, account_number, owner_name, balance):
        if not BankAccount.validate_account_number(account_number):
            raise ValueError("Invalid account number (must be 10 digits).")
        self.account_number = account_number
        self.owner_name = owner_name
        self.balance = balance  # uses the setter (validation)
        BankAccount.total_accounts += 1  # only for valid accounts

    # Task 2: encapsulation
    @property
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self, value):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError("Balance must be a number.")
        if value < 0:
            raise ValueError("Balance cannot be negative.")
        self.__balance = value

    # Task 3: operations
    def deposit(self, amount):
        print(f"Depositing {amount} EGP...")
        if amount > 0:
            self.__balance += amount
            print("Deposit successful.")
        else:
            print("Deposit failed: Amount must be greater than zero.")
        print(f"Current Balance: {self.balance} EGP")

    def withdraw(self, amount):
        print(f"Withdrawing {amount} EGP...")
        if amount <= 0:
            print("Withdrawal failed: Amount must be greater than zero.")
        elif amount > self.__balance:
            print("Withdrawal failed: Insufficient balance.")
        else:
            self.__balance -= amount
            print("Withdrawal successful.")
        print(f"Current Balance: {self.balance} EGP")

    def display_info(self):
        print(f"Account Owner: {self.owner_name}")
        print(f"Account Number: {self.account_number}")
        print(f"Current Balance: {self.balance} EGP")

    # Task 4: class methods
    @classmethod
    def get_total_accounts(cls):
        return cls.total_accounts

    @classmethod
    def change_bank_name(cls, new_name):
        cls.bank_name = new_name

    # Task 5: static method
    @staticmethod
    def validate_account_number(account_number):
        return (
            isinstance(account_number, str)
            and len(account_number) == 10
            and account_number.isdigit()
        )

# ---------- Task 7: Tests ----------
if __name__ == "__main__":
    print("=== Creating valid accounts ===")
    acc1 = BankAccount("1234567890", "Ahmed Ali", 5000)
    acc2 = BankAccount("1111111111", "Sara Hassan", 3000)
    acc3 = BankAccount("2222222222", "Omar Khaled", 10000)
    acc1.display_info()

    print("\n=== Negative initial balance ===")
    try:
        BankAccount("3333333333", "Test User", -100)
    except ValueError as e:
        print("Error:", e)

    print("\n=== Invalid account number ===")
    try:
        BankAccount("123", "Test User", 100)
    except ValueError as e:
        print("Error:", e)

    print("\n=== Valid deposit ===")
    acc1.deposit(1000)

    print("\n=== Negative deposit ===")
    acc1.deposit(-500)

    print("\n=== Valid withdrawal ===")
    acc1.withdraw(1500)

    print("\n=== Withdraw more than balance ===")
    acc1.withdraw(7000)

    print("\n=== Access balance using property ===")
    print("Balance:", acc1.balance)

    print("\n=== Invalid balance using setter ===")
    try:
        acc1.balance = -50
    except ValueError as e:
        print("Error:", e)

    print("\n=== Change bank name ===")
    BankAccount.change_bank_name("Cairo Bank")
    print("Bank Name:", BankAccount.bank_name)

    print("\n=== Total accounts ===")
    print("Total Accounts:", BankAccount.get_total_accounts())

    print("\n=== Create object from abstract class ===")
    try:
        Account()
    except TypeError as e:
        print("Error:", e)