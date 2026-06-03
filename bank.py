class Account:
    def __init__(self, owner: str, balance: float = 0.0) -> None:
        self._owner = owner
        self._balance = balance

    @property
    def balance(self) -> float:
        return self._balance

    @property
    def owner(self) -> str:
        return self._owner

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self._balance += amount
        print(f"Deposited {amount:.2f}. New balance: {self._balance:.2f}")

    def withdraw(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self._balance:
            raise ValueError("Insufficient funds.")
        self._balance -= amount
        print(f"Withdrew: {amount:.2f}. New balance: {self._balance:.2f}")

    def transer(self, amount: float, target: "Account") -> None:
        self.withdraw(amount)
        target.deposit(amount)

    def __str__(self) -> str:
        return f"Account | Owner: {self._owner} | Balance: {self._balance:.2f}"


class CheckingAccount(Account):
    def __init__(
        self, owner: str, balance: float = 0.0, overdraft_limit: float = 100.0
    ) -> None:
        super().__init__(owner, balance)
        self._overdraft_limit = overdraft_limit

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self._balance + self._overdraft_limit:
            raise ValueError(f"Exceeds overdraft limit of {self._overdraft_limit:.2f}.")
        self._balance -= amount
        print(f"Withdrew: {amount:.2f}. New balance: {self._balance:.2f}")

    def __str__(self) -> str:
        return (
            f"Checking Account | Owner: {self._owner}"
            f"| Balance: {self._balance:.2f}"
            f"| Overdraft limit: {self._overdraft_limit:.2f}"
        )


class SavingsAccount(Account):
    def __init__(
        self, owner: str, balance: float = 0.0, interest_rate: float = 0.03
    ) -> None:
        super().__init__(owner, balance)
        self._interest_rate = interest_rate

    def apply_interest(self) -> None:
        interest = self._balance * self._interest_rate
        self._balance += interest
        print(f"Interest applied: {interest:.2f}. New balance: {self._balance:.2f}")

    def __str__(self) -> str:
        return (
            f"Savings Account | Owner: {self._owner}"
            f"| Balance: {self._balance:.2f}"
            f"| Rate: {self._interest_rate * 100:.1f}%"
        )


def main() -> None:
    account = Account("Alice", 500.0)
    print(account)

    checking = CheckingAccount("John", balance=500.0, overdraft_limit=200.0)
    savings = SavingsAccount("Bob", balance=1000.0, interest_rate=0.05)

    print(checking)
    print(savings)

    print("\n--- Checking account ---")
    checking.deposit(100.0)
    checking.withdraw(750.0)

    try:
        checking.withdraw(200.0)
    except ValueError as e:
        print(f"Error: {e}")

    print("\n--- Savings account ---")
    savings.apply_interest()

    print("\n--- Transfer from savings to checking ---")
    savings.transer(100.0, checking)

    print("\n--- Final balances ---")
    print(checking)
    print(savings)

    account.deposit(200.0)
    account.withdraw(100.0)

    print(f"Owner: {account.owner}")
    print(f"Balance: {account.balance:.2f}")

    try:
        account.withdraw(1000.0)
    except ValueError as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
