import time
def is_prime_v1(n):
    if n == 1:
        return False

    for d in range(2,n):
        if n % d == 0:
            return False
    return True

t0 = time.time()
for n in range(1,10000):
    is_prime_v1(n)
t1 = time.time()
print("time required: ", t1-t0)
