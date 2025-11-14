import mysql.connector
from getpass import getpass
import os
from argon2 import PasswordHasher
import time

# Colores ANSI
RED = "\033[31m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
BLUE = "\033[34m"
RESET = "\033[0m"

try:
    ph = PasswordHasher()

    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="socialnet"
    )

    cursor = conn.cursor()

    condition = True

    print(f"\n{BLUE} --------------------- ")
    print("|      SOCIALNET      |")
    print(F" --------------------- {RESET}\n")

    while condition:
        print(f"{BLUE}(1){RESET}: LogIn")
        print(f"{BLUE}(2){RESET}: SignIn")
        print(f"{BLUE}(3){RESET}: Delete account\n")
        print(f"{BLUE}(4){RESET}: Exit\n")
        option = int(input(f"{BLUE}--->{RESET} "))
        print()

        if option == 1:
            print(f"{YELLOW}[LOGIN ACCOUNT]{RESET}")
            name = input(f"{BLUE}Name: {RESET}")
            password = getpass(f"{BLUE}Password: {RESET}")
            
            hashedPswd = ph.hash(password)

            try:
                cursor.execute("SELECT name, password FROM users")
                results = cursor.fetchall()

                check = False
                for row in results:
                    if (name == row[0] and hashedPswd == row[1]):
                        print(f"\n{GREEN}Loged succesfully{RESET}\n")
                        check = True
                        print(f"{GREEN}Welcome, " + name + "\n")

                if check == False:
                    print(f"\n{RED}[!] ERROR: Name or password is not correct{RESET}\n")
            except Exception:
                print(f"[!] ERROR: Login process failed")

        elif option == 2:
            print(f"{YELLOW}[CREATING ACCOUNT]{RESET}")
            name = input(f"{BLUE}Name: {RESET}")
            password = getpass(f"{BLUE}Password: {RESET}")
            
            hashedPswd = ph.hash(password)

            query = "SELECT * FROM users WHERE BINARY name = %s"
            cursor.execute(query, (name,))
            user = cursor.fetchone()

            if user:
                print(f"\n{RED}[!] ERROR: User already exists\n")            
            else:
                query = "INSERT INTO users (name, password) VALUES(%s, %s)"
                values = (name, hashedPswd)

                cursor.execute(query, values)
                conn.commit()
                results = cursor.fetchone()

                print(f"\n{GREEN}Accound created succesfully{RESET}\n")


        elif option == 3:
            print(f"{YELLOW}[DELETING ACCOUNT]{RESET}")
            name = input(f"{BLUE}Name: {RESET}")
            password = getpass(f"{BLUE}Password: {RESET}")
            
            hashedPswd = ph.hash(password)

            query = "SELECT * FROM users WHERE BINARY name = %s AND BINARY password = %s"
            cursor.execute(query, (name, hashedPswd))
            user = cursor.fetchone()

            if user:
                confirm = input(f"\n{YELLOW}[!] Are you sure you want to delete the account? (S/N): {RESET}").upper()

                if confirm == "S":
                    query = "DELETE FROM users WHERE name = %s AND password = %s"
                    cursor.execute(query, (name, hashedPswd))
                    print(f"\n{GREEN}Account deleted succesfully{RESET}\n")
                    conn.commit()
                elif confirm == "N":
                    print(f"\n{GREEN}Account retained{RESET}\n")
                else:
                    print(f"{RED}[!] ERROR: Invalid option{RESET}")
            else:
                print(f"{RED}[!] ERROR: User not found")

        elif option == 4:
            condition = False

        else:
            print(f"{RED}[!] Error: Invalid option{RESET}\n")

    cursor.close()
    conn.close()
except Exception:
    print(f"\n{RED}[!] ERROR: Conection to database failed{RESET}\n")