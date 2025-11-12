def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True

# Define range
start = int(input("Enter start of range: "))
end = int(input("Enter end of range: "))

# Sum prime numbers
prime_sum = 0
num = start

while num <= end:
    if is_prime(num):
        prime_sum += num
    num += 1

print(f"Sum of prime numbers between {start} and {end}: {prime_sum}")