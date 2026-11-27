# Product Purchase Amount Calculator
# Including Bluetooth Speaker

shoes_name = input("Enter shoes name: ")
shoes_price = float(input("Enter shoes price: Rs. "))

clothes_name = input("Enter clothes name: ")
clothes_price = float(input("Enter clothes price: Rs. "))

smartphone_name = input("Enter smartphone name: ")
smartphone_price = float(input("Enter smartphone price: Rs. "))

watch_name = input("Enter smart watch name: ")
watch_price = float(input("Enter smart watch price: Rs. "))

speaker_name = input("Enter Bluetooth speaker name: ")
speaker_price = float(input("Enter Bluetooth speaker price: Rs. "))

total_amount = (
    shoes_price
    + clothes_price
    + smartphone_price
    + watch_price
    + speaker_price
)

print("\n--- Purchase Details ---")
print(shoes_name, ": Rs.", shoes_price)
print(clothes_name, ": Rs.", clothes_price)
print(smartphone_name, ": Rs.", smartphone_price)
print(watch_name, ": Rs.", watch_price)
print(speaker_name, ": Rs.", speaker_price)

print("Total Purchase Amount: Rs.", total_amount)
