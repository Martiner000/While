# password_simulator.py
print("=== Password Entry Simulator ===")

password = "im gone"
attempts = 0
user_input = input("Enter your password: ")

while user_input != password and attempts < 2:
    print("Incorrect! try again.")
    attempts += 1
    user_input = input("Enter your password: ")

if user_input == password:
    print("Access Granted ✅")
else:
    print("Access Denied 🚫")
