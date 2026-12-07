marks = [72, 45, 100, 58, 91]

# TODO: counting (60 or more), accumulating (the average), searching (is there a 100?)
m = 0
found = False
for i in marks:
    if i >=60:
        m +=1
    if i == 100:
        found = True
print(f"Passed: {m}")
print(f"Average: {sum(marks)/len(marks)}")
print(f"Found 100: {found}")
