laps = 3
word = "IIM"
goal = 100
step = 30

# TODO: a for loop over range(laps), a for loop over word, a while loop until savings reach goal
for i in range(laps):
    print(f"Lap {i}")
for i in word:
    print(i)
savings = 0
while savings < goal:
    savings += step
print(savings)
