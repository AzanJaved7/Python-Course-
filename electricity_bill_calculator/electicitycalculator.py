
electricity_units = int(input("Enter the consumed electricity units: "))

if electricity_units < 0:
    print("Invalid input! Electricity units cannot be negative.")

else:
    # Calculate applicable bill

    if electricity_units <= 100:
        bill = electricity_units * 10

    elif electricity_units <= 200:
        bill = (100 * 10) + ((electricity_units - 100) * 15)

    else:
        bill = (100 * 10) + (100 * 15) + ((electricity_units - 200) * 20)

    # Apply surcharge
    if bill > 3000:
        surcharge = 200
    else:
        surcharge = 0

    final_bill = bill + surcharge

    # Display bill
    print("\n-------- ELECTRICITY BILL --------")
    print("Units consumed:", electricity_units)
    print("Base bill: Rs.", bill)
    print("Surcharge: Rs.", surcharge)
    print("Total bill: Rs.", final_bill)
