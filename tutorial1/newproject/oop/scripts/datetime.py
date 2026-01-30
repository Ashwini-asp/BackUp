from datetime import datetime
def calculate_age(dob):
    now = datetime.now()
    dob_date = datetime.strptime(dob, "%d-%m-%Y")
    age = now.year - dob_date.year
    if now.month < dob_date.month or (now.month == dob_date.month and now.day < dob_date.day):
        age -= 1 
    return age
dob = input("Enter the date of birth format should be 25-01-1990: ")
age = calculate_age(dob)

print(f"The person is {age} years old.")
