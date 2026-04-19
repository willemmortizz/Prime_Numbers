import math
import time

def is_prime_v2(n):
    if n == 1:
        return False
    max_divisor = math.floor(math.sqrt(n))
    for d in range(2, 1 + max_divisor):
        if n % d == 0:
            return False
    return True         


for n in range(1, 21):
    print(n, is_prime_v2(n))

t0 = time.time()
for n in range(1, 10000):
    is_prime_v2(n)
t1 = time.time()
print("time required: ", t1 - t0)
