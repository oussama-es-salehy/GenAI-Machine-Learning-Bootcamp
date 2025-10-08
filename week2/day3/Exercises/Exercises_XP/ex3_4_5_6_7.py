#ex3
import random,string
letters="abcdefghijklmnopqrstuvwxyz"
result=""
for i in range(6):
    result += letters[random.randint(0, len(letters) - 1)]

print(result)

#ex4
import datetime
def display_current_date():
    current_date = datetime.date.today()
    print("Current date:", current_date)

display_current_date()

#ex5
"""Step 1: Import the datetime module

Step 2: Get the current date and time

Step 3: Create a datetime object for January 1st of the next year

Step 4: Calculate the time difference

Step 5: Display the time difference"""

current_date = datetime.datetime.today()

next_year = current_date.year + 1
new_year = datetime.datetime(next_year, 1, 1)
time_difference = new_year - current_date
print(time_difference)

#ex6
def minutes_lived(birthdate_str):
    birthdate = datetime.datetime.strptime(birthdate_str, "%d/%m/%Y")
    now = datetime.datetime.now()
    difference = now - birthdate
    minutes = difference.total_seconds() / 60
    print(f"You have lived approximately {int(minutes):,} minutes in your life!")

minutes_lived("07/07/2002")


#ex7

from faker import Faker

users = []

def generate_users(n):
    fake = Faker()
    for _ in range(n):
        user = {
            "name": fake.name(),
            "address": fake.address(),
            "language_code": fake.language_code()
        }
        users.append(user)

generate_users(5)
for user in users:
    print(user)
