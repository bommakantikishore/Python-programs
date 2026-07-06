class BankAccount:
    bank_name = "SBI"   # class variable

    def __init__(self, holder, balance):
        self.holder = holder
        self.balance = balance

    @staticmethod
    def validate_amount(amount):
        return amount > 0

    def deposit(self, amount):
        self.amount=amount

    @classmethod
    def change_bank_name(cls, new_name):
        cls.bank_name = new_name
    @staticmethod
    def validate_amount(amount):
        return amount > 0
acc1 = BankAccount("Kittu", 1000)
acc2 = BankAccount("Ravi", 500)

print(acc1.bank_name)  
print(acc2.bank_name) 

acc1.deposit(200)   # valid
acc2.deposit(-50)   # invalid

print(acc1.balance)   # 1200
print(acc2.balance)   # 500

BankAccount.change_bank_name("HDFC")

print(acc1.bank_name)  # HDFC
print(acc2.bank_name)  # HDFC