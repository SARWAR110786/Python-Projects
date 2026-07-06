import random
random_number = random.randint(1, 10)
print(random_number)
    
def computer_guess():
    x = True
    while x:
        print("1. Too Low")
        print("2. Too High")
        print("3. Computer is Right")
        user_input = int(input("Select any one option to guide me"))
        if user_input == 1:
            if random_number == 1:
                random_number_2 = random.randint(1, 10)
                print(f"Iam guessing this number {random_number_2}")
                computer_guess()
            elif random_number == 2:
                random_number_2_0 = random.randint(2, 10)
                print(f"Iam guessing this number {random_number_2_0}")
                computer_guess()
            elif random_number == 3:
                random_number_3 = random.randint(3, 10)
                print(f"Iam guessing this number {random_number_3}")
                computer_guess()
            elif random_number == 4:
                random_number_4 = random.randint(4, 10)
                print(f"Iam guessing this number {random_number_4}")
                computer_guess()
            elif random_number == 5:
                random_number_5 = random.randint(5, 10)
                print(f"Iam guessing this number {random_number_5}")
                computer_guess()
            elif random_number == 6:
                random_number_6 = random.randint(6, 10)
                print(f"Iam guessing this number {random_number_6}")
                computer_guess()
            elif random_number == 7:
                random_number_7 = random.randint(7, 10)
                print(f"Iam guessing this number {random_number_7}")
                computer_guess()
            elif random_number == 8:
                random_number_8 = random.randint(8, 10)
                print(f"Iam guessing this number {random_number_8}")
                computer_guess()
            elif random_number == 9:
                random_number_9 = random.randint(9, 10)
                print(f"Iam guessing this number {random_number_8}")
                computer_guess()
            else:
                print("don't think 10")
        elif user_input == 2:
            if random_number == 10:
                random_number_2 = random.randint(1, 9)
                print(f"Iam guessing this number {random_number_2}")
                computer_guess()
            elif random_number == 9:
                random_number_3 = random.randint(1, 8)
                print(f"Iam guessing this number {random_number_3}")
                computer_guess()
            elif random_number == 8:
                random_number_4 = random.randint(1, 7)
                print(f"Iam guessing this number {random_number_4}")
                computer_guess()
            elif random_number == 7:
                random_number_5 = random.randint(1, 6)
                print(f"Iam guessing this number {random_number_5}")
                computer_guess()
            elif random_number == 6:
                random_number_6 = random.randint(1, 5)
                print(f"Iam guessing this number {random_number_6}")
                computer_guess()
            elif random_number == 5:
                random_number_7 = random.randint(1, 4)
                print(f"Iam guessing this number {random_number_7}")
                computer_guess()
            elif random_number == 4:
                random_number_8 = random.randint(1, 3)
                print(f"Iam guessing this number {random_number_8}")
                computer_guess()
            elif random_number == 3:
                random_number_9 = random.randint(1, 2)
                print(f"Iam guessing this number {random_number_9}")
                computer_guess()
            elif random_number == 2:
                random_number_10 = random.randint(1,1)
                print(f"Iam guessing this number {random_number_10}")
                computer_guess()
            else:
                print("don't think 0")
        elif user_input == 3:
            print("congras to me... hurrah! i win")
            inp = input("You Wanna Play Again? (Yes/No): ")
            if inp.lower().strip() == "yes":
                main_1()
            else:
                x = False
        else:
            print("Your input is not valid number")

def main_1():    
    print("You have to Guess Number between 1 to 10 and i wil give you a correct answer")
    ask = input("You Have Guessed number? (Yes/No)")
    if ( ask.lower().strip() == "yes"):
        print(f"Iam guessing this number {random_number}")
        computer_guess()     
    else:
        print("first You have to guess number")

if __name__ == "__main__":
    main_1()
else:
    print("hello world")