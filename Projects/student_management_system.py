Students = []


def add_studennt():
    stu_id = int(input("Enter Student Idi: "))
    stu_name = input("Enter Student Name: ")
    stu_mark = int(input("Enter Student Mark: "))

    student = {
        "idi": stu_id,
        "Name": stu_name,
        "Mark": stu_mark
    }
    Students.append(student)
    print("student add successfully")

def view_stu():
    if not Students:
        print("Student not found")
    for student in Students:
        print(f"ID: {student['idi']}, Name: {student["Name"]}, Mark: {student["Mark"]}")
        
def search_stu():
    searched_stu_id = int(input("Enter Student Idi"))

    for student in Students:
        if(searched_stu_id == student["idi"]):
            print(student)
            return
    print("student not found")

def update():
    # for name update func
    def name_update():
        current_name = input("Enter Stundent Current Name: ")
        for student in Students:
            if current_name == student["Name"]:
                newname = input("Enter Student New Name: ")
                student["Name"] = newname
                print("Name Updated Successfully...")
                return
        print("Student Not found")

    # for idi update function
    def id_update():
        current_id = int(input("Enter Stundent Current Idi: "))
        for student in Students:
            if current_id == student["idi"]:
                newid = int(input("Enter Student New Id: "))
                student["idi"] = newid
                print("Idi Updated Successfully...")
                return
        print("Student Not found")

    # for marks update func
    def marks_update():
        current_marks = int(input("Enter Stundent Current Marks: "))
        for student in Students:
            if current_marks == student["Mark"]:
                newmark = input("Enter Student New Marks: ")
                student["Mark"] = newmark
                print("Marks Updated Successfully...")
                return
        print("Student Not found")

    while True:
        print("""
        what you want to update:
        1. Student Name
        2. Student Idi
        3. Student Marks
        4. stop updating loop""")
        update_choice = input("Enter Your Update Choice: ")
        if update_choice == "1":
            name_update()
        elif update_choice == "2":
            id_update()
        elif update_choice == "3":
            marks_update()
        elif update_choice == "4":
            print("stop updating loop")
            break
        else:
            print("Your choice is invalid, Kindly update choice")

def delete_student():

    searched_id = int(input("Enter Student IDI to delete: "))

    for student in Students:
        if student["idi"] == searched_id:
            Students.remove(student)
            print("Student Deleted Successfully...")
            return
    print("Student Not found")

    
while True:
    print("****Student Management System***.")
    print("""
        1. Add Student
        2. View Student
        3. Search Student
        4. Update Student
        5. Delete Student
        6. Exit Program""")

    try:   
        user_choice = int(input("Enter Your Choice: "))

        if user_choice == 1:
            add_studennt()
        elif user_choice == 2:
            view_stu()
        elif user_choice == 3:
            search_stu()
        elif user_choice == 4:
            update()
        elif user_choice == 5:
            delete_student()
        elif user_choice == 6:
            print("Thank You for using our program")
            print("****Program Exiting****")
            break
    except ValueError:
        print("Your choice is invalid kindly again choice valid")


