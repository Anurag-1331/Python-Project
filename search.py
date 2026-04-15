# Search Student

import csv
def search_student():
    roll = input("Enter Roll no to search: ")
    found = False

    try:
        with open("final.csv", "r") as file:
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