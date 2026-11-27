purchase_amount = float(input("Enter purchase amount: Rs. "))

if purchase_amount < 2000:
    discount_rate = 5
elif purchase_amount <= 5000:
    discount_rate = 10
else:
    discount_rate = 15

discount = purchase_amount * discount_rate / 100
amount_after_discount = purchase_amount - discount

gst = amount_after_discount * 5 / 100
final_amount = amount_after_discount + gst

print("\n--- Purchase Details ---")
print("Purchase Amount: Rs.", purchase_amount)
print("Discount:", discount_rate, "%")
print("Discount Amount: Rs.", discount)
print("Amount After Discount: Rs.", amount_after_discount)
print("GST (5%): Rs.", gst)
print("Final Amount Payable: Rs.", final_amount)
