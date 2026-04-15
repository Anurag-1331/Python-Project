# View Student

import csv
def view_students():
    try:
        with open("final.csv","r") as file:
            reader = csv.reader(file)
            next(reader)
            print("\n-------Students Record---------")
            print("*******************************\n")
            for row in reader:
                if row:
                    print(row)
    except FileNotFoundError:
        print("File not Found")