# y=7
# if y%2==0:
#     print("even")
# else:
#     print("odd")
    #{9{}
# class BankAccount:
#     bank_name = "ABC Bank"   # class variable

#     def __init__(self, holder, balance):
#         self.holder = holder
#         self.balance = balance

#     def deposit(self, amount):
#         if BankAccount.validate_amount(amount):
#             self.balance += amount
#             print("Balance:", self.balance)
#         else:
#             print("Invalid amount")

#     @classmethod
#     def change_bank_name(cls, new_name):
#         cls.bank_name = new_name

#     @staticmethod
#     def validate_amount(amount):
#         return amount > 0


# # ---- Usage ----
# a1 = BankAccount("Kittu", 1000)

# a1.deposit(500)      # valid
# a1.deposit(-100)     # invalid

# print(BankAccount.bank_name)

# BankAccount.change_bank_name("XYZ Bank")

# print(BankAccount.bank_name)

class BankAccount:
    bank_name = "SBI"   # class variable

    def __init__(self, holder, balance):
        self.holder = holder
        self.balance = balance

    # instance method (transaction)
    def deposit(self, amount):
        if BankAccount.validate_amount(amount):   # using static method
            self.balance += amount
            print("Deposited:", amount)
        else:
            print("Invalid amount")

    # class method
    @classmethod
    def change_bank_name(cls, new_name):
        cls.bank_name = new_name

    # static method
    @staticmethod
    def validate_amount(amount):
        return amount > 0
acc1 = BankAccount("Kittu", 1000)

acc1.deposit(500)     # valid
acc1.deposit(-200)    # invalid

print("Balance:", acc1.balance)
print("Bank:", acc1.bank_name)