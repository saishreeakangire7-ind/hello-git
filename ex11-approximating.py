# Two ways to approximate π with an infinite series
import math

# 1. Madhava–Leibniz: π = 4 (1 − 1/3 + 1/5 − 1/7 + …)
# TODO: a for loop over 1,000 terms, then print it
pi_madhava = 0
for k in range(1000):
    pi_madhava += 4*(-1)**k/(2*k+1)
print(f"Madhava, 1,000 terms:  {pi_madhava:.10f}  error {abs(pi_madhava-math.pi):.1e}")


# 2. Nilakantha: π = 3 + 4/(2·3·4) − 4/(4·5·6) + 4/(6·7·8) − …
# TODO: a while loop until within a billionth, counting the terms, then print it
pi_nilakantha = 3.0
terms = 0
while abs(pi_nilakantha-math.pi)>=1e-9:
    terms += 1
    sign = 1 if terms % 2 ==1 else -1
    d = 2*terms
    pi_nilakantha += sign*4/(d*(d+1)*(d+2))
print(f"Nilakantha, {terms} terms: {pi_nilakantha:.10f}  error {abs(pi_nilakantha - math.pi):.1e}")
