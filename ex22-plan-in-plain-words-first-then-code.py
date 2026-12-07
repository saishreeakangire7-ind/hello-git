annual_salary = 2_400_000
portion_saved = 0.30
total_cost = 15_000_000
annual_return = 0.07

portion_down_payment = 0.20
down_payment = total_cost * portion_down_payment

monthly_salary = annual_salary / 12
monthly_saving = monthly_salary * portion_saved

savings = 0
months = 0

while savings < down_payment:
    savings += savings * (annual_return / 12) + monthly_saving
    months += 1

print(months)
