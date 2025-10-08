class BankAccount:
    def __init__(self, username, password, balance=0):
        self.username = username
        self.password = password
        self.balance = balance
        self.authenticated = False

    def authenticate(self, username, password):
        if username == self.username and password == self.password:
            self.authenticated = True
            print("Authentication successful.")
        else:
            raise Exception("Authentication failed.")

    def deposit(self, amount):
        if not self.authenticated:
            raise Exception("User not authenticated.")
        if amount <= 0:
            raise Exception("Deposit amount must be positive.")
        self.balance += amount
        print(f"Deposited: {amount} | New balance: {self.balance}")

    def withdraw(self, amount):
        if not self.authenticated:
            raise Exception("User not authenticated.")
        if amount <= 0:
            raise Exception("Withdrawal amount must be positive.")
        self.balance -= amount
        print(f"Withdrew: {amount} | New balance: {self.balance}")


class MinimumBalanceAccount(BankAccount):
    def __init__(self, username, password, balance=0, minimum_balance=0):
        super().__init__(username, password, balance)
        self.minimum_balance = minimum_balance

    def withdraw(self, amount):
        if not self.authenticated:
            raise Exception("User not authenticated.")
        if amount <= 0:
            raise Exception("Withdrawal amount must be positive.")
        if self.balance - amount < self.minimum_balance:
            raise Exception("Insufficient funds! Minimum balance would be violated.")
        self.balance -= amount
        print(f"Withdrew: {amount} | New balance: {self.balance}")



acc = BankAccount("oussama", "1234", 1000)

try:
    acc.withdraw(100)
except Exception as e:
    print(e)
try:

   acc.authenticate("oussama", "1234")

   acc.deposit(500) 
   acc.withdraw(300)
   print("Final balance:", acc.balance)

   min_acc = MinimumBalanceAccount("oussama","1234",1000, minimum_balance=200)
   min_acc.authenticate("oussama", "134")
   min_acc.withdraw(700)
except Exception as e:
    print(e)
