
# Week 7 - Activity 3: Dictionary of Dictionaries

# Function 1: Create a short pattern
def short_pattern():
    pattern = {
        "sequence": "101",
        "occurrences": 5
    }
    return pattern


# Function 2: Create a medium pattern
def medium_pattern():
    pattern = {
        "sequence": "111000",
        "occurrences": 25
    }
    return pattern


# Function 3: Create a long pattern
def long_pattern():
    pattern = {
        "sequence": "1100110011001100",
        "occurrences": 50
    }
    return pattern


# Function 4: Collect and display all patterns
def run_task3():
    print("Analysing patterns...")

    # Create a dictionary containing three dictionaries
    patterns = {
        "short sequence": short_pattern(),
        "medium sequence": medium_pattern(),
        "long sequence": long_pattern()
    }

    # Display each key and its dictionary
    for key, value in patterns.items():
        print(f"{key}: {value}")


# Start the program
run_task3()
