# Practice_Excercise 3

# build a calculator that can perform following operations:
# 1 . a + b
# 2 . a - b
# 3 . a * b
# 4. a / b
# 5. a % b
# 6. a ** b


# take input from user for a and b and the operation to perform


a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
operation = input("Enter operation (+, -, *, /, %, **): ")


if operation == "+":
    result = a + b
    print(a , "+" , b , "= : ", result)
elif operation == "-":
    result = a - b
    print(print(a , "-" , b , "= : ", result))
elif operation == "*":
    result = a * b
    print(a , "*" , b , "= : ", result)
elif operation == "/":
    result = a / b
    print(a , "/" , b , "= : ", result)
elif operation == "%":
    result = a % b
    print(a , "%" , b , "= : ", result)
else:
    result = a ** b
    print(a , "**" , b , "= : ", result)