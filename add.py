# # Add Student Data

# import csv
# def add_student():
#     with open("temp.csv","a",newline="") as file:
#         writer = csv.writer(file)
#         Roll = input("Enter roll no: ")
#         Name = input("Enter Name: ")
#         Age = input("Enter Age: ")
#         Course = input("Enter Course: ")
#         Marks = input("Enter Marks: ")
#         writer.writerow([Roll,Name,Age,Course,Marks])
#         print("Student Data added succesfully")




import csv
import os


def add_student():
    file_exists = os.path.exists("final.csv")

    # collect existing roll numbers
    existing_rolls = set()
    if file_exists:
        with open("final.csv", "r") as file:
            reader = csv.reader(file)
            rows = list(reader)[1:]  # skip header
            for row in rows:
                if row:
                    existing_rolls.add(row[0])

    with open("final.csv", "a", newline="") as file:
        writer = csv.writer(file)

        # write header if file is new
        if not file_exists:
            writer.writerow(["Roll","Name","Age","Course","Marks"])

        # ---------- ROLL ----------
        Roll = input("Enter roll no: ")
        if Roll in existing_rolls:
            print("Roll number already exists ❌")
            return

        # ---------- NAME ----------
        Name = input("Enter Name: ")
        if Name.strip() == "":
            print("Name cannot be empty ❌")
            return

        # ---------- AGE ----------
        try:
            Age = int(input("Enter Age: "))
        except ValueError:
            print("Invalid age ❌")
            return

        # ---------- COURSE ----------
        Course = input("Enter Course: ")
        if Course.strip() == "":
            print("Course cannot be empty ❌")
            return

        # ---------- MARKS ----------
        try:
            Marks = int(input("Enter Marks: "))
            if Marks < 0 or Marks > 100:
                print("Marks must be between 0 and 100 ❌")
                return
        except ValueError:
            print("Invalid marks ❌")
            return

        writer.writerow([Roll, Name, Age, Course, Marks])

    print("Student Data added successfully ✅")