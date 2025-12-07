# this is my first python program
#print("Ethan")
#print("Lourens")
from itertools import filterfalse

## Variables
# Strings
#first_name = "Ethan"
#food = "pizza"
#email = "jifefko"
#print(f"Hello {first_name}")
#print(f"You like {food}")
#print(f"Your email is: {email}")

# Integers
#age = 19
#quantity = 3
#print('Your are {age} years old')
#print(f"Your are buying {quantity} items")

# Float
#price = 10.99
#gpa = 3.2
#print(f"The price is ${price}")
#print(f"Your gpa is: {gpa}")

# Boolean
#is_student = True

#print(f"Are you a student?: {is_student}")

#if is_student:
   #print("You are not a student")


## Typecasting
#name = "Ethan Lourens"
#age = 19
#gpa = 3.2
#is_student = True

#gpa = int(gpa)
#print(gpa)

#age = float(age)
#print(age)

#age = str(age)
#print(age)

#age += "1"
#print(age)

#name = bool(name)
#print(name)


## Input
#name = input("What is your name: ")
#age = int(input("How old are you?: "))

#age = age + 1

#print(f"Hello {name}")
#print("Happy Birthday")
#print(f"You are {age} years old")

#Exercise 1
#length = float(input("Enter the length: "))
#width = float(input("Enter the width: "))
#area = length * width

#print(f"The area is {area} cm²") # alt 0178 for ²

#Exercise 2
#item = input("What item would you like to buy?: ")
#price = float(input("What is the price?: "))
#quantity = int(input("How many would you like?: "))
#total = price * quantity

#print(f"You have bought {quantity} x {item}/s")
#print(f"Your total is: ${total}")


## Madlibs game
#adjective1 = input("Enter an adjective: ")
#noun1 = input("Enter a noun: ")
#adjective2 = input("Enter an adjective: ")
#verb1 = input("Enter a verb: ")
#adjective3 = input("Enter an adjective: ")


#print(f"Today i went to a {adjective1} zoo.")
#print(f"In an exhibit, I saw a {noun1}")
#print(f"{noun1} was {adjective2} and {verb1}")
#print(f"I was {adjective3}")


##Math
friends = 10

#friends = friends + 1
#friends += 1
#friends = friends - 2
#friends -= 2
#friends = friends * 2
#friends *= 3
#friends = friends / 2
#friends /= 2
#friends = friends ** 2
#friends **= 2
#remainder = friends % 3

#print(remainder)

x = 3.14
y = 4
z = 5

#result = round(x)
#result = abs(y)
#result = pow(y, 3)
#result = max(x,y,z)
#result = min(x,y,z)
#print(result)

#import math
#x = 9.9

#print(math.pi)
#print(math.e)
#result = math.sqrt(x)
#print(result)
#result = math.ceil(x)
#print(result)
#result = math.floor(x)
#print(result)

#import math
#radius = float(input("Enter the radius of a circle: "))
#circumference = 2 * math.pi * radius
#print(f"The circumference is: {round(circumference, 2)}")


#import math
#radius = float(input("Enter the radius of a circle: "))
#area = math.pi * pow(radius, 2)
#print(f"The area of the circle is : {round(area, 2)} cm²")

#import math
#a = float(input("Enter side A: "))
#b = float(input("Enter side B: "))
#c = math.sqrt(pow(a, 2) + pow(b, 2))
#print(f"Side C = {c}")

#if statement
#age = int(input("Enter your age: "))
#if age >= 100:
    #print("You are too old")
#elif age >= 18:
    #print("You are now signed up")
#elif age < 0:
    #print("You haven't been born yet")
#else:
    #print("You must be 18+ to sign up")
#response = input("Would you like food? (Y/N): ")
#if response == "Y":
    #print("Have some food")
#else:
    #print("No food for you")
#for_sale = False
#if for_sale:
    #print("This item is for sale")
#else:
    #print("This item is not for sale")

#Phython Calculator
#operator = input("Enter an operator ( + - * /): ")
#num1 = float(input("Enter 1st number: "))
#num2 = float(input("Enter 2nd number: "))
#if operator == "+":
    #result = num1 + num2
    #print(round(result, 3))
#elif operator == "-":
   # result = num1 - num2
 #   print(round(result, 3))
#elif operator == "*":
   # result = num1 * num2
    #print(round(result, 3))
#elif operator == "/":
    #result = num1 / num2
    #print(round(result, 3))
#else:
    #print(f"{operator} is not a valid operator")

#weight = float(input("Enter your weight: "))
#unit = input("Kilograms or Pounds?(K or L): ")
#if unit == "K":
    #weight = weight * 2.205
   # unit = "Lbs"
    #print(f"Your weight is: {round(weight, 1)}{unit}")
#elif unit == "L":
    #weight = weight / 2.205
    #unit = "Kgs"
    #print(f"Your weight is: {round(weight, 1)}{unit}")
#else:
    #print(f"{unit} was not valid")

#unit = input("Is this temperature in Celsius or Fahrenheit (C/F)?: ")
#temp = float(input("Enter the temperature: "))
#if unit == "C":
    #temp = round((9 * temp) / 5 + 32, 1)
    #print(f"The temperature in Fahrenheit is {temp}")
#elif unit == "F":
    #temp = round((temp - 32) * 5 / 9, 1)
    #print(f"The temperature in Celsius is {temp}")
#else:
    #print(f"{unit} is invalid")

#Logical operators







