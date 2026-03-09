import csv

# Reading CSV file without using with statement
file = open('customers-100.csv', 'r')
content = file.readlines()
print(content)
file.close()

# Reading CSV file using with statement
with open('customers-100.csv', 'r') as file:
    content = file.readlines()
    print(content)

with open('customers-100.csv', 'r') as file:
    content = csv.reader(file)
    for row in content:
        print(row)

data = [
    ['First name', 'Last name', 'Gender'],
    ['John', 'Doe', 'Male'],
    ['Rathan', 'Kumar', 'Male']
]

with open('customers-100.csv', 'w') as file:
    writer = csv.writer(file)
    writer.writerows(data)

print('CSV file was saved')

new_entry = ["Joseph", "Test", "Male"]
with open('customers-100.csv', 'a') as file:
    content = csv.writer(file)
    content.writerow(new_entry)

print("New entry added")

# Reading CSV as a Dictionary
with open('customers-100.csv', 'r') as file:
    content = csv.DictReader(file)
    for row in content:
        print(row)

datas = [
    {"Name": "David", "Email": "david@example.com", "Phone Number": "9234567890"},
    {"Name": "Emma", "Email": "emma@example.com", "Phone Number": "9567890123"}
]

with open('dict_data.csv', 'w') as file:
    fieldnames = ['Name', 'Email', 'Phone Number']
    content = csv.DictWriter(file, fieldnames=fieldnames)

    content.writeheader()
    content.writerows(datas)

print("CSV file with headers created successfully")