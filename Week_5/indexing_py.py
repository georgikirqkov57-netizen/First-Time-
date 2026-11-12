
# Function 1: Create a list of movements
def movements():
    # Store directions and steps in a list
    path = ["Move Forward", 10,
            "Move Backward", 5,
            "Move Left", 3,
            "Move Right", 1]

    # Return the list
    return path


# Function 2: Display the movements
def run_task2():
    print("Moving...")

    # Get the list from the first function
    path = movements()

    # Read the list in pairs
    for index in range(0, len(path), 2):
        direction = path[index]
        steps = path[index + 1]

        print(f"{direction} for {steps} steps")


# Start the program
run_task2()
