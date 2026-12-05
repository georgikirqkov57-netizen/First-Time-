
import json


# Read and display data from the JSON file
def read(file_path):
    with open(file_path, "r") as file:
        data = json.load(file)

    print(f"Place Name: {data['location']}")
    print(f"Population: {data['population']}")

    # Display the stats for each robot
    for bot in data["bots"]:
        name = bot["name"]
        speed = bot["stats"]["speed"]
        strength = bot["stats"]["strength"]

        print(
            f"{name} has a strength level of {strength} "
            f"and a speed level of {speed}."
        )


# Main function
def run():
    read("futurama.json")


# Start the program
if __name__ == "__main__":
    run()
