import csv
import os

file_name="interns.csv"

def add_record(intern):
    file_exists = os.path.isfile(file_name)
    with open(file_name, mode='a', newline='') as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(['ID', 'Name', 'Email', 'Domain', 'Duration'])
        writer.writerow([intern.get_id(), intern.get_name(), intern.get_email(), intern.get_domain(), intern.get_duration()])
    print("Record added successfully.")

def search_record(intern_id):
    with open(file_name, mode='r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row['ID'] == str(intern_id):
                return row
    return None

def delete_record(intern_id):
    records = []
    with open(file_name, mode='r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row['ID'] != str(intern_id):
                records.append(row)

    with open(file_name, mode='w', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=['ID', 'Name', 'Email', 'Domain', 'Duration'])
        writer.writeheader()
        writer.writerows(records)

    print("Record deleted successfully.")