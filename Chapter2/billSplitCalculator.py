# Write a program that takes total bill amount and number of friends 
# As input calculate how much each person will pay.
# Also print date types of each variable used.

total_bill_amount = float(input("Enter total bill amount: "))
number_of_friends = int(input("Enter Number of friends: "))

per_head_will_pay = total_bill_amount / number_of_friends

print("total Amount is: ", total_bill_amount)
print("Total person are:", number_of_friends, "Each will pay", per_head_will_pay)
print(type(total_bill_amount))
print(type(number_of_friends))
print(type(per_head_will_pay))




