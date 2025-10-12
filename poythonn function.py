def perfect_sum(start, end):
    """Calculate the sum of all perfect numbers in the range [start, end]."""
    total = 0
    for n in range(start, end + 1):
        if n > 1:
            divisors_sum = 1
            for i in range(2, int(n ** 0.5) + 1):
                if n % i == 0:
                    divisors_sum += i
                    if i != n // i:
                        divisors_sum += n // i
            if divisors_sum == n:
                total += n
    return total

start = int(input("Enter start of range: "))
end = int(input("Enter end of range: "))

result = perfect_sum(start, end)
print(f"Sum of perfect numbers from {start} to {end} is: {result}")