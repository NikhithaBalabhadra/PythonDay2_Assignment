
'''def add(x,y):
    return x+y
def sub(x,y):
    return x-y
def mul(x,y):
    return x*y
def div(x,y):
    return x//y
def get_numbers():
    num1=int(input('Enter the fist number: '))
    num2=int(input('Enter the second number: '))
    return num1,num2
def display_names():
    print("/n----------Claculator menu driven program")
    print("1.Add")
    print("2.Sub")
    print("3.Mul")
    print("4.Div")
    print("5.exit")
    print("/n------------------------")
def main():
        display_names()
        choice=input("Enter your choice: ")
        if(choice=='5'):
            print('Exiting the calculator program')
            exit
        elif choice in ('1','2','3','4'):
            num1,num2=get_numbers()
            if choice=='1':
                 print(f"Result:{num1}+{num2}={add(num1,num2)}")
            elif choice=='2':
                 print(f"Result:{num1}-{num2}={sub(num1,num2)}")
            if choice=='3':
                 print(f"Result:{num1}*{num2}={mul(num1,num2)}")
            if choice=='4':
                 print(f"Result:{num1}/{num2}={div(num1,num2)}")
        else:
            print('Invalid Choice')

if __name__=="__main__":
     main()
'''


def withdraw(balance,amount):
     balance=balance-amount
     return balance
def checkbalance(balance):
     return balance
def deposit(balance,amount):
     balance=balance+amount
     return balance
def transfer(accno,amount,balance):
     print("Your current balance for accno is",checkbalance(balance))
     print("Transfering the amount from accno",accno, "and the amount is", amount)
     balance=balance-amount
     return balance
     
def get_values():
     accno=int(input("Enter the acc number"))
     balance=int(input("enter the balance"))
     amount=int(input("Enter the amount"))
     return accno,balance,amount
def display_names():
    print("/n----------Bank menu driven program")
    print("1.Withdraw Amount")
    print("2.Check Balance")
    print("3.deposit Amount")
    print("4.Bank Transfer")
    print("5.exit")
    print("/n------------------------")
def main():
        display_names()
        choice=input("Enter your choice: ")
        if(choice=='5'):
            print('Exiting the calculator program')
            exit
        elif choice in ('1','2','3','4'):
            accno,balance,amount=get_values()
            if choice=='1':
                 print(f"Balance after Withdrawl",withdraw(balance,amount))
            elif choice=='2':
                 print(f"Your current Balance is",checkbalance(balance))
            if choice=='3':
                 print(f"After Deposit",deposit(balance,amount))
            if choice=='4':
                 print(f"After transaction",transfer(accno,amount,balance))
        else:
            print('Invalid Choice')

if __name__=="__main__":
    main()
