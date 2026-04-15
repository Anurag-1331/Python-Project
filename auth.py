#login system
#--------------------------------------------------------------

import getpass
from menu import Menu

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
    Menu()
    
else:
    print("Access Denied:-")