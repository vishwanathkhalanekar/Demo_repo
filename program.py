class BankAccount:

    def __init__(self, name, balance):
        self.name = name
        self.balance = balance
        print(f"Current balance: ₹{self.balance}")

    def credit(self, amount):
        self.balance += amount
        print(f"₹{amount} credited")
        print("Current Balance:", self.balance)

    def debit(self, amount):
        if amount > self.balance:
            print("Insufficient balance")
        else:
            self.balance -= amount
            print(f"₹{amount} debited")
            print("Current Balance:", self.balance)

    def show_balance(self):
        print("Account Holder:", self.name)
        print("Available Balance:", self.balance)


# -------- Object Creation --------
account1 = BankAccount("Vishwanath", 100)

print("\n1. Credit \n2. 2. Debit \n 3. 3. Show Balance")
choice = int(input("Enter your choice: "))

if choice == 1:
    amount = int(input("Enter amount to credit: "))
    account1.credit(amount)

elif choice == 2:
    amount = int(input("Enter amount to debit: "))
    account1.debit(amount)

elif choice == 3:
    account1.show_balance()

else:
    print("Invalid choice")

    
        
#! 1st question 
# try:
#     numerator = 10
#     denominator = int(input("Enter a number to divide by: "))

#     if denominator < 0:
#         print("Enter a positive number")
#     else:
#         print("Number is positive")
#         result = numerator / denominator
#         print("Result:", result)

# except ZeroDivisionError:
#     print("Division by zero is not allowed")


# finally:
#     print("Program finished")

  #! 2nd question
# x= [1,2,3,3,4,5]
# y=x
# y.append(6)
# print(y)

  #!third question
  
# print(len("python"))

 #! 4th react question
#  function Hello(){
     
#         return(
#                  <h1>hello<h1>
#         )
#  }

  #! 5th question 
# class demo():
#     __init__(self,name,age):
#         self.name=name;
#         self.age=age
        
# p1= demo("python",1)
# 



