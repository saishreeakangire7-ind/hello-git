marks =input("Marks out of 100: ").strip()

# TODO: not a whole number? out of range? otherwise work out the grade and print it
if not marks.isdigit():
    print('Please type a whole number.')
else:
    marks = int(marks)
    if marks > 100:
        print("Marks must be between 0 and 100.")
    elif 90<= marks <= 100:
        print(f"{marks} marks: grade A")
    elif 80<= marks <90:
        print(f"{marks} marks: grade B")
    elif 70 <= marks < 80:
         print(f"{marks} marks: grade C")
    elif 60 <= marks < 70:
         print(f"{marks} marks: grade D")
    else:
         print(f"{marks} marks: grade F")
