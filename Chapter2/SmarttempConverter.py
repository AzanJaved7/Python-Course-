# Take input in celcius and print its equivalent in 
# Farenheit and kelvin.. use explicit type conversion
# and arithmetic operators.

# Formula = f = (c * 9/5) + 32
# Kelvin = c + 273.15

input1 = int(input("Enter temperature in celcius: "))

f = (input1 * 9/5) + 32
k = input1 + 273.15

print("Temperature in Farenheit is: ", f)
print("Temperature in Kelvin is: ", k)