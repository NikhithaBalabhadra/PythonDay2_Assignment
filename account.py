account={}
def createAccount(accno,name,balance):
    account[accno]={"name":name,"balance":balance}
def getBalance(accno):
    return account[accno]["balance"]