# Home Federal Savings Bank: adapted from Harvard CS50P
# "hello" wins nothing; any other "h" greeting wins ₹20

greeting = input("Greeting: ").strip().lower()

# TODO: clean the greeting, then print ₹0, ₹20 or ₹100
if greeting.startswith("hello"):
    print("₹0")
elif greeting.startswith("h"):
    print("₹20")
else:
    print("₹100")
