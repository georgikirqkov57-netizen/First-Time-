# Function 1: Create and return the list of directions
def directions():
    steps = ["Move Forward", "Move Backward", "Turn Left", "Turn Right"]
    return steps


# Function 2: Display the menu
def menu():
    print("Please select a direction:")

    steps = directions()

    for index in range(len(steps)):
        print(f"{index}: {steps[index]}")


# Function 3: Run the task
def run_task3():
    menu()


# Start the program
run_task3()