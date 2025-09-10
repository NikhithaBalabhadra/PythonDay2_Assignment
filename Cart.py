list1=list(map(int,input("Enter quantity of items in the cart ").split()))
list2=list(map(int,input("Enter price of item ").split()))
def Cart(list1,list2):
    total=0
    print("Your Cart is now")
    for i in range(len(list1)):
        print("Quantity:",list1[i],"Price:",list2[i])
        total+=list1[i]*list2[i]
    print("Total bill=",total)
    return total
def addItem():
    newQuantity=int(input("enter new item quantity"))
    list1.append(newQuantity)
    newPrice=int(input("enter new item price"))
    list2.append(newPrice)
    print("Item added successfully!")
    
def removeItem(quantity):
    print("Enter the index of item to remove")
    n=int(input())
    if(0<=n<len(list1)):
            updatedQ=list1.pop(n)
            updatedP=list2.pop(n)
            print("Removed successfully")
    else:
        print("invalid")

    
