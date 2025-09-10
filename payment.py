import random
def processPayment(amount):
    print("Processing")
    success=random.choice([true,False])
    if success:
        print("Successful payment")
    else:
        print("Failed")
    return success