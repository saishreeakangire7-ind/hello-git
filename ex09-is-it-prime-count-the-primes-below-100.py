def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False

    divisor = 3
    while divisor * divisor <= n:
        if n % divisor == 0:
            return False
        divisor += 2

    return True


def count_primes_below(limit: int) -> int:
    count = 0
    for x in range(2, limit):
        if is_prime(x):
            count += 1
    return count


raw = input("Enter a number: ").strip()
number = int(raw)

if is_prime(number):
    print(f"{number} is prime")
else:
    print(f"{number} is not prime")

print(f"Primes below 100: {count_primes_below(100)}")
