annual_salary = float(input("Annual salary (₹): "))
portion_saved = float(input("Portion saved (e.g. 0.30): "))
total_cost = float(input("Flat cost (₹): "))
# TODO: ask for the raise every 6 months

# TODO: House Hunting as before, with the salary raised after every 6th month
semi_annual_raise = float(input("Semi-annual raise (e.g. 0.05): "))

portion_down_payment = 0.20
down_payment = total_cost * portion_down_payment
annual_return = 0.07

savings = 0.0
months = 0

while savings < down_payment:
    monthly_salary = annual_salary / 12
    monthly_saving = monthly_salary * portion_saved
    savings += savings * (annual_return / 12) + monthly_saving
    months += 1

    if months % 6 == 0:
        annual_salary += annual_salary * semi_annual_raise

years = months / 12
print(f"Down payment: ₹{down_payment:,.0f}")
print(f"Number of months: {months} (about {years:.1f} years)")
