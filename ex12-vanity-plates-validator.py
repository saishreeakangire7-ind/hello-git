def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    # TODO: one check per rule
    return True


# TODO: call main() here once is_valid is written
def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")

def is_valid(s):
    # 1. 2 to 6 characters
    if not (2 <= len(s) <= 6):
        return False
        
    # 2. Starts with two letters
    if not s[0:2].isalpha():
        return False
        
    # 3. Letters and digits only
    if not s.isalnum():
        return False
        
    # 4. Digits only at the end, and the first digit not 0
    found_digit = False
    for char in s:
        if char.isdigit():
            if not found_digit:
                # The first number cannot be a '0'
                if char == '0':
                    return False
                found_digit = True
        elif found_digit:
            # If we already found a digit, we can't have any more letters
            return False
            
    return True

main()
