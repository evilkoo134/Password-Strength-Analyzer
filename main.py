from analyzer import password_check

while True:   
    password = input("Enter a password (or type 'exit' to quit): ")

    if password.lower() == 'exit':
        break

    result = password_check(password)
    print(result)

from analyzer import password_check

while True:   
    password = input("Enter a password (or type 'exit' to quit): ")

    if password.lower() == 'exit':
        break

    result = password_check(password)
    print(result, "\n")
