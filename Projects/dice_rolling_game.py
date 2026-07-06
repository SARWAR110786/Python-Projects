import random 
x = True
while x:
    choice = input("Do you wanna play a dice rolling game (y/n): ").lower()
    if choice == "y":
        dice_1 = random.randint(1,6)
        dice_2 = random.randint(1,6)
        print(dice_1, dice_2)
    elif choice == "n":
        print("thank you game is end")
        x = False
    else:
        print("invalid input try again in (y/n): ")



