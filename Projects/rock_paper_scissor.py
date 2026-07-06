import random 

done = False
wins, losses , ties = 0, 0, 0

names = {
    'R': 'Rock',
    'P': 'Paper',
    'S': 'Scissors'
}

while not done:
    choice = input("please choose yout next move (R, P, S) (Q to Quit): ").upper()
    cpu_choice = random.choice(['R', 'P', 'S'])
    if choice == cpu_choice:
        print(f"It's a tie! You both chose {names[choice]} ")
        ties += 1
    elif choice == 'R':
        if cpu_choice == 'P':
            print(f"CPU wins! You chose {names[choice]}, the CPu choose {names[cpu_choice]}")
            losses += 1
        else:
            print(f"You wins! You chose {names[choice]}, the CPu choose {names[cpu_choice]}")
            wins += 1
    elif choice == 'P':
        if cpu_choice == 'S':
            print(f"CPU wins! You chose {names[choice]}, the CPu choose {names[cpu_choice]}")
            losses += 1
        else:
            print(f"You wins! You chose {names[choice]}, the CPu choose {names[cpu_choice]}")
            wins += 1
    elif choice == 'S':
        if cpu_choice == 'R':
            print(f"CPU wins! You chose {names[choice]}, the CPu choose {names[cpu_choice]}")
            losses += 1
        else:
            print(f"You wins! You chose {names[choice]}, the CPu choose {names[cpu_choice]}")
            wins += 1
    elif choice == "Q":
        done = True
    else:
        print("invalid command")
    
    print(f"current State: {wins} Wins, {losses} Losses, {ties} Ties")
    