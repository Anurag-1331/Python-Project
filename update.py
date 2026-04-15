# Update Student

import csv
def update_student():
    roll = input("Enter Roll No to update: ")
    found = False

    with open("final.csv", "r") as file:
        reader = csv.reader(file)
        rows = list(reader)

    with open("final.csv", "w", newline="") as file:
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