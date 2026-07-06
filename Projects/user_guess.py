import random

random_number = random.randint(1, 5)
# print(random_number)
def congras(user, guess):
    print(f""""Congras You win the Game Your Guess Number is qual your Guess is {user}, Computer Guess number is {guess}
         """)

def to_high(user):
    print(f"Your guess number {user} is to High try again ")


def to_low(user):
    print(f"your guess number is {user} is o low try gain")

def exits():
    print("thank you! ")


def main():
    run = True
    print("welcome Guess game select option:")
    while(run):
        user_input = int(input("guess the number, exits any time write 0: "))
        guess += 1
        if(random_number == user_input):
            congras(user_input, random_number)
            run = False
        elif(user_input > random_number):
            to_high(user_input)
        elif(user_input<random_number and user_input != 0):
            to_low(user_input)
        elif(user_input == 0):
            exits()
            run = False
        else:
            print("Thank you for playing the game")

if __name__ == "__main__":
    main()