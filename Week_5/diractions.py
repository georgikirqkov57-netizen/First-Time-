
# Activity 4: Populate a List

# Function 1: Create a list of directions
def directions():
    steps = [
        "Move Forward",
        "Move Backward",
        "Turn Left",
        "Turn Right"
    ]
    return steps


# Function 2: Display menu and get user's choice
def menu_and_input():
    print("Please enter a direction:")

    steps = directions()

    # Display each direction with its index
    for index in range(len(steps)):
        print(f"{index}: {steps[index]}")

    # Get the user's choice
    choice = int(input())

    # Return the selected direction
    return steps[choice]


# Function 3: Build the escape route
def run_task4():
    route = []

    print("Working out escape route...\n")

    # Ask for a direction five times
    for count in range(5):
        selected_direction = menu_and_input()

        # Add the direction to the route
        route.append(selected_direction)
        print()

    # Display the complete route
    print(f"Escape route: {route}")


# Start the program
run_task4()
