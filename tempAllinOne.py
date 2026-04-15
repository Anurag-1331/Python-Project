import getpass
import csv


# Add , update , delete and search function
#---------------------------------------------------

def add_student():
    with open("temp.csv","a",newline="") as file:
        writer = csv.writer(file)
        Roll = input("Enter roll no: ")
        Name = input("Enter Name: ")
        Age = input("Enter Age: ")
        Course = input("Enter Course: ")
        Marks = input("Enter Marks: ")
        writer.writerow([Roll,Name,Age,Course,Marks])
        print("Student Data added succesfully")



def view_students():
    try:
        with open("temp.csv","r") as file:
            reader = csv.reader(file)
            next(reader)
            print("\n-------Students Record---------")
            for row in reader:
                if row:
                    print(row)
    except FileNotFoundError:
        print("File not Found")



def delete_student():
    roll = input("Enter Roll no: ")
    found = False

    with open("temp.csv", "r") as file:
        reader = csv.reader(file)
        rows = list(reader)

    with open("temp.csv", "w", newline="") as file:
        writer = csv.writer(file)

        for row in rows:
            if row and row[0] != str(roll):
                writer.writerow(row)
            else:
                found = True

    if found:
        print("\nStudent deleted successfully")
    else:
        print("\nStudent not found ❌")


def search_student():
    roll = input("Enter Roll no to search: ")
    found = False

    try:
        with open("temp.csv", "r") as file:
            reader = csv.reader(file)

            print("\n------ Student Details ------")
            for row in reader:
                if row and row[0] == roll:
                    print(f"Roll No : {row[0]}")
                    print(f"Name    : {row[1]}")
                    print(f"Age     : {row[2]}")
                    print(f"Course  : {row[3]}")
                    print(f"Marks   : {row[4]}")
                    print("-----------------------------")
                    found = True
                    break

            if not found:
                print("Student not found")

    except FileNotFoundError:
        print("File not found")


def update_student():
    roll = input("Enter Roll No to update: ")
    found = False

    with open("temp.csv", "r") as file:
        reader = csv.reader(file)
        rows = list(reader)

    with open("temp.csv", "w", newline="") as file:
        writer = csv.writer(file)

        for row in rows:
            if row and row[0] == roll:
                found = True

                print("\nEnter new values (Press Enter to keep old value)\n")

                name = input(f"Name ({row[1]}): ")
                age = input(f"Age ({row[2]}): ")
                course = input(f"Course ({row[3]}): ")
                marks = input(f"Marks ({row[4]}): ")

                # update only if user entered something
                if name != "":
                    row[1] = name
                if age != "":
                    row[2] = age
                if course != "":
                    row[3] = course
                if marks != "":
                    row[4] = marks

            writer.writerow(row)

    if found:
        print("Student updated successfully")
    else:
        print("Student not found")

               


#Menu system
#-----------------------------------------------------------------------

def menu():
    while True:
        print("\n\n======Student Management System======")
        print("*****************************************\n")
        print("    1. Add Student")
        print("    2. View Students")
        print("    3. Search Student")
        print("    4. Delete Student")
        print("    5. Update Student")
        print("    6. Exit\n")

        choice = input("Enter Your Choice: ")
 
        if choice == "1":
            add_student()
            
        elif choice == "2":
            view_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            delete_student()

        elif choice == "5":
            update_student()

        elif choice == "6":
            print("Existing Program...")
            break

        else:
            print("Invalid Choice")

#login system
#--------------------------------------------------------------

def funAuth():
    username = "Admin"
    password = "Anurag01" 
    attempt = 0
    max_attempts = 3
    while attempt<max_attempts:

        print("\n---------Login---------")
        u = input("Enter Username : ")
        p = getpass.getpass("Enter Password : ")
        print("************************")
        if username == u and password == p:
            print("Login Succesfully ✅\n")
            return True
        else:
            attempt+=1
            print("Invalid Credentials ❌")
            print(f"Remaining attempts: {max_attempts - attempt}")

    if attempt == max_attempts:
        print("you reached max limits of login. Program exited ")
        return False


#call function
if funAuth():
    menu()
    
else:
    print("Access Denied:-")

