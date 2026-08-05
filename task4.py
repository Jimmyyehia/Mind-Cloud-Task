import random
uppercase_letters = ""
for code in range(65, 91):
    uppercase_letters += chr(code)
lowercase_letters = ""
for code in range(97, 123):
    lowercase_letters += chr(code)
numbers = ""
for code in range(48, 58):
    numbers += chr(code)
symbols = ""
for code in [33, 64, 35, 36, 37, 38, 42, 63, 95]:
    symbols += chr(code)
all_characters = uppercase_letters + lowercase_letters + numbers + symbols
print("1 - Generate a password")
print("2 - Check my password")
choice = input("Type 1 or 2: ")
if choice == "1":
    while True:
        password_length = int(input("Enter password length: "))
        while password_length < 8:
            print("Password has to be at least 8 characters.")
            password_length = int(input("Enter password length: "))
        new_password = ""
        new_password = new_password + random.choice(uppercase_letters)
        new_password = new_password + random.choice(lowercase_letters)
        new_password = new_password + random.choice(numbers)
        new_password = new_password + random.choice(symbols)
        for i in range(password_length - 4):
            new_password = new_password + random.choice(all_characters)
        print("Generated Password:")
        print(new_password)
        again = input("Do you want another password? (y/n): ")
        if again.lower() != "y":
            break
else:
    while True:
        the_password = input("Enter your password: ")
        length_ok = False
        if len(the_password) >= 8:
            length_ok = True
        has_lowercase = False
        for char in the_password:
            if char in lowercase_letters:
                has_lowercase = True
        has_uppercase = False
        for char in the_password:
            if char in uppercase_letters:
                has_uppercase = True
        has_number = False
        for char in the_password:
            if char in numbers:
                has_number = True
        has_symbol = False
        for char in the_password:
            if char in symbols:
                has_symbol = True
        failed_count = 0
        if not length_ok:
            failed_count += 1
        if not has_lowercase:
            failed_count += 1
        if not has_uppercase:
            failed_count += 1
        if not has_number:
            failed_count += 1
        if not has_symbol:
            failed_count += 1
        if failed_count >= 3:
            strength = "Weak"
        elif failed_count == 2:
            strength = "Medium"
        elif failed_count == 1:
            strength = "Strong"
        else:
            strength = "Very strong"
        print("Password Strength: " + strength)
        if strength == "Weak" or strength == "Medium":
            print("Here is what your password is missing:")
            if not length_ok:
                print("- Increase the length to at least 8 characters")
            if not has_lowercase:
                print("- Add lowercase letters")
            if not has_uppercase:
                print("- Add uppercase letters")
            if not has_number:
                print("- Add numbers")
            if not has_symbol:
                print("- Add special characters")
            again = input("Do you want to try another one? (y/n): ")
            if again.lower() != "y":
                break
        else:
            break
