menu={
        "pizza":400,
        "samosa":150,
        "maagie":100,
        'coffee':70,
}
print("Wlecome to our cafe")
order_total = 0

while True:
    print(menu)
    item = input("enter your order: ")
    
    if item in menu:
        order_total += menu[item]
        print(f"your order {item} is added")
    else:
        print(f"pls select order from {menu}")
        continue
    
    another_order = input("do you like to order anything else (yes/no): ")
    if another_order.lower() != "yes":
        break

print(f"the total amount of items is {order_total}")
    
 
