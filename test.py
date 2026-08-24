class Solution:
    def isPrime(self, n: int) -> bool:
        # Primality is only defined for integers greater than 1
        if n <= 1:
            return False
        # Any divisor between 2 and n-1 makes n composite
        for i in range(2, n):
            if n % i == 0:
                return False
        return True
