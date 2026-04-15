# Delete Student


import csv
def delete_student():
    roll = input("Enter Roll no: ")
    found = False

    with open("final.csv", "r") as file:
        reader = csv.reader(file)
        rows = list(reader)

    with open("final.csv", "w", newline="") as file:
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