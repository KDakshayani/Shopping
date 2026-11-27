purchase_amount = float(input("Enter purchase amount: Rs. "))

if purchase_amount < 2000:
    discount_rate = 5
elif purchase_amount <= 5000:
    discount_rate = 10
else:
    discount_rate = 15

discount = purchase_amount * discount_rate / 100
final_amount = purchase_amount - discount

print("\n--- Purchase Details ---")
print("Purchase Amount: Rs.", purchase_amount)
print("Discount:", discount_rate, "%")
print("Discount Amount: Rs.", discount)
print("Amount Payable: Rs.", final_amount)
