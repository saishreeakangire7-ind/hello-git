numbers = [4, 9, 0, 7]
limit = 6

# TODO: print the numbers up to the first 0 (break), then the odd numbers below limit (continue)
for i in numbers:
    if i == 0:
        break
    else:
        print(i)
m = 1
for i in numbers:
    if i == 0:
        while m< limit:
            print(m)
            m += 2
