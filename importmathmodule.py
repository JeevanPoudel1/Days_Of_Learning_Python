import math

print(math.pi)

print(math.e)

x = 9 
result = math.sqrt(x)
print(result)

result = math.ceil(3.2)
print(result)

result = math.floor(3.8)
print(result)

result = math.factorial(5)
print(result)

radius = float(input("Enter the radius of the circle: "))
circumference = 2*math.pi*radius
print(f"The circumference of the circle is: {round(circumference)}cm")

radius = float(input("Enter the radius of the circle: "))
area = math.pi * pow(radius, 2)

print(f"The area of the circle is: {round(area, 2)}cm^2")

a = float(input("Enter side A: "))
b = float(input("Enter side B: "))
c = math.sqrt(pow(a, 2) + pow(b, 2))
print(f"The length of side C is: {round(c, 2)}cm")