shop_name = input("please enter your shop name:")

TAX_RATE = 0.3
DISCOUNT = 0.1
item_price = float(input("Enter you price"))
iteam_quantity = int(input("Enter number of product"))
is_member = input("Are you a member?") 

total = ( iteam_quantity * item_price * TAX_RATE) + iteam_quantity * item_price

if is_member.strip().lower() == "yes": total = (total - (DISCOUNT * total))
else: total = total

print(shop_name)
print(total)