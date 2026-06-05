class BankAccount:
    def __init__(self,owner,balance):
        self.owner = owner
        self.balance = balance
    def deposit(self,amount):
        self.balance = int(amount +  self.balance)

    def withdraw(self,amount):
        if self.balance >= amount:
            withdraw = self.balance - amount
            self.balance = self.balance - amount
            print(withdraw)
        else:
            print("Insufficient funds")
    def show_balance(self):
        print(self.balance)

account = BankAccount("Veloz99", 1000)
account.show_balance()
account.deposit(500)
account.withdraw(200)
account.withdraw(2000)
account.show_balance()
