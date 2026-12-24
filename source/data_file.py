import json


# this saves all the data to a JSON text file
def save_data(file_name, data):
    with open(file_name, "w") as output_file:
        json.dump(data, output_file, indent=2)


# loads the data from the JSON file, or returns None if there isnt one
def load_data(file_name):
    try:
        with open(file_name, "r") as input_file:
            return json.load(input_file)
    except FileNotFoundError:
        return None
