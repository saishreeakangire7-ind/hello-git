annual_salary = float(input("Annual salary (₹): "))
portion_saved = float(input("Portion saved (e.g. 0.30): "))
total_cost = float(input("Flat cost (₹): "))
portion_down_payment = 0.20     # banks lend 80%; you pay 20% up front
annual_return = 0.07            # savings earn 7% a year

# TODO: down payment, monthly saving, then save month by month until there is enough
# TODO: print the down payment and the number of months



down_payment = total_cost * portion_down_payment
print(f"Down payment: ₹{down_payment:,.0f}")

current_savings = 0.0
months = 0
monthly_salary = annual_salary / 12
monthly_saving = monthly_salary * portion_saved

while current_savings < down_payment:
    current_savings += current_savings * (annual_return / 12)
    current_savings += monthly_saving
    months += 1

print(f"Number of months: {months} (about {months / 12:.1f} years)")
# TODO: print the down payment and the number of months
