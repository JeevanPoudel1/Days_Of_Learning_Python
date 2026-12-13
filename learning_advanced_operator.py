apple = 3
apple *= 2
print(apple)


apple /= 2
print(apple)

apple **= 3
print(apple)

apple %=2
print(apple)

if apple == 1:
    print("you have 1 apple remaining")
else:
    print("No apples remaining")

apple /=3
result = round(apple)
print(result)

y = -4
result = abs(y)
print(result)

result = pow(result, 2)
print(result)

result = max(4, 5, 6, 7, 8)
print(result)

result = min(4, 5, 6, 7, 8)
print(result)



operator = input("Enter an operator (+, -, *, /): ")
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

if operator == "+":
    result = num1 + num2
    print(f"The result is: {round(result, 2)}")
elif operator == "-":
    result = num1 - num2
    print(f"The result is: {round(result, 2)}")
elif operator == "*":
    result = num1 * num2
    print(f"The result is: {round(result, 2)}")
elif operator == "/":
    result = num1 / num2
    print(f"The result is: {round(result, 2)}")
else:
    print("Invalid operator")



