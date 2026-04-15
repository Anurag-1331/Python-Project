import csv

def generate_report():
    try:
        with open("final.csv", "r") as file:
            reader = csv.reader(file)
            rows = list(reader)

        if len(rows) <= 1:
            print("No student data available ❌")
            return

        header = rows[0]
        data = rows[1:]

        print("\n====== REPORT MENU ======")
        print("1. Topper")
        print("2. Average Marks")
        print("3. Both")

        choice = input("Enter your choice: ")

        # ---------- TOPPER ----------
        if choice == "1" or choice == "3":

            max_marks = max(int(row[4]) for row in data)

            print("\n🏆 Topper Details:")
            print("---------------------")

            count = 0
            for row in data:
                if int(row[4]) == max_marks:
                    print(f"Roll No : {row[0]}")
                    print(f"Name    : {row[1]}")
                    print(f"Marks   : {row[4]}")
                    print("---------------------")
                    count += 1

            print(f"Total Toppers: {count}")

        # ---------- AVERAGE ----------
        if choice == "2" or choice == "3":

            marks_list = [int(row[4]) for row in data]
            avg = sum(marks_list) / len(marks_list)

            print("\n📊 Average Marks:")
            print("---------------------")
            print(f"{avg:.2f}")

        # ---------- INVALID ----------
        if choice not in ["1", "2", "3"]:
            print("Invalid choice ❌")

    except FileNotFoundError:
        print("File not found ❌")
    except ValueError:
        print("Invalid marks data ❌")