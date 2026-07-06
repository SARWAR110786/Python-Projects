def random(list):
    percentage = list[3]/500*100
    # print(int(percentage))
    per = int(percentage)
    if(per>= 80):
        print(f"""Its Your Roll Number {list[2]}\nDear {list[0]} S/o or D/o {list[1]} 
        your Obtain Marks is {list[3]} out of (500) Your Percentage {per} and 
        Your Grade (A1) """)
    elif(per>=70):
        print(f"""Its Your Roll Number {list[2]}\nDear {list[0]} S/o or D/o {list[1]} 
        your Obtain Marks is {list[3]} out of (500) Your Percentage {per} and 
        Your Grade (A) """)
    elif(per>=60):
        print(f"""Its Your Roll Number {list[2]}\nDear {list[0]} S/o or D/o {list[1]} 
        your Obtain Marks is {list[3]} out of (500) Your Percentage {per} and 
        Your Grade (B) """)
    elif(per>=50):
        print(f"""Its Your Roll Number {list[2]}\nDear {list[0]} S/o or D/o {list[1]} 
        your Obtain Marks is {list[3]} out of (500) Your Percentage {per} and 
        Your Grade (C) """)
    elif(per>=40):
        print(f"""Its Your Roll Number {list[2]}\nDear {list[0]} S/o or D/o {list[1]} 
        your Obtain Marks is {list[3]} out of (500) Your Percentage {per} and 
        Your Grade (D) """)
    elif(per<=39):
        print(f"""Its Your Roll Number {list[2]}\nDear {list[0]} S/o or D/o {list[1]} 
        your Obtain Marks is {list[3]} out of (500) Your Percentage {per} and 
        Your Grade (Fail) """)
    else:
        print("Something went wrong Please try again Properly")


def factorial():
    name = str(input("Enter your Name")).strip()
    father_name = str(input("Enter your Father's Name: ")).strip()
    roll_num_r = input("Enter your Roll Number: ").strip()
    rol_num = int(roll_num_r)
    eng = input("Enter your marks In English Subject (maximum 100): ").strip()
    english = int(eng)
    mat = input("Enter your marks In Math Subject (maximum 100): ").strip()
    math = int(mat)
    comp = input("Enter your marks In Computer Subject (maximum 100): ").strip()
    computer = int(comp)
    sci = input("Enter your marks In Science Subject (maximum 100): ").strip()
    science = int(sci)
    ur = input("Enter your marks In Urdu Subject (maximum 100): ").strip()
    urdu = int(ur)
    obt_marks = english + computer + science + urdu + math 
    list = name, father_name, rol_num, obt_marks
    random(list)
    # print(list)

fun_cal = input("Do you want Check Your Result Answer Should be Yes or No: ").strip()  
match fun_cal:
    case _ if(fun_cal.lower() == "yes"):
        factorial()
    case _ if( fun_cal.lower() == "no"):
        print("your Bot has stopped")
    case _:
        print("Somthing Wrong in your input") 