def show_balnce(balance):
    print("********************************")
    print(f"Your Balance is ${balance: .2f}")

def deposite(balance):
    amount = float(input("Enter an amont to be deposite: "))

    if amount < 0:
        print("That's is not a valid amount")
        return 0
    else:
        return amount
def withdraw(balance):
    amount = float(input("Enter amount to be withdraw: "))

    if amount > balance:
        print("Insufficient Funds")
        return 0
    elif amount < 0:
        print("Amount must be greater than 0")
        return 0 
    else:
        return amount
def main():
    balance = 0
    running_program = True

    while running_program:
        print("*********************")
        print("   Banking program   ")
        print("*********************")
        print("1. Show Balance")
        print("2. Deposite")
        print("3. withdraw")
        print("4. Exit")

        choice = int(input("Enter your choice (1-4): "))

        if choice == 1:
            show_balnce(balance)
        elif choice == 2:
            balance += deposite(balance)
        elif choice == 3:
            balance -= withdraw(balance)

            print("*********************")
            print(f"Your remaining an amount is ${balance}")
        elif choice == 4:
            running_program = False
        else:
            print("that's is not valid choice")
        # end our app user exits
    print(f"""Thank you Dear ${user1}! for using our PIAC Bank APP...
                    Have a nice day""")
# in our database user must in our database record
user1 : str = "Sarwar"
pin : int = 112233
card_number: int = 123456789


# asking card number or pin
card_num = int(input("Dear User Enter Your Card Number: "))
card_pin = int(input("Dear User Enter Your 6 Digits Pin: "))

if __name__ == "__main__":
    # condition for more processing if user is not authentic than program not will run
    if card_num != card_number :
            print("Please enter valid Card Number")
    elif card_pin != pin:
            print("Please enter valid  Your Pin")
    else:
        print(f"WelCome Dear {user1} in our PIAC Banking System")
        main()

        
