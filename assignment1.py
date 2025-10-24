# 2. Create a script that asks for your name and greets you using that name.
name = input("What is your name?")
print("Hello {name} !Nice on meet you.")


# 3. Define variables for two numbers and print their sum, difference, product, and quotient.
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))
# sum, difference product and quotient
sum = num1 + num2
difference = num1 - num2
product = num1 * num2
quotient = num1 / num2


print(sum, difference, product, quotient)


# 4. Write a program that asks for your birth year and calculates your age.
birth_year = int (input("Enter your birth year: "))
current_year = 2025
age = current_year - birth_year

print(f"You are {age} years old")
