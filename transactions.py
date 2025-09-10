import account
def deposit(accno,amount):
    account.account[accno]["balance"]+=amount
def withdraw(accno,amount):
    account.account[accno]["balance"]-=amount