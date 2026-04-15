# import csv

# def sort_students():
#     try:
#         with open("temp.csv", "r") as file:
#             reader = csv.reader(file)
#             rows = list(reader)

#         if not rows:
#             print("No data available")
#             return

#         print("\nSort By:")
#         print("1. Name")
#         print("2. Marks")

#         choice = input("Enter choice: ")

#         if choice == "1":
#             sorted_rows = sorted(rows, key=lambda x: x[1].lower())
#             print("\n--- Sorted by Name ---")

#         elif choice == "2":
#             sorted_rows = sorted(rows, key=lambda x: int(x[4]), reverse=True)
#             print("\n--- Sorted by Marks (Highest First) ---")

#         else:
#             print("Invalid choice ❌")
#             return

#         print("\nRoll | Name | Age | Course | Marks")
#         print("------------------------------------")
#         for row in sorted_rows:
#             if row:
#                 print(f"{row[0]} | {row[1]} | {row[2]} | {row[3]} | {row[4]}")

#     except FileNotFoundError:
#         print("File not found ❌")
#     except ValueError:
#         print("Invalid data in file (marks should be numbers) ❌")



import csv

def sort_students():
    try:
        with open("final.csv", "r") as file:
            reader = csv.reader(file)
            rows = list(reader)

        if not rows:
            print("No data available")
            return

        header = rows[0]     # first row = header
        data = rows[1:]      # actual student data

        print("\nSort By:")
        print("1. Name")
        print("2. Marks")

        choice = input("Enter choice: ")

        if choice == "1":
            sorted_data = sorted(data, key=lambda x: x[1].lower())

        elif choice == "2":
            sorted_data = sorted(data, key=lambda x: int(x[4]), reverse=True)

        else:
            print("Invalid choice ❌")
            return

        # print header ONCE
        print("\nRoll | Name | Age | Course | Marks")
        print("------------------------------------")

        for row in sorted_data:
            print(f"{row[0]} | {row[1]} | {row[2]} | {row[3]} | {row[4]}")

    except FileNotFoundError:
        print("File not found ❌")
    except ValueError:
        print("Invalid data in file ❌")