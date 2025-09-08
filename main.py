import json
data = {}


def register(login, password):
    if login not in data:
        data[login] = password
        with open('data.json', 'w') as data_file:
            json.dump(data, data_file)


register('Defox', 31242)


def login_function(login, password):
    with open('data.json', 'r') as data_file:
        data = json.load(data_file)
        if data.get(login) and data[login] == password:
            print("Your login and password are correct.")
        else:
            print("Your login and password aren't correct.")


login_function('Defox', 31242)
login_function('Eva', 3231)
