menu = {
    "PASTA": 100,
    "COFEE": 50,
    "TEA": 100,
    "PIZZA": 500,
    "BURGER": 100
}


print("welcome our python resturant")
print(f"Pasta: Rs.100\nCofee: Rs.50\nTea: Rs100\nPizza: Rs.500\nBurger: 100")

order_item = 0

item_1 = input("Enter Your Item Your want to order: ").upper()
if item_1 in menu:
    order_item += menu[item_1]
    print(f"Your item {item_1} has been added")
else:
    print("Sorry! Your item is not Available in our menu")

ask = input("You wanna order somthinge else (YES/NO): ")
if ask.upper() == "YES":
    item_2 = input("Enter Your Item Your want to order: ").upper()
    if item_2.upper() in menu:
        order_item += menu[item_2]
        print(f"Your item {item_2} has been added")
    else:
        print("Sorry! Your item is not Available in our menu")


print(f"Your Total amount {order_item} to pay")