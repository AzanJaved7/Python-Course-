# # Queston 1
# # Create four variables:
#     # 1 name 
#     # 2 age
#     # 3 height
#     # 4 is_student
# # and print all four variables.

name = "John Doe"
age = 20
height = 5.9
is_student = True

print("Name:", name)
print("Age:", age)
print("Height:", height)
print("Is Student:", is_student)


# #Question 2
# # create a,b,c,d,e variables and print their data types using type() function.

a = 100
b = 10.5
c = "Python"
d = True
e = None

print("DataType of a:", type(a))
print("DataType of b:", type(b))
print("DataType of c:", type(c))
print("DataType of d:", type(d))
print("DataType of e:", type(e))



# # Question 3: Basic calculations

# # Create two variables:

num1 = 25
num2 = 5

addition = num1 + num2
subtraction = num1 - num2
multiplication = num1 * num2
division = num1 / num2

print("Addition:", addition)
print("Subtraction:", subtraction)
print("Multiplication:", multiplication)
print("Division:", division)


# # Question 4: Variable swapping

# # Create two variables:
# # Swap their values without directly assigning 10 to b and 20 to a.

a = 20
b = 10

#swap
a, b = b, a

print("Value of a:", a)
print("Value of b:", b)


# # Question 5: Calculate rectangle area

# # Create two variables:
# # Calculate and print:
# # - Area
# # - Perimeter

lenght = 15
width = 8

area = lenght * width
perimeter = 2 * (lenght + width)

print("Area of rectangle:", area)
print("Perimeter of rectangle:", perimeter)


# Question 7: Shopping bill

# Create variables for:
# - Product name
# - Product price
# - Quantity
# Calculate the total bill.

product_name = "Laptop"
product_price = 50000
quantity = 2

total_bill = product_price * quantity
print("Total Bill for", quantity, product_name + "s:", total_bill)



# Question 8: Temperature conversion
# Create a variable containing a temperature in Celsius.
# Convert it into Fahrenheit using:
# F = (C \times 9/5) + 32
# Print both temperatures.

temperature_in_celcius = 32

temperature_in_farenheit = (temperature_in_celcius * 9 / 5) + 32

print("Temparature C: ",temperature_in_celcius)
print("Temparature F: ",temperature_in_farenheit)



# Question 9: Salary calculator

# Create variables for:
# - Basic salary = 50000
# - Bonus = 10000
# - Tax percentage = 10
# Calculate:
# 1. Total salary before tax.
# 2. Tax amount.
# 3. Final salary after tax.

basic_salary = 50000
bonus = 10000
tax_percentage = 10

total_salary = basic_salary + bonus
tax_amount = total_salary * (tax_percentage / 100)
final_salary = total_salary - tax_amount

print("Final Salary after tax: ", final_salary)




# Question 10: Data analysis challenge

# Create these variables:
# Without changing the original variables, calculate and print:
# 1. Sum of a and b.
# 2. Difference between a and b.
# 3. Quotient and remainder.
# 4. Repeat the string c three times.
# 5. Print the data type of every result


a = 15 
b = 4
c = "Python"

sum = a + b
difference = a - b
quotient = a ** b
remainder = a % b

repeat_of_string = (c * 3)

print(type(sum))
print(type(difference))
print(type(quotient))
print(type(remainder))
print(type(repeat_of_string))



# Practice Round 2 – Mixed Challenges

# Question 1 – Age Calculator (Easy)
# Create a variable containing your birth year.
# Calculate your approximate age using the current year (2026).
# Print your age.

my_birth_year = 2004

current_year = 2026
approximate_age = current_year - my_birth_year
print("Approximate Age:", approximate_age)



# Question 2 – Simple Interest (Easy–Medium)

# Create three variables:
# Calculate simple interest using:
# \[
# SI = \frac{P \times R \times T}{100}
# \]
# Print the interest.
# Question 3 – Marks Percentage (Medium)
# A student gets the following marks:


principal = 5000
rate = 5
time = 2


simple_interest = (principal * 5 * time) / 100

print("simple interest: ", simple_interest)


# Question 3 – Marks Percentage (Medium)

# A student gets the following marks:
# Calculate:
# 1. Total marks.
# 2. Percentage (each subject is out of 100).
# 3. Average marks.

math = 85
english = 78
computer = 92

total_marks = math + english + computer
percentage = (total_marks / 300) * 100
average_marks = total_marks / 3

print("total marks: ", total_marks)
print("percentage: ", percentage,"%")
print("average marks: ", average_marks)



# Question 4
# shopping discount
product = "Cooking oil"
price = 2500
discount = 15

discount_amount = (price * discount) / 100
amount_after_discount = price - discount_amount
final_price = amount_after_discount

print("Final price: ", final_price)



# Question 5 – Advanced Calculation Challenge

a = 25
b = 6

floor_division = a // b
remainder = a % b
exponentation = a ** b
division = a / b

print("floor_division: ", floor_division, type(floor_division))
print("remainder: ", remainder, type(remainder))
print("exponentation: ", exponentation, type(exponentation))
print("division: ", division, type(division))


