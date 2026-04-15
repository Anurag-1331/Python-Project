# Students Menu:-

from add import add_student
from view import view_students
from search import search_student
from delete import delete_student
from update import update_student
from sort import sort_students
from report import generate_report

def Menu():
    while True:
        print("\n\n======Student Management System======")
        print("*****************************************\n")
        print("    1. Add Student")
        print("    2. View Students")
        print("    3. Search Student")
        print("    4. Delete Student")
        print("    5. Update Student")
        print("    6. Sort Student")
        print("    7. Generate student Reports ")
        print("    8. Exit\n")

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
            sort_students()

        elif choice == "7":
            generate_report()

        elif choice == "8":
            print("Existing Program...")
            break

        else:
            print("Invalid Choice")