unit = input("Enter the temperature unit (C for Celsius, F for Fahrenheit): ")
temp = float(input("Enter the temperature: "))
if unit == "c":
    temp = round((9*temp)/5+31,1)
    print(f"The temperature in fahrenheit is: {temp}defree F")
elif unit == "f":
    temp = round((temp-32)*5/9,1)
    print(f"The temperature in celsius is: {temp}degree C")
else:
    print(f"{unit} is a invalid unit of measurement")


