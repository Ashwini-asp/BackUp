file_path = 'data.csv'
data = [
        'Name,Age,City',
        'Ashwini,22,JKD',
        'Manasi,22,Sangali',
        'Vidya,23,Bagalkot'
    ]
data_append = [
        'Priyanka,23,Belgavi',
        'Ashwini,24,Dharwad'
    ]
def write_csv():
    with open(file_path, mode='w') as file:
        for row in data:
            file.write(row + '\n')
    print("Data has been written to the CSV file (overwritten).")

def read_csv():
    try:
        with open(file_path, mode='r') as file:
            content = file.read()
            print(content)
    except FileNotFoundError:
        print(f"Error: {file_path} not found.")

def append_csv():    
    with open(file_path, mode='a') as file:
        for row in data_append:
            file.write(row + '\n')
    print("Data has been appended to the CSV file.")

print("1.Write in file\n2.Read the file\n3.Append data in file\n")
while True:
    choice = int(input("Enter your choice: "))
    print("\n")
    if(choice==1):
        write_csv()
    elif(choice==2):
        read_csv()    
    elif(choice==3):
        append_csv()
    else:
        print("Please enter valid choice") 
