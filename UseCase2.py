import Cart as c
from Cart import list1,list2,Cart
from payment import processPayment
import payment as p

print("\n----Ecommerce-----")
print("1.Add Item")
print("2.Delete Item")
print("3.Show Cart and Total")
print("4.Pay")
print("5.Exit")
n=int(input("Enter your choice: "))
if n==1:
    c.addItem()
elif n==2:
   c. removeItem()
elif n==3:
    c.Cart(list1,list2)
elif n==4:
    total=Cart(list1,list2)
    if total>0:
        processPayment(total)
    else:
        print("Empty Cart")
elif n==5:
    print("Exiting")
    exit
else:
    print("invalid")