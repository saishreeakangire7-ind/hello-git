# Deep Thought: adapted from Harvard CS50P
# The Answer to Life, the Universe and Everything

answer = input("What is the Answer? ").strip()

# TODO: clean the answer, then print Yes or No
if answer== "42" or answer == "Forty Two" or answer== "FORTY-TWO":
    print("Yes")
else:
    print("No")
