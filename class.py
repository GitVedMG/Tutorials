# to declear function  
# def func ():
#     print("hello")

# func()

# class class_name :
#     def __init__(self,a,b):
#         self.a = a
#         self.b = b
#     def name(self):
#         return self.a + self.b
#     def name1(self):
#         return self.a - self.b
#     def name2(self):
#         return self.a * self.b
#     def name3(self):
#         return self.a / self.b
        

# class_name = class_name()
# add = class_name.name(10,20)
# print(add)

# add = add + 10
# print(add) 
# add = class_name(10,20) 
# addition = add.name()
# print(addition)
# adding = class_name(20,30) 
# additionn = adding.name()
# print(additionn)





# for i in range(10):
#     print(addition)



# class real world example: 
# class bank : 
#     bank_name = "hdfc bank"
#     bank_branch_name = "delhi"
#     bank_ifsc_code = "hesdsfa12345"
#     def __init__(self, name, age, account_number, initial_banalce):
#         self.name = name
#         self.age = age
#         self.account_number = account_number
#         self.initial_banalce = initial_banalce
#     def deposit_balance(self, depositted):
#         self.depositted = depositted
#         # Use self. and match the spelling from __init__
#         self.initial_banalce = self.initial_banalce + self.depositted 
#         print(f" hello {self.name} your balance of {self.depositted} is added to your bank balance and new balance is {self.initial_banalce}")
 
#     def update_balance(self, new):
#         self.initial_banalce = new
#     def display(self):
#         print(bank.bank_name, bank.bank_branch_name, bank.bank_ifsc_code, self.initial_banalce)

# bank = bank("kushagra", 30, 1234567890, 10000)
# bank.update_balance(15000)
# bank.deposit_balance(5000)
# bank.display()







class bank : 
    bank_name = "HDFC bank"
    bank_branch_name = "Delhi"
    bank_ifsc_code = "hesdsfa12345"
    def __init__(self, name, age, account_number, initial_banalce):
        self.name = name
        self.age = age
        self.account_number = account_number
        self.initial_banalce = initial_banalce
    def deposit_balance(self, depositted):
        self.depositted = depositted
        # Use self. and match the spelling from __init__
        self.initial_banalce = self.initial_banalce + self.depositted 
        print(f" hello {self.name} your balance of {self.depositted} is added to your bank balance and new balance is {self.initial_banalce}")
 
    def update_balance(self, new):
        self.initial_banalce = new 
        print(f" hello {self.name} your balance of {new} is updated to your bank balance and new balance is {self.initial_banalce}")
    def display(self):
        print(bank.bank_name, bank.bank_branch_name, bank.bank_ifsc_code, self.initial_banalce)

bank = bank("kushagra", 30, 1234567890, 10000)
bank.update_balance(15000)
bank.deposit_balance(5000)
bank.display()