# validate user input exercise
# 1. username is no more than 12 characters
# 2. username must not contain spaces
# 3. username must not contain digits

username = input("Enter the characters: ")

if len(username) > 12:
    print("Can't be more than 12 characters")

elif not username.find(" ") ==-1:
    print("Your username can't contain 12 characters")

elif not username.isalpha():
    print("your username can't contain numbers")

else:
    print(f"welcome {username}")


