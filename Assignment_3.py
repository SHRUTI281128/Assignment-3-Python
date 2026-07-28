from abc import ABC, abstractmethod

# Strategy
class Payment(ABC):
    @abstractmethod
    def pay(self, amount):
        pass

# Concrete Strategies
class CreditCard(Payment):
    def pay(self, amount):
        print(f"Paid ₹{amount} using Credit Card")

class UPI(Payment):
    def pay(self, amount):
        print(f"Paid ₹{amount} using UPI")

class Cash(Payment):
    def pay(self, amount):
        print(f"Paid ₹{amount} using Cash")

# Context
class PaymentProcessor:
    def __init__(self, method):
        self.method = method

    def process_payment(self, amount):
        self.method.pay(amount)

# Main Program
print("Choose Payment Method")
print("1. Credit Card")
print("2. UPI")
print("3. Cash")

choice = int(input("Enter choice: "))
amount = float(input("Enter amount: ₹"))

if choice == 1:
    payment = CreditCard()
elif choice == 2:
    payment = UPI()
elif choice == 3:
    payment = Cash()
else:
    print("Invalid choice")
    exit()

processor = PaymentProcessor(payment)
processor.process_payment(amount)


#OUTPUT
'''Choose Payment Method
1. Credit Card
2. UPI
3. Cash
Enter choice: 2
Enter amount: ₹100'''