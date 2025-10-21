print("___TO-DO-APP___")
print(__file__)
# Initialize an empty list to store tasks
task_list = []

# Function to add a new task to the list
def add_task():
    task = input("Enter your task: ")  # Prompt user to enter a task
    task_list.append(task)             # Append the task to the task list

# Function to display all tasks
def view_task():
    for index, value in enumerate(task_list):  # Loop through the list with index and task
        index += 1                              # Adjust index to start from 1 instead of 0
        print(f"{index}. {value}")              # Print task number and description

# Function to delete a task
def del_task():
    try:
        delete_task = int(input("Enter your delete task: "))  # Ask user for task number to delete
        task_list.__delitem__(delete_task - 1)                # Remove the selected task (adjust for 0-based index)
    except (IndexError, ValueError):                          # Handle invalid index or non-integer input
        print("Invalid task number!")                         # Inform user of invalid input

# Main loop to keep the program running until the user chooses to exit
while True:
    print("       ")
    print("1. ADD TASK")     # Option 1: Add a new task
    print("2. VIEW TASK")    # Option 2: View all tasks
    print("3. DELETE TASK")  # Option 3: Delete a task
    print("4. EXIT")         # Option 4: Exit the application

    try:
        choice = int(input("Enter your choice: "))  # Prompt user to choose an option

        # Check if choice is within the valid range
        if choice > 4 or choice < 0:
            print("Invalid choice!")  # Notify user of invalid option
        elif choice == 1:
            add_task()               # Call function to add a task
        elif choice == 2:
            view_task()              # Call function to view tasks
        elif choice == 3:
            del_task()               # Call function to delete a task
        elif choice == 4:
            # Before exiting, show the current task list and say goodbye
            print(f"This is your task: {task_list}\nGood Bye!")
            exit()                   # Exit the program
    except ValueError as e:
        # If the user inputs a string instead of a number, show error message
        print("Unsupported input! Please enter a number.")


















