def is_valid_in(s):
    # TODO: 2 letters, 2 digits, 1 or 2 letters, then 4 digits
    if not isinstance(s, str):
        return False

    length = len(s)
    if length not in (9, 10):
        return False

    state_code = s[:2]
    rto_code = s[2:4]

    if not (state_code.isupper() and state_code.isalpha()):
        return False
    if not rto_code.isdigit():
        return False

    if length == 9:
        series = s[4:5]
        registration_num = s[5:9]
    else:
        series = s[4:6]
        registration_num = s[6:10]

    if not (series.isupper() and series.isalpha()):
        return False
    if not registration_num.isdigit():
        return False

    return True


if __name__ == "__main__":
    test_plates = [
        "MH02AB1234",   # True (10 chars)
        "MH02A1234",    # True (9 chars)
        "MH2AB1234",    # False (only 1 digit in RTO)
        "MH02ABC1234",  # False (3 series letters)
        "MH02AB123",    # False (only 3 trailing digits)
        "mh02ab1234",   # False (lowercase)
        "MH0BAB1234",   # False (letter in RTO digits)
    ]

    for plate in test_plates:
        print(plate, "->", is_valid_in(plate))
