
restaurant_name = "-------- Dream Land Restaurant --------"
print(restaurant_name)

# Taking user input
meal_price = int(input("Enter your meal price: "))
discount_percentage = int(input("Enter your discount percentage: "))

# Validating inputs
if meal_price < 0:
    print("Meal price cannot be negative.")

elif discount_percentage < 0 or discount_percentage > 100:
    print("Please enter a valid discount percentage between 0 and 100.")

else:
    # Calculating initial discount
    discount_amount = meal_price * (discount_percentage / 100)
    final_bill = meal_price - discount_amount

    # Checking additional discount
    if final_bill > 3000:
        additional_discount = 200
    else:
        additional_discount = 0

    # Calculating final amount
    last_and_final_bill = final_bill - additional_discount

    # Displaying receipt
    print("\n-------- CUSTOMER RECEIPT --------")
    print("Original price:", meal_price)
    print("Discount amount:", discount_amount)
    print("Additional discount:", additional_discount)
    print("Final bill:", last_and_final_bill)

print("Thank you for visiting Dream Land Restaurant!")
