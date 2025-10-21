
import random

def start_calculator_app():
    # Display registration title
    print("  ___CALCULATOR APP REGISTRATION___    ")
    print("  ")

    # Collect user registration details

    name = input("Enter your fullname: ")
    birthday = input("Enter your birthday: ")
    age = input("Enter your age: ")

    name_list = []

    # Function to extract parts of the user's name and choose one randomly
    def letters_list(user_name):
        word = user_name.split(" ")  # Split full name into parts
        for i in word:
            name_list.append(i)  # Add each part to name_list
        random_string = random.choice(name_list)  # Randomly pick one part
        return random_string

    # Function to process birthday and age, and return a random character/number
    def integers(user_birthday, user_age):
        birthday_int = user_birthday.replace(" ", "")  # Remove spaces
        int_list = list(birthday_int)  # Convert to list of characters
        int_list.append(user_age)  # Add age as string
        random_num = random.choice(int_list)  # Pick a random character/number
        return random_num

    # Predefined symbols for password generation
    symbol_list = ["!", "@", "#", "$", "%", "^", "&", "*", "?", "/", "|", ","]

    # Generate random password using name, birthday, age, and a symbol
    random_password = letters_list(name) + integers(birthday, age) + random.choice(symbol_list)

    # Display the generated password
    password = f"This is your calculator password: {random_password}"
    print(password)

    # Use the first part of name as the username
    use_name = name_list[0]
    print(f"This is your user name: {use_name}\n         ")

    # Prompt user to log in with username and password
    cal_user_name = input("Enter your user name: ")
    cal_password = input("Enter your password: ")

    # Login validation loop
    while True:
        if cal_user_name == use_name:
            print("correct user name!\n         ")

            if random_password == cal_password:
                print("correct password!\n          ")

                # Calculator operation functions
                def add(x, y):
                    return x + y

                def subtract(x, y):
                    return x - y

                def multiply(x, y):
                    return x * y

                def divide(x, y):
                    try:
                        z = x / y
                        print(f"Result: {z}")
                    except ZeroDivisionError:
                        print("Can't divide by zero")

                # Calculator menu loop
                while True:
                    try:
                        print("  |___CALCULATOR APP___|  ")
                        print("1.Add (+)")
                        print("2.Subtract (-)")
                        print("3.Multiply (*)")
                        print("4.Divide (/)")
                        print("5.Exit")

                        # Get user's choice
                        choice = int(input("Enter your choice: "))

                        # Exit condition
                        if choice == 5:
                            print("Thanks,Goodbye!")
                            break
                        # Invalid choice handling
                        elif choice > 5 or choice < 1:
                            print('Invalid choice')
                            print("      ")
                        else:
                            # Input two numbers
                            num1 = float(input("Enter your first number: "))
                            num2 = float(input("Enter your second number: "))

                            # Perform chosen operation
                            if choice == 1:
                                print(f"Result: {add(num1, num2)}")
                                print("      ")
                            elif choice == 2:
                                print(f"Result: {subtract(num1, num2)}")
                                print("      ")
                            elif choice == 3:
                                print(f"Result: {multiply(num1, num2)}")
                                print("      ")
                            elif choice == 4:
                                divide(num1, num2)
                                print("      ")
                    except ValueError:
                        print("Invalid Input!")

                exit()

            else:
                # If password is incorrect, ask again
                print("Invalid Password!")
                again_password = input("Enter your password again: ")
                cal_password = again_password
        else:
            # If username is incorrect, ask again
            print("Invalid user name")
            again_user_name = input("Enter your user name again: ")
            cal_user_name = again_user_name

if __name__ == "__main__":
    start_calculator_app()







