cart={"apple":2,"banana":3,"milk":1}
product={"apple":10,"banana":5,"milk":20,"bread":15}
total=sum(cart[item]*product[item] for item in cart)
print("Final Cart:",cart)
print("Total Price:",total)