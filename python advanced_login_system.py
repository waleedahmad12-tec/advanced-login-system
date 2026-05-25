print("=" * 45)
print("      ADVANCED LOGIN SYSTEM      ")
print("=" * 45)

correct_username = "Waleed"
correct_password = "1322"

username = input("\n Enter Username: ")
password = input(" Enter Password: ")

if username == correct_username and password == correct_password:
    print("\n Login Successful!")
    print(" Welcome to the system.")

elif username != correct_username and password == correct_password:
    print(" Incorrect Username!")

elif username == correct_username and password != correct_password:
    print(" Incorrect Password!")

else:
    print(" Access Denied!")
    print(" Invalid Username and Password")

print("\n" + "=" * 45)
print(" PROJECT COMPLETED SUCCESSFULLY")
print("=" * 45)