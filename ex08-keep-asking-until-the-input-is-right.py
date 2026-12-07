while True:
# Keep asking until the marks are valid
    marks = input().strip()

# TODO: keep asking until the marks are valid, then print Thanks, recorded 85 marks.
    if not marks.isdigit():
        print("Try again: a whole number from 0 to 100.")
    else:
        marks = int(marks)
        if 0<= marks <= 100:
            print(f"Thanks, recorded {marks} marks.")
            break
        else:
            print("Try again: a whole number from 0 to 100.")
