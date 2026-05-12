password = input("Enter a password: ")

has_letter = any(char.isalpha() for char in password)
has_number = any(char.isdigit() for char in password)
has_special = any(char in "@#$%&" for char in password)

if len(password) < 6 or (has_letter and not has_number and not has_special):
    print("Weak Password")

elif len(password) >= 8 and has_letter and has_number and has_special:
    print("Strong Password")

elif len(password) >= 6 and has_letter and has_number:
    print("Moderate Password")

else:
    print("Weak Password")