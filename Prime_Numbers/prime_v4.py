import math
import time

def sieve_eratosthenes(limit):
    is_prime = bytearray([1]) * (limit + 1)
    is_prime[0] = is_prime[1] = 0
    for i in range(2, math.isqrt(limit) + 1):
        if is_prime[i]:
            is_prime[i*i :: i] = bytearray(len(is_prime[i*i :: i]))
    return is_prime

t0 = time.perf_counter()
primes = sieve_eratosthenes(10_000)
t1 = time.perf_counter()

prime_list = [n for n in range(10_001) if primes[n]]
print(prime_list)
print(f"\nFound {len(prime_list)} primes up to 10,000")
print(f"Time taken: {(t1 - t0) * 1000:.4f} ms")
