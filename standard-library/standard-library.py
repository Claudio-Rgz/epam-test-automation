import json
import os
import datetime

dirname = os.path.dirname(__file__)
filename = os.path.join(dirname, './json_program1.json')

# Open json file and assign 
with open(filename, 'r') as f:
    data = json.load(f)

# Create a variable containing today's datetime to compare with the birthdate of each entry
today = datetime.date.today()

# Create a list that filters the entries with an age under 18 years, comparing the birthdate with the today variable
underage_entries = [entry for entry in data if ((today - (datetime.datetime.strptime(entry['birth_date'], '%Y-%m-%d')).date()).days / 365) < 18]

print(underage_entries)