is_student = False

if is_student:
    print("You are a student")
else:
    print("you are not a student")


for_sale = True
if for_sale:
    print("This item is for sale") 
else:
    print("This item is not for sale")

is_online = True
if is_online:
    print("You are online")
else:
    print("You are offline")


learning = "python"
how_many_hours = 5
average_hours_per_month = 140.50

if learning == "python":
    print("You are learning python")
elif learning == "java":
    print("You are learning java")

print(type(for_sale))


length = int(input("Enter the length of the rectangle: "))
width = int(input("Enter the width of the rectangle: "))

Area = length * width
print("The area of the rectangle is:", Area , "cm^2")



