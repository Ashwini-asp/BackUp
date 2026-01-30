import re
email_regex = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'

email = input("Enter your email: ")

match = re.match(email_regex, email)

if match:
    print("Valid email address")
else:
    print("Invalid email address")
